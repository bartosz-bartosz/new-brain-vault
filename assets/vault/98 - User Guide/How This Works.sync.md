---
tags: [meta]
status: live
---

# How This Works

> The idea underneath the folders: what this actually is, and why it's built this way.

## A folder of files, and nothing clever underneath

This vault is a folder of plain Markdown files, opened in Obsidian for reading and linking. There is no database, no version control and no server — what you see in the file tree is the whole of it. That is a deliberate floor: a note stays readable with no tooling at all, and the vault outlives whatever software happens to be fashionable.

The cost is worth naming plainly, because two of the vault's strongest rules depend on it being understood. **Decisions are append-only** and **sources are write-once** — and *nothing enforces either one.* Obsidian will happily let you rewrite a shipped decision or tidy up a transcript, and nothing will notice, complain, or remember what was there before. The discipline is the entire enforcement mechanism. That is exactly why both rules are written down here rather than assumed, and why [[Working With Claude]] asks you what you changed instead of working it out for itself.

If that feels thin, it is the honest description. A vault that needs the guarantee rather than the convention wants version control underneath it, and that is a change worth making deliberately rather than discovering you needed.

## Permanence you get anyway

Not being in git does not make anything here disposable. A file in a synced folder already exists in the sync provider's version history, in its trash, and on every other device the folder reaches — and if it went through Claude to get written, it was transmitted to an API before it was ever saved. Deleting the file locally undoes none of that.

So: **credentials, personal data and confidential material never get written into this vault** — no keys or tokens, no full name paired with a contact detail or a date of birth or an address, no pricing or contract terms, anywhere in a note, a transcript, or a screenshot. Redact before the file comes in, or leave it out and write a note *about* it instead. If you're not sure whether something counts, ask before it goes in.

What *is* fine, and worth saying because the rule over-fires otherwise: definitions, aggregate figures, system and vendor names, and people's names alongside their roles. The line is the individual record, not the mention.

## `00 - MoC/Changelog.md` is the memory

With no commit history, the changelog is the only record of how the vault got to its current shape. One dated entry per batch of knowledge added, appended and never reorganised. It does not claim to describe what is true now — that is [[Navigating Notes]]'s subject — only the sequence of what changed and when. Treat it as the thing you would otherwise have run `git log` for.

## Claude Code is the door

Nobody needs Markdown conventions or this note to use the vault day to day — [[Working With Claude]] covers the three things Claude Code does with it. The rules are written down this precisely because Claude reads them too: `CLAUDE.md` at the vault's root folder (the outer folder, one level above this one, beside `docs/`) is the exhaustive version of everything in this guide, and it's what Claude Code actually works from when it answers a question, adds a note, or checks something edited by hand.

## Why not a database

Nothing here is queryable the way a database is, and that's chosen, not missing. A folder of linked notes is legible to a person without tooling, and the price of that is that summaries go stale. That's why there's no `Current State.md` or `Architecture.md`: see [[Navigating Notes]] for how "what's true right now" gets answered instead.

There are also no generated indexes here. Every list of links in `00 - MoC/` was written by hand, with a line on each entry saying why you'd open it — a judgement a query can't make, and the thing that lets both you and Claude skip most notes rather than reading all of them.
