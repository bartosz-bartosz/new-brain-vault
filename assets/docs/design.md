# {{VAULT_NAME}} — design

**Created {{DATE}}.** This file holds the *why*: the reasons behind the rules in `CLAUDE.md`, the choices made when this vault was set up, and what is still unsettled. `CLAUDE.md` is normative; this is explanatory. It is also the one file where going stale is expected rather than a defect — anything dated here describes the moment it was written, not now.

## What was decided at setup, and why

| | |
|---|---|
| **Scope** | {{SCOPE_STATEMENT}} Explicitly out: {{OUT_OF_SCOPE}}. |
| **Storage** | {{STORAGE_MODE_DESCRIPTION}} |
| **Working language** | {{LANGUAGE}} |
| **Anchor** | {{ANCHOR_DECISION}} |

## Why this layout

The six numbered folders are fixed, and the reason is worth restating because it is counter-intuitive: they are not six *subjects*, they are six *ways a note is read and written*. Indexes churn and hold no knowledge. The inbox is transient. Atomic notes are the knowledge. Sources are write-once and never reformatted. Meta notes are about the vault. Templates are blanks. Those distinctions survive any change in what the vault is about, which is exactly what a subject-shaped folder cannot do.

This layout was derived from a working vault that learned it the hard way: it created a subject folder, found it had exactly one member and no prospect of a second, and deleted it as "structure standing ahead of the work". The deeper win was removing a *second* way of saying what type a note is — a folder and a tag that both encode type will eventually disagree, and then neither can be trusted. Now the tag is the only answer.

`02 - Notes/` is flat for the same reason, and flat is reversible: Obsidian resolves wikilinks by filename, so subfolders can be introduced later without breaking a single link. Flat preserves the option rather than spending it.

The instruction split is by **durability**, not by audience — audiences multiply, and how someone uses the vault says nothing about what is true of it:

| File | Holds | Test |
|---|---|---|
| `CLAUDE.md` | What is always true: scope, structure, schema, type promises, the sensitive-data rule | Would this hold if the vault were used a completely different way? |
| `.claude/skills/*/SKILL.md` | Steps for one task | Is this a sequence someone performs? |
| `docs/design.md` | Why every rule is what it is, and what is unsettled | Is this rationale, history, or roadmap? |
| `98 - User Guide/` | The same rules in plain language, for a person | Would someone read this to learn how to work here? |

The in-vault guide is the one deliberate exception to "the notes folder holds notes only", taken because Obsidian is rooted at the notes folder and a root-level README is invisible to the person who most needs it. The sensitive-data rule is stated in full in both `CLAUDE.md` and the guide, and that duplication is also deliberate — it is the one rule where a pointer is more dangerous than a repetition.

## What is inherited and unproven

This vault's conventions were ported from a vault that had used them for about two weeks. Two things are worth knowing rather than discovering.

**The append-only decision machinery has never been exercised.** `supersedes:`, `superseded_by:`, `resolves:`, `resolved_by:`, `status: superseded`, and the supersession flow in all three skills come from a source vault that recorded *zero* decision notes — its `Decisions.md` said "None yet — deliberately". The reasoning behind the design is sound; the mechanics are untested. Expect rough edges the first time a decision here is genuinely reversed, and fix them in `CLAUDE.md` rather than working around them.

**Two conventions were adopted because a template had a slot, and then removed.** The source vault shipped `## See also` and a `## Role in <the engagement>` heading in every template. After two weeks, `## See also` appeared in 47 of ~60 notes and was almost entirely redundant with the body prose and the backlinks pane; the role heading appeared in 10 of 11 concept notes, each restating the note's own callout. Both were deleted. The rule that replaced them — **templates are a menu, not a checklist** — is the single most load-bearing convention here, and the most tempting to quietly abandon.

<!-- IF:NOGIT -->
## The enforcement gap, stated plainly

There is no version control under this vault. That has one consequence worth writing down rather than leaving implicit: **"decisions are append-only" and "sources are write-once" are conventions with nothing behind them.** No tool will ever notice a rewritten decision or a tidied-up transcript, and there is no way to recover what the note said before. The review skill compensates by asking outright what was edited, which works exactly as well as the answer it gets.

`00 - MoC/Changelog.md` is therefore load-bearing here in a way it is not in a versioned vault: it is the only record of how the vault reached its current shape. Both `/ingest` and `/review` append to it, and `/vault-healthcheck` does too whenever a run actually changed something.

If the guarantee ever matters more than the simplicity, the upgrade is small — `git init` in this folder, with no remote, changes nothing about how the vault is used and restores the diff that `/review` was originally built around. That is a decision to take deliberately, not one to discover the need for.
<!-- /IF:NOGIT -->

<!-- IF:REMOTE -->
## Multi-writer questions this vault has not answered

- **Who resolves markdown merge conflicts** when two people edit the same MoC? Indexes are designed to churn, which makes them the natural conflict magnet.
- **Question numbers collide across branches.** Two branches both claim the next free integer; git will not flag it, because the filenames differ, and the duplicate surfaces only after merge. The rule is that the second branch to merge renumbers. A registry file was considered and rejected — it converts a rare silent collision into a frequent noisy one, conflicting on every concurrent ingest.
- **Does everyone get write access**, or does some contributors' role stop at dropping raw material into `01 - Inbox/` with promotion left to someone else?
<!-- /IF:REMOTE -->

## Deliberately not built

- **No embeddings, no vector store.** A vault of this size is read directly. Do not add retrieval infrastructure until plain reading demonstrably fails — and "demonstrably" means a specific question that filename, frontmatter and index lookups all failed to answer.
- **No MCP server.** Every tool one would expose is already covered: search by Grep, note fetch by Read, listing by Glob plus a frontmatter scan, backlinks by one grep. Worse than redundant, its primary affordance is full-text search, and full-text search is the *wrong first move* in this layout — filenames are meaningful and index annotations exist precisely to say whether a note is worth opening. A tool surface leading with search discards both signals.
- **No schema validator, yet.** Most of `CLAUDE.md` is mechanically checkable — missing frontmatter, a note with no type tag, a bad date, a `status` outside the closed vocabulary, a heading with nothing under it, a `## See also` outside `00 - MoC/`, an em dash in a filename, a note unreachable from `Home`. Worth building once the conventions have had real use; freezing them into a checker before that repeats the mistake the template already learned once.
- **No task tracking.** A dedicated tracker handles that. This is a knowledge base.

## Open questions about the vault itself

Not knowledge questions — those live in `02 - Notes/` as question notes. These are about the vault as a tool.

1. **What is the actual input channel?** "Drop a file in `01 - Inbox/`" is itself a filesystem step. If material really arrives as a meeting transcript, a Slack paste or an email, the front door needs to accept pasted content directly.
2. **Does this vault ever grow a second `02 - Notes/` cluster worth a subfolder?** Watch for it; the answer is meant to come from the notes, not from a plan.
