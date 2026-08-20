---
tags: [meta]
status: live
---

# How This Works

> The idea underneath the folders: what this actually is, and why it's built this way.

## A git repo pretending to be a notebook

This vault is a folder of plain Markdown files, opened in Obsidian for reading and linking, and versioned in git underneath. Git is what makes two of the vault's strongest rules possible — **decisions are append-only** and **sources are write-once** — because neither is enforced by Obsidian. A text editor will let anyone rewrite anything; the discipline holds because nobody does it, backed by the fact that git would remember if they had.

That permanence cuts both ways. It's the reason months of thinking-in-motion survive instead of getting silently overwritten. It is also why **credentials, personal data and confidential material never get committed, ever** — no keys or tokens, no full name paired with a contact detail or a date of birth or an address, no pricing or contract terms, anywhere in a note, a transcript, or a screenshot. A bad commit here can't be quietly taken back; removing it means rewriting history and breaking every existing clone. If you're not sure whether something counts, ask before it goes in.

What *is* fine, and worth saying because the rule over-fires otherwise: definitions, aggregate figures, system and vendor names, and people's names alongside their roles. The line is the individual record, not the mention.

## Where a change actually goes

You never type a git command yourself — [[Working With Claude]] covers what to ask for instead. Underneath, every add or edit becomes a commit on your own copy first, always. If this vault has a shared copy set up, that commit doesn't land there directly: Claude pushes it on its own short-lived branch and opens a pull request, and someone still looks it over before it merges. Until a shared copy exists, the commit just stays on your machine. Either way, a change that hasn't been committed yet — sitting half-typed in Obsidian, or written but never confirmed — belongs to nobody but you; it isn't part of the vault as far as anyone else, or Claude answering a question later, is concerned.

## Claude Code is the door

Nobody needs git, Markdown conventions, or this note to use the vault day to day — [[Working With Claude]] covers the three things Claude Code does with it. The rules are written down this precisely because Claude reads them too: `CLAUDE.md` at the vault's root folder (the outer folder, one level above this one, beside `docs/`) is the exhaustive version of everything in this guide, and it's what Claude Code actually works from when it answers a question, adds a note, or checks something edited by hand.

## Why not a database

Nothing here is queryable the way a database is, and that's chosen, not missing. A folder of linked notes is legible to a person without tooling — you can open a file and just read it — and the price of that is that summaries go stale. That's why there's no `Current State.md` or `Architecture.md`: see [[Navigating Notes]] for how "what's true right now" gets answered instead.

There are also no generated indexes here. Every list of links in `00 - MoC/` was written by hand, with a line on each entry saying why you'd open it — a judgement a query can't make, and the thing that lets both you and Claude skip most notes rather than reading all of them.
