# new-vault

A [Claude Code](https://claude.com/claude-code) skill that scaffolds an **atomic-note knowledge-base vault** — a fixed six-folder Obsidian layout, a `CLAUDE.md` of rules that always hold, and four working skills that read it, write to it, land hand edits, and sweep it for drift.

Run it once with `/new-vault`. What comes out is not a folder of markdown files with a README bolted on — it's a small system with a schema, a closed vocabulary, and its own maintenance crew.

## Why

Most "knowledge base" folders fail the same way: a subject folder gets created for the topic of the week, a second one appears for the next topic, and eighteen months later nobody can tell whether a fact lives in the folder, the tag, or both — disagreeing. This template was reverse-engineered from a real client-engagement vault that lived through that mistake, deleted the offending folder, and wrote down why.

The conclusion it shipped with:

> **Structure is fixed by *how a note is read and written*, never by what it's about.** Indexes churn and hold no knowledge. The inbox is transient. Atomic notes are the knowledge. Sources are write-once. Meta notes are about the vault. Templates are blanks.

Those six categories don't move when the subject does — which is what lets one template serve a client project, a department, a three-person team, or one person working alone. Only three things vary between those: whether there's an anchor note, the working language, and how many people write.

## Goals

- **One idea, one note, flat.** No folder tree to fight; type lives in a tag, never a path, so the two can't drift apart.
- **Structure grows from the work, not ahead of it.** The only structural move is adding an index (a MoC) once a cluster earns one — never a new top-level folder.
- **Nothing is promoted silently.** Raw material lands in an inbox and is proposed before it's written as knowledge; the person who produced it is the only one who can catch a misreading.
- **Confidence travels with the claim.** `status: unverified` is a first-class value, not an afterthought, because a written-down impression becomes an unquestioned fact within about a week.
- **A hard floor on sensitive data**, identical in every vault regardless of mode or perceived stakes: no credentials, no personal data about identifiable individuals, no confidential material — in a note, a source, or an inbox drop.
- **Small, bounded tools.** Three of the four skills deliberately read only what they're working on, so they stay fast at scale; the fourth exists precisely to catch what the other three skip.

## What it builds

```
<Vault Name>/                 ← root: tooling and docs, not notes
├── CLAUDE.md                 ← what's always true: scope, schema, rules
├── README.md                 ← where a person starts
├── docs/design.md            ← why it's built this way, what's unsettled
├── .claude/skills/           ← ask, ingest, review, vault-healthcheck
└── <Vault Name>/              ← the notes folder — Obsidian opens *here*
    ├── 00 - MoC/              ← indexes: notes that only point at other notes
    ├── 01 - Inbox/            ← raw drops awaiting ingest (usually empty)
    ├── 02 - Notes/            ← every atomic note, flat, typed by tag
    ├── 03 - Sources/          ← raw input, write-once, never reformatted
    ├── 98 - User Guide/       ← notes about the vault itself
    └── 99 - Templates/        ← blanks — a menu, not a checklist
```

The root and notes folders deliberately **share a name**. Obsidian labels a vault by the folder you open, so naming the inner one `vault` gives every knowledge base on the machine an identical switcher entry — and the wrong folder (the one with `CLAUDE.md` and `.claude/` in it) gets opened by mistake.

Seven note types carry the schema: **concept**, **decision** (append-only), **question**, **proposal**, **reference**, **MoC**, **source** (write-once), plus one optional **anchor** type for a standing subject the work orbits (a client, a product, a team). Each has a closed `status:` vocabulary that retrieval ranks by — a value nobody enumerated silently mis-ranks the note that carries it.

## The four skills it creates

| Skill | Does | Scope |
|---|---|---|
| **`ask`** | Answers a question from the vault, citing sources and carrying their stated confidence. | Read-only. |
| **`ingest`** | Routes new material — a transcript, a decision, a pasted fact — into the note that owns it. Proposes every write before making it. | Reads only what it's routing into. |
| **`review`** | Checks and lands notes edited by hand in Obsidian: screens for sensitive data, checks rules a text editor can't enforce, finds what should change as a result. | Reads only what changed. |
| **`vault-healthcheck`** | The periodic whole-vault pass — broken links, schema drift, orphaned notes, duplicates, stale annotations. | The only skill allowed to read everything. |

You never name one explicitly — Claude works out which applies from how you ask. The first three stay narrow on purpose, which is what keeps them fast once a vault has hundreds of notes; `vault-healthcheck` is where their leftovers get caught, run periodically rather than after every ingest.

## Using this skill

1. Invoke `/new-vault` (or ask for a new knowledge base / vault in conversation).
2. Answer five questions: name, scope (what's in and explicitly what's out), storage mode, working language, and whether there's an anchor subject.
3. The skill runs `scripts/scaffold.py` to substitute the resolved answers across every template, strip conditional blocks, and lay out the tree — then finishes the parts that need judgment (git init, remote, sync-folder settings) by hand.
4. It verifies the result — no stranded placeholders, no empty frontmatter keys, status values consistent between `CLAUDE.md` and the user-facing guide — before reporting done.

An **adopt** mode handles the case where loose notes already exist: they move into `01 - Inbox/` untouched, ready for `ingest` to promote, rather than being reformatted into place.

## Repository layout

| Path | Holds |
|---|---|
| `SKILL.md` | The skill's own procedure — the interview, the build steps, the checks. |
| `assets/` | The vault template: `CLAUDE.md`, `README.md`, `docs/design.md`, the four skills, and the seeded `vault/` tree with its templates. |
| `reference/universal-truths.md` | The derivation behind every rule — why each one exists, and the scar that produced it. |
| `reference/storage-modes.md` | The three storage modes (git+remote, git-only, no-git) and their placeholder substitutions. |
| `scripts/scaffold.py` | The mechanical scaffolder: placeholder substitution, conditional stripping, tree creation. |

## What it deliberately doesn't do

No Dataview, Tasks, or Templater plugins; no task tracking; no vector store or embeddings; no MCP server; no schema validator (yet) — each is an omission with a stated reason in `reference/universal-truths.md`, not an oversight. And this is **not** the template for a personal vault built around daily notes and journals — that's a different spine entirely.
