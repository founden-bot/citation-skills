#!/usr/bin/env python3
"""Call one of Frontier's free citation tools and print its answer.

    python3 frontier.py check_paper paper=10.1038/nature14539
    python3 frontier.py check_researcher researcher=0000-0002-1825-0097
    python3 frontier.py check_references references=@refs.txt      (@ reads a file, @- reads standard input)
    python3 frontier.py --list

No key and no account. Python 3.8 or later, standard library only. What you pass is sent to frontierresearch.co.
"""
import json
import sys
import urllib.error
import urllib.request

URL = "https://frontierresearch.co/api/mcp"


def rpc(method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    request = urllib.request.Request(URL, data=body, headers={
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "frontier-citation-skills/1.0",
    })
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            text = response.read().decode("utf-8")
    except urllib.error.HTTPError as error:
        if error.code == 429:
            sys.exit("Too many calls in the last hour. Wait, then call again.")
        sys.exit(f"frontierresearch.co answered {error.code}.")
    except urllib.error.URLError as error:
        sys.exit(f"frontierresearch.co could not be reached: {error.reason}")
    for line in text.splitlines():
        line = line[6:] if line.startswith("data: ") else line
        if line.startswith("{"):
            message = json.loads(line)
            if "error" in message:
                sys.exit(message["error"].get("message", "The call failed."))
            return message["result"]
    sys.exit("frontierresearch.co sent an answer this script cannot read.")


def value(raw):
    if raw == "@-":
        return sys.stdin.read()
    if raw.startswith("@"):
        with open(raw[1:], encoding="utf-8") as handle:
            return handle.read()
    return raw


def is_number(kind):
    """Whether a tool takes a number here: a number, or one of a few fixed ones (5, 10, 15...)."""
    choices = kind.get("anyOf") or kind.get("oneOf")
    if choices:
        return all(is_number(choice) for choice in choices)
    if "const" in kind:
        return isinstance(kind["const"], (int, float))
    if "enum" in kind:
        return all(isinstance(choice, (int, float)) for choice in kind["enum"])
    return kind.get("type") in ("integer", "number")


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        sys.exit(__doc__)
    tools = {tool["name"]: tool for tool in rpc("tools/list", {})["tools"]}
    if args[0] == "--list":
        for name, tool in tools.items():
            print(f"{name}({', '.join(tool['inputSchema'].get('properties', {}))})")
        return
    if args[0] not in tools:
        sys.exit(f"No tool called {args[0]}. Run with --list to see them.")
    kinds = tools[args[0]]["inputSchema"].get("properties", {})
    given = {}
    for pair in args[1:]:
        key, sep, raw = pair.partition("=")
        if not sep or key not in kinds:
            sys.exit(f"{args[0]} takes: {', '.join(f'{k}=...' for k in kinds)}")
        given[key] = json.loads(raw) if is_number(kinds[key]) else value(raw)
    result = rpc("tools/call", {"name": args[0], "arguments": given})
    print("\n".join(part["text"] for part in result.get("content", []) if part.get("type") == "text"))
    if result.get("isError"):
        sys.exit(1)


if __name__ == "__main__":
    main()
