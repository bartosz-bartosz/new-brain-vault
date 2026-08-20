---
tags: [meta]
status: live
---

# Vault Structure

> The folders this vault is made of, the note types it holds, and the one rule that governs both.

## The folders

```
{{NOTES_DIR}}/   ← open THIS in Obsidian, not the folder above it
├── 00 - MoC/          indexes — notes whose entire job is pointing at other notes
├── 01 - Inbox/        raw drops waiting to be ingested — usually empty
├── 02 - Notes/        every atomic note, flat, no subfolders
├── 03 - Sources/      raw material exactly as it arrived — write-once
├── 98 - User Guide/   about the vault itself, not the subject — you are here
└── 99 - Templates/    skeletons, not knowledge — never read as content
```

This folder sits inside another one of the same name, which holds `CLAUDE.md`, `docs/` and the skills. That is not a mistake and the duplication is the point: Obsidian labels a vault by whichever folder you opened, so calling this one `vault` would put an entry reading `vault` in the switcher for every knowledge base on the machine — and then the wrong folder gets opened, and Obsidian's search fills up with documentation and configuration. If your file tree shows `CLAUDE.md`, you opened one level too high.

Six folders, and that is the whole of it. They are not six subjects — they are six *ways a note gets read and written*. Indexes churn and hold nothing; the inbox is temporary; atomic notes are the knowledge; sources are frozen; this folder is about the tool; templates are blanks. Nothing here is a topic, which is why the set never needs to change when the work does.

`02 - Notes/` has no internal structure on purpose. Its listing order carries no meaning; a note's place in the tree comes from the MoCs that link to it, in `00 - MoC/`, not from where the file sits on disk.

## The one rule

> A note either holds one idea, or it points at other notes. The first kind lives in `02 - Notes/`, flat. The second kind lives in `00 - MoC/`.

A MoC ("map of content") holds no knowledge of its own — only links, grouped under headings that can be reshuffled at will. An atomic note holds exactly one idea; if it needs a `## See also`, that's usually two ideas trying to share a file.

## The note types

Every note declares its type with a tag in its frontmatter — never with the folder it happens to sit in. Two encodings of the same thing eventually disagree, and then neither can be trusted.

| Type | Tag | Write pattern |
|---|---|---|
| Concept | `concept` | Edited slowly as understanding improves. |
| Decision | `decision` | **Append-only.** Reversed by a new note, never rewritten. |
| Open question | `question` | Numbered permanently; status updated as things move. Also where a contradiction between notes is recorded, so it can be closed. |
| Proposal | `proposal` | Mutable until adopted or dropped, then frozen. |
| Reference | `reference` | Slow edit in place; catalogs grow by appended rows. |
| MoC | `moc` | Churns freely — it's only links. |
| Source | `source` | **Write-once.** Never edited, ever. |
<!-- IF:ANCHOR -->
| {{ANCHOR_TYPE}} | `{{ANCHOR_TAG}}` | Slow edit in place — the one place facts about {{ANCHOR_NAME}} live. |
<!-- /IF:ANCHOR -->

This note's own tag, `meta`, sits deliberately outside that table: it marks a note as being about the vault rather than about the subject, which is a different axis from what the types above describe.

## The status values

Every note also carries a `status:`, and **it is not free text.** Claude ranks notes by authority on this field when it answers a question, so a value nobody listed here silently mis-ranks the note carrying it. Each type permits its own set, and nothing else:

| Type | Permitted `status:` |
|---|---|
| `concept` | `stub` → `exploratory` → `evolving` → `stable` |
| `decision` | `active` \| `superseded` |
| `question` | `open` \| `resolved` |
| `proposal` | `exploratory` → `draft` → `adopted` \| `dropped` |
| `reference` | `live` |
| `moc` | `live` |
| `source` | omitted, or `unverified` |
| `meta` | `live` |

The arrows are a ladder a note climbs as it firms up; the bars are alternatives, not stages. A concept starting as `stub` is normal and says something useful — that someone thought the idea worth a filename before it was worth prose.

**`unverified` sits outside the concept ladder and outranks it.** A note at any maturity carries it wherever belief runs ahead of checking, which is why a `stable` note can still be `unverified` — well-formed and thoroughly written is not the same as confirmed. [[Navigating Notes]] covers what to do when you read one.

A value that is not in this table is a defect rather than a nuance, and adding one means editing `CLAUDE.md` first. This table is a copy for people; `CLAUDE.md` at the vault's root folder (the outer folder, one level above this one, beside `docs/`) is the normative one, and if the two ever disagree, that one wins.

## How structure grows

The only structural move available is adding a MoC, and that's deliberate. A MoC gets created when a cluster of atomic notes has earned one — roughly five or more notes a reader would want to enter through a single door — never for a category that so far has only a name. Grouping inside a MoC is free to change; the atomic notes underneath keep their filenames for good, because links key on them, not on where they sit.

That also means a note nothing links to is a signal rather than a stray: either it belongs in an index that already exists, or the cluster it implies has just earned a new one.
