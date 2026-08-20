---
tags: [meta]
status: live
---

# Navigating Notes

> How to get from a cold start to the note you actually need, and how to read what you find once you're there.

## Start at Home, never the folder list

Open [[Home]]. It carries current status and links to everything else, and it's the only sensible entry point — `02 - Notes/` is a flat, unordered pile by design, and reading it top to bottom tells you nothing.

From Home: the open-questions index for what's unknown and what's blocking, the decisions index for every settled call, and whichever atomic notes those point at. Both indexes appear in `00 - MoC/` the day the vault has its first question and its first decision, and not before — an empty index is a promise nobody keeps.

## Finding things

- **Looking for a topic?** [[Home]] groups everything by what it's about, with a line on each entry saying why you'd open it. Read those lines before opening anything.
- **A term you don't recognise?** Whatever note is tagged `reference` — a glossary or a catalog. Its entries are written to be read on their own.
- **Why hasn't something been decided?** The open-questions index — anything marked ⚠ is genuinely blocking, which is why that section has to stay short to mean anything.
- **Is anything here inconsistent?** Also the open-questions index. Two kinds of thing live there: an unknown someone is waiting on, and a *contradiction* — two notes asserting things that can't both be true. A contradiction always gets its own numbered note rather than being argued inside the notes it affects, so that it can eventually be settled and marked done; the affected notes just carry one line saying the point is disputed and pointing at it.
- **What else mentions this note?** Obsidian's backlinks panel, at the bottom of the note. Notes here rarely list their own related links, because backlinks already do it better.
- **Still stuck?** Searching the full text is the *last* thing to try, not the first. Filenames here are meaningful and the index annotations exist precisely to say whether a note is worth opening; a text search throws both of those away.

## "What's the current state of X?"

Nothing answers this directly, on purpose. Read the note for X, then the newest decisions that mention it, and synthesize it yourself — or ask Claude to. A standing summary document is accurate for a few weeks and misleading forever after, which is worse than not having one at all.

## Reading what you find: confidence travels with the note

A good part of the vault is honest guesswork, and it says so. A note carrying `status: unverified` is telling you it hasn't been checked yet — treat it as a lead, not a fact, and if you verify one, update the note to say so. Impressions written down confidently become unquestioned facts within about a week, which is the whole reason the label exists.

The label is part of the content, so it travels. If you repeat something from here in a mail, a call or a document, the hedge comes with it — an unverified claim quoted without its warning has just been promoted to fact by accident, and nothing in what you wrote will show that happened.

## What not to read as knowledge

`99 - Templates/` holds blanks, and they carry the same tags and statuses real notes do. A search can land you on a skeleton and its placeholder text will read like a finding. If a note looks oddly generic, check which folder it's in.
