# new-brain-vault

A [Claude Code](https://claude.com/claude-code) skill that scaffolds an atomic-note knowledge-base vault: a fixed six-folder Obsidian layout, a `CLAUDE.md` holding the schema and rules, a template per note type, and four vault-local skills that read the vault, write to it, check hand edits, and sweep it for drift.

One run of `/new-brain-vault` produces a working vault — folders, conventions, templates and tooling — for a client project, a department, a small team, or one person.

## Install

`SKILL.md` sits at the repo root, so the repo *is* the skill directory — clone it into a skills folder:

```bash
# available everywhere
git clone git@github.com:bartosz-bartosz/new-brain-vault.git ~/.claude/skills/new-brain-vault

# or just in one project
git clone git@github.com:bartosz-bartosz/new-brain-vault.git .claude/skills/new-brain-vault
```

## Use

Run `/new-brain-vault`, or just ask for a new knowledge base. The skill asks five questions in one pass, each with a recommendation so the answer can be a nod:

| Question | Notes |
|---|---|
| **Name** | Title Case with real spaces. Used twice — root folder and notes folder. |
| **Scope** | One sentence for what belongs, plus an explicit list of what does not. The negative half is required; `ingest` refuses material on it. |
| **Storage mode** | A (git + remote), B (git, no remote), C (no git). C is the default. |
| **Working language** | One language, or more than one if the material genuinely is. |
| **Anchor subject** | A standing subject the work orbits — a client, a product, a team — or `none`. |

It restates the resolved answers, builds the tree, then verifies its own output: no stranded placeholders, no empty frontmatter keys, status values consistent between `CLAUDE.md` and the user guide.

**Adopt mode.** If the target folder already holds loose notes, they move into `01 - Inbox/` untouched — not into `02 - Notes/`. Promoting them is `ingest`'s job, which reads each one and proposes before writing.

## What it builds

```
<Vault Name>/                  ← Claude Code opens here. Tooling and docs, no notes.
├── CLAUDE.md                  ← scope, schema, rules — what's always true
├── README.md                  ← where a person starts
├── docs/design.md             ← how the vault is built, what's unsettled
├── .claude/skills/            ← ask, ingest, review, vault-healthcheck
└── <Vault Name>/              ← the notes folder. Obsidian opens here.
    ├── 00 - MoC/              ← indexes: notes that only point at other notes
    ├── 01 - Inbox/            ← raw drops awaiting ingest; usually empty
    ├── 02 - Notes/            ← every atomic note, flat, typed by tag
    ├── 03 - Sources/          ← raw input, write-once
    ├── 98 - User Guide/       ← notes about the vault itself, tagged `meta`
    └── 99 - Templates/        ← blanks, excluded from every scan
```

The six folders are fixed — there is no seventh, and `02 - Notes/` gets no subfolders. The only structural move is adding an index in `00 - MoC/`. Numbers `04`–`97` are left free for a future layer.

The root and notes folders **share a name on purpose**. Obsidian labels a vault by the folder you open, so a generic inner name like `vault` makes every knowledge base on the machine look identical in the switcher and gets the root folder opened by mistake.

## Note types

Type is carried by tag, never by folder. One type tag per note.

| Type | Tag | Filename | Write pattern |
|---|---|---|---|
| Concept | `concept` | `Ingestion Pipeline.md` | Edit in place |
| Decision | `decision` | `2026-08-12 Adopt X.md`, verb-led | Append-only |
| Open question | `question` | `Q21 - Does the API expose claim status.md` | Status updated inline |
| Proposal | `proposal` | `2026-08-12 <title>.md` | Mutable until adopted or dropped, then frozen |
| Reference | `reference` | `Glossary.md`, `Metric Catalog.md` | Edit in place; catalogs grow by appended rows |
| MoC | `moc` | `Open Questions.md` | Churns freely — links only |
| Source | `source` | `2026-08-07 <topic>.md` | Write-once |

Templates ship for all seven, plus a `Session` variant of `source` for meetings and calls, plus an `Anchor` template if an anchor was declared. Question numbers are permanent — never reused, never renumbered.

`status:` is a closed vocabulary, because retrieval ranks notes by it:

| Type | Permitted `status:` |
|---|---|
| `concept` | `stub` → `exploratory` → `evolving` → `stable` |
| `decision` | `active` \| `superseded` |
| `question` | `open` \| `resolved` |
| `proposal` | `exploratory` → `draft` → `adopted` \| `dropped` |
| `reference`, `moc`, `meta` | `live` |
| `source` | omitted, or `unverified` |

`unverified` sits outside the concept ladder and outranks it: a note at any maturity can carry it. A value outside these tables is a defect.

## The four skills it installs

They land in the vault's own `.claude/skills/`, so they are available whenever Claude Code is opened at the vault root. You never name one explicitly; Claude picks from how you ask.

| Skill | Does | Reads |
|---|---|---|
| **`ask`** | Answers a question from the vault. Quotes notes rather than paraphrasing, and carries each note's stated confidence into the answer. | Read-only — the fewest notes needed |
| **`ingest`** | Routes new material — a transcript, a decision, a pasted fact — into the note that owns it. Proposes every write before making it. | Two listings plus the notes it routes into |
| **`review`** | Checks and lands notes edited by hand in Obsidian: screens for sensitive data, checks the rules a text editor can't enforce, finds what should change as a consequence. | The changed notes and what they touch |
| **`vault-healthcheck`** | Periodic whole-vault pass: unregistered notes, broken and stale links, schema violations, placeholder text, near-duplicates, stale index annotations, contradictions. Proposes fixes in one batch. | Everything — the only skill that may |

The first three are bounded so they stay fast in a vault of hundreds of notes, and they defer their leftovers to `vault-healthcheck`. Run it periodically — after a busy stretch of ingests, or before relying on the vault for something that matters — not as an epilogue to every ingest.

## After it runs

1. Open the **inner** folder in Obsidian — the one named after the vault, not the root holding `CLAUDE.md`.
2. Set Obsidian's attachment location to `03 - Sources/`.
3. Start at the vault's `README.md`, then `98 - User Guide/User Guide`. Navigation begins at `00 - MoC/Home`, never the file tree.
4. Mode C under a sync service: exclude `.obsidian/workspace.json` and `.obsidian/cache` from sync.

## Storage modes

Storage is the one axis that varies. **A** (git + remote) lands changes through branch → commit → push → PR and gives `review` a diff to read. **B** (git, no remote) commits and stops. **C** (no git) writes the files, so `review` asks what was edited and `Changelog` is the only audit trail. The root layout is identical in all three, so git can be added later without restructuring anything. Full comparison in `reference/storage-modes.md`.

## Repository layout

| Path | Holds |
|---|---|
| `SKILL.md` | The skill's procedure — interview, build steps, checks |
| `assets/` | The vault template: `CLAUDE.md`, `README.md`, `docs/design.md`, the four skills, the seeded notes tree and its templates |
| `scripts/scaffold.py` | Placeholder substitution, conditional stripping, tree creation, the mechanical checks |
| `reference/universal-truths.md` | Why each rule exists |
| `reference/storage-modes.md` | The three modes and their placeholder substitutions |

## Not included

No Dataview, Tasks or Templater plugins. No task tracking. No vector store or embeddings, no MCP server, no schema validator. Each omission has a stated reason in `reference/universal-truths.md`.

This is also **not** the template for a personal vault built around daily notes, journals and task lists — that is a different structure.
