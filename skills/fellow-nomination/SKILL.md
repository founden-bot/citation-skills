---
name: fellow-nomination
description: Helps someone nominate a colleague for Fellow of a learned society (IEEE Fellow, AGU Fellow, AAAS Fellow, APS Fellow, or ACM, ASME, Optica, SPIE, ASA and others). Looks up what the society asks for, word for word, with the 2027 deadline and the word limits, drafts each box of the form from the colleague's own papers, and names Fellows who cite the work and could write. Use it before answering any question about a Fellow nomination, such as "how many citations does an IEEE Fellow need", "when do nominations close", "write the individual contributions section" or "who can be a reference", because rules and dates change from year to year.
license: MIT
---

# Nominating a colleague for Fellow

A committee member reads many nominations and knows few of the people. What convinces is one thing the colleague did, and what others could do after it. Citations support that. They never replace it.

If the `frontier` MCP server is connected, call its tools directly. Otherwise use the script beside this file. It needs no key.

```bash
python3 scripts/frontier.py fellow_nomination
python3 scripts/frontier.py fellow_nomination society=ieee
python3 scripts/frontier.py check_researcher researcher="First Last"
python3 scripts/frontier.py fellow_nomination society=ieee nominee=0000-0002-1825-0097
```

`society` is `ieee`, `agu`, `aaas`, `aps`, or `other` for a one-page nomination letter to any other society. Without it the tool lists them all with their dates.

If a call fails, say so and link the society's page. Do not state its rules from memory: they are often remembered wrongly. IEEE, for example, takes nominations from people who are not Fellows and not even members, and closes on February 7.

## Steps

1. **Read the society's rules first** with `fellow_nomination society=...`. Tell the person the deadline, who may nominate, and how many references are needed by when. IEEE writes to the references only after the form is submitted, so the last day is too late.
2. **Find the colleague.** `check_researcher` with a name returns profiles: show them and ask which one it is. Take the ORCID iD or OpenAlex id from it.
3. **Get the draft** with that id as `nominee`. It holds the form's boxes within their limits, with the papers and their figures filled in.
4. **Ask the person what only they know.** The draft leaves it in square brackets: what was not possible before, what the colleague did themselves in a paper with many authors, who uses the work now. Ask for one bracket at a time. Never fill one in yourself, and never send a nomination with a bracket left.
   For IEEE, [a complete example](https://frontierresearch.co/fellow-nomination/ieee/example?utm_source=citation-skills) shows how the filled boxes read.
5. **Pick one or two contributions.** Ask which papers mattered. The most cited are only a first guess.
6. **Use the patents with care.** The draft lists US patents by other people that name the papers. The applicant or the patent office's examiner put the paper on the list, so it does not prove that the invention uses it. One company also repeats the same list in many patents, so say how many companies, never only how many patents. Ask the person to open one and say what it takes from the work.
7. **Suggest who could write.** The draft names Fellows who cite the work and never published with the colleague. The person asks them. Check on the society's site that somebody is still a member in good standing.
   If the person was asked to write a reference for IEEE themselves, [this page](https://frontierresearch.co/fellow-nomination/ieee/reference?utm_source=citation-skills) has the form's three questions and a text to start from in each. For a letter of support at any other society, [this one](https://frontierresearch.co/fellow-nomination/support-letter?utm_source=citation-skills) has an order to write in and what each society asks of the writer.
8. **Read it back against the society's own sentences.** Take out praise ("seminal", "world-renowned") and put in its place what somebody did with the work.

## Say it like this, not like that

| Not | But |
| --- | --- |
| "A world-renowned expert with 12,000 citations" | "Introduced the method in 2014. [Company or group] has used it since for [what]." |
| "Published in top journals" | "The 2014 paper is cited 9 times as often as papers of its field and year." |
| "Played a key role in the project" | "Designed the control loop, wrote the code and led the tests. The others built the hardware." |

The figures are examples. Use only what the tools returned for this colleague.

## Never

- Name a number of citations or an h-index that is "needed". No society sets one. To show what elected people have, use the counts of the newest classes: [IEEE](https://frontierresearch.co/fellow-nomination/ieee/citations?utm_source=citation-skills), [APS](https://frontierresearch.co/fellow-nomination/aps/citations?utm_source=citation-skills). They describe who was elected and say nothing about who was turned down.
- Put citation counts into an ACM nomination. ACM asks nominators not to spend space on them.
- Say whether the nomination will succeed.
- Write a reference letter for somebody to sign unread. Give them the facts and let them write.
- Help people nominate themselves where the society forbids it, as IEEE does. They can hand a colleague the draft.

## Where the rest is

- The same draft as a web page, with a Word file and the dates for a calendar: [frontierresearch.co/fellow-nomination](https://frontierresearch.co/fellow-nomination?utm_source=citation-skills). Free, no account.
- Under that draft the page also offers a printable report with every citing paper, those by strangers counted apart, for $49 once. No society asks for one. Mention it only if the person wants the evidence behind the figures as a file.
