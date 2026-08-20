---
tags: [meta]
status: live
---

# Working With Claude

> The three things Claude Code does with this vault, and how to ask for each one in your own words.

You don't need to know any of the conventions in [[Vault Structure]]. Claude works out which of these three you mean from how you ask — you don't need to name a skill or type a command.

## Answering a question

**Claude Skill**: `/ask`

"What's the status of X?", "Have we decided how X works?", "What does X mean?" — Claude reads the vault and answers, quoting the notes it used and carrying across anything marked unverified. This is read-only: asking a question never writes anything back.

Two things it will do that are worth expecting. It quotes rather than paraphrases, because the wording in a note usually carries a hedge that a rewrite would drop. And it tells you where the vault stops — if the honest answer is "there's an open question about exactly this," that is the answer, not a fluent one assembled from general knowledge.

## Adding something new

**Claude Skill**: `/ingest`

*"Here's the transcript from this morning's call, add what matters"* — in whatever words you'd use to a colleague. Claude reads the material, works out what belongs where, then **shows you exactly what it intends to write and waits.** Nothing lands until you say yes — that pause exists because you're the only person who can tell whether it misread the meeting, and only while you still remember what was said.

If you'd rather hand something over for later, drop the file in `01 - Inbox/` and it gets picked up next time.

Three things that help. Say what you're unsure about — "I think this was decided, but check with whoever ran the call first" ends up in the note, and is far more useful than silence. Expect fewer notes than you'd guess: a one-hour call usually produces two or three, and a vault where everything got written down is one where nothing stands out. And read the list of what it discarded — it shows you that on purpose, because a bad discard is the failure you'd otherwise never see.

## Checking something you edited by hand

**Claude Skill**: `/review`

Obsidian enforces none of this vault's rules, so a note typed into directly hasn't been checked by anything. Say "check what I just edited" and Claude screens it for anything that shouldn't be here, checks it against the rules a text editor can't enforce, and looks for what ought to follow — a question your edit just answered, an `unverified` note that is now verified, a link your rename broke.

<!-- IF:GIT -->
It works from the diff, so it sees exactly what changed, including files you created that git hasn't been told about yet. It commits with a message describing what changed, and does not fix anything without asking first — a rewritten decision might be exactly what you meant.
<!-- /IF:GIT -->
<!-- IF:NOGIT -->
It will ask you what you changed, because without version history there is no diff to read and no way to work it out. Answer roughly — "I rewrote the note about X and added one about Y" is enough. What it cannot do is tell you what a note said *before* you edited it, so the append-only and write-once rules are on you; this is the step where you get asked about them out loud. It does not fix anything without asking first — a rewritten decision might be exactly what you meant.
<!-- /IF:NOGIT -->

## Checking the whole vault, now and then

**Claude Skill**: `/vault-healthcheck`

The three skills above are all deliberately short-sighted. Adding something reads only the notes it is filing into; checking your edits reads only what you changed. That is on purpose — it is what stops a single new meeting note from triggering a read of two hundred others — but it means small things slip through: a link broken by a rename, a note no index links to, a `Home` callout that still says the inbox is empty, two notes that have quietly become the same note.

This is the pass that catches them. Say "check the vault" or "is anything stale here" and Claude reads all of it, then reports back in severity order: what is **broken**, what is **wrong** against the schema, what is merely **untidy**, and what is **drifting** — contradictions between notes, duplicates, or beliefs marked unverified that nobody has revisited. The report is capped to fit on a screen, and it tells you when it capped something rather than implying that was everything.

Nothing gets fixed without your say-so. The mechanical repairs come as one batch you can approve in a word; anything that is a judgement about knowledge — merging two notes, settling a contradiction, deciding a belief is now verified — gets asked separately, because those are yours to make.

Run it after a busy stretch, or before you rely on the vault for something that matters. Not after every single addition; that would undo the point of keeping the other three narrow.

<!-- IF:REMOTE -->
## Staying up to date

If you know someone else has been adding to the vault and want to be sure you're looking at the latest version before you start, just ask — "make sure I've got the latest" works like anything else here, in your own words.
<!-- /IF:REMOTE -->
