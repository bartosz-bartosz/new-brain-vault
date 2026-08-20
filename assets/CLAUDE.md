# {{VAULT_NAME}}

**This file states what is always true about this vault** — its scope, its structure, its schema, and the rules that hold no matter who is using it or what for. It does not describe procedures. Steps for a particular task live in the skill for that task; reasons and roadmap live in `docs/`; a plain-language tour for people lives in `98 - User Guide/` inside the notes folder, starting from `User Guide`. Where those explain the same thing, this file is the normative one.

**Questions about what this vault knows are answered through the `ask` skill**, whether or not anyone types `/ask`. That includes questions that look easy. A vault holds a great deal that is explicitly unverified, and an answer given from memory is indistinguishable from a sourced one at the point it is read — which is the whole reason the skill exists. Questions about the vault's own conventions or tooling are a different thing and are answered from this file, `README.md` and `docs/`.

## What this is

{{SCOPE_SENTENCE}}

**Scope is one thing.** {{SCOPE_STATEMENT}} Nothing else belongs here — {{OUT_OF_SCOPE}}. Internal use only; nothing in this vault is client-facing.

There is one scope, so no note carries a scope tag. **If you find yourself wanting one, you have two vaults, not one** — and splitting is cheaper than the alternative, because a vault covering two subjects can never answer "what do we know about this" without qualifying every answer.

```
{{VAULT_DIR}}/             ← Claude Code opens here.
├── CLAUDE.md              ← this file
├── README.md              ← where to start, for a person landing on the folder
├── .claude/skills/        ← one skill per task. Procedures live here, not above.
├── docs/                  ← how the vault itself is built: design, rationale, roadmap
└── {{NOTES_DIR}}/         ← the notes folder. Obsidian opens here. Notes only.
    ├── 00 - MoC/          ← indexes: notes whose job is to point at other notes
    ├── 01 - Inbox/        ← raw drops awaiting ingest. Should usually be empty.
    ├── 02 - Notes/        ← every atomic note, flat. Type carried by tag.
    ├── 03 - Sources/      ← raw input, write-once
    ├── 98 - User Guide/   ← about the vault itself, not the subject
    └── 99 - Templates/
```

**Those six folders are the whole structure, and they are fixed.** They are not six subjects — they are six *ways a note is read and written*: indexes churn and hold no knowledge, the inbox is transient, atomic notes are the knowledge, sources are write-once and never reformatted, meta notes are about the vault, templates are blanks. That distinction is durable, which is why the set never has to change when the work does. A folder named after a *subject* is the thing this layout exists to avoid — it stands ahead of the work, and it duplicates what the tag already says.

The numbers `04`–`97` are a deliberate gap. If a genuinely new *way of reading and writing* ever earns a layer, it takes a number in that range rather than starting a second convention.

Tooling — skills, scripts, validators — lands at the vault's root folder beside `docs/`, never inside the notes folder. Obsidian's search and graph stay free of code.

**The notes folder carries the vault's own name, not the word `vault`, and that is deliberate.** Obsidian labels a vault by the folder you opened, so a machine holding several of these gets an unusable switcher — every entry reading `vault` — and someone eventually opens the root folder instead, which pulls `CLAUDE.md`, `docs/` and `.claude/` into Obsidian's search and graph. Naming it after the vault makes the right folder the obvious one to open. Nothing keys on the name: the notes folder is identified by containing `00 - MoC/` and `02 - Notes/`, so it can be renamed without breaking a skill, and paths written below are relative to it wherever that is clearer.

`98 - User Guide/` holds the only notes in the vault that are about the vault rather than about the subject, and it is held apart from `00 - MoC/` and `02 - Notes/` for exactly that reason — a scan of either folder for subject knowledge should never turn up a note about how to use the tool. It follows the same shape as the rest of the vault, at a scale small enough to stay flat: `User Guide` is a thin MoC, and everything it links to — `Vault Structure`, `How This Works`, `Navigating Notes`, `Working With Claude` — is atomic. Notes here carry the tag `meta` rather than one of the types below.

**`99 - Templates/` is excluded from every scan.** Templates carry the same tags and the same statuses as real notes, so a frontmatter grep, a tag enumeration or a full-text search can land on a skeleton and read its placeholder text as fact. Every lookup excludes that folder.

**Navigation starts at `00 - MoC/Home.md`, never at the file tree.** `02 - Notes/` is flat and its listing order carries no meaning, so reading the folder top to bottom tells you nothing. From a cold start: `Home` for status and the whole tree, then the open-questions index for what is unknown and what blocks, then whichever notes those point at.

## The one invariant

> **A note either holds one idea, or it points at other notes.** The first kind lives in `02 - Notes/`, flat. The second kind lives in `00 - MoC/`.

Everything else follows from this. `02 - Notes/` has no subfolders on purpose: no structure is imposed before we know what structure the work actually wants. The general→specific tree lives in the MoC layer, where re-grouping costs one edit and moves no files.

If `02 - Notes/` ever grows an obvious cluster, folders can be introduced later and **no link breaks** — Obsidian resolves wikilinks by filename, not by path. Flat is the option-preserving choice, not a permanent one.

### How structure grows

Adding a MoC is the only structural move available, and that is deliberate — it is how structure arises here, from the work rather than ahead of it.

- A MoC is created when a cluster has **earned** one: roughly five or more related notes that a reader would want to enter through a single door. Never for a category that so far has only a name.
- **One named exception: an artefact plus its apparatus earns a door at two members.** A document kept verbatim in `03 - Sources/` and the criteria note that judges it are not a thematic cluster waiting to reach five — they are one thing with parts read by different people at different moments, and they will accrete more. The alternative is a single note holding both, which breaks the one invariant above it.
- Grouping *inside* a MoC is free to change whenever the work reorganises itself. The atomic notes underneath are not — they keep their filenames, because links key on them.
- Every atomic note is reachable from `Home` within a hop or two. A note no MoC links to either belongs in an existing one, or is evidence that the cluster it implies has just earned a new one. That is how drift shows up.
- A MoC holds no knowledge of its own. An explanation that finds its way into one wants to be an atomic note instead.

The two indexes every vault of this shape eventually grows — `Open Questions.md` and `Decisions.md` — are created the day they have a first member, and not before. An index announcing that it is empty is a heading over nothing.

## Note types

Every note declares its type by tag, and the tag is what carries the type — never the folder it sits in. A folder and a tag that both encode type will eventually disagree, and then neither can be trusted. Almost everything lives in `02 - Notes/`, flat; only MoCs and raw sources are held apart, and they are held apart because they are read and written differently, not because they are a different subject. Filenames are dated only where the date is part of the identity.

| Type | Tag | Filename | Write pattern |
|---|---|---|---|
| Concept | `concept` | `Ingestion Pipeline.md` | Slow edit in place. |
| Decision | `decision` | `2026-08-12 Adopt X.md` — verb-led | **Append-only.** |
| Open question | `question` | `Q21 - Does the API expose claim status.md` | Status updated inline as things move. |
| Proposal | `proposal` | `2026-08-12 <title>.md` | Mutable until adopted or dropped, then frozen. |
| Reference | `reference` | `Glossary.md`, `Metric Catalog.md` | Slow edit in place; catalogs grow by appended rows plus a dated revision log. |
| MoC | `moc` | `Open Questions.md` | Churns freely — it is only links. `Changelog.md` is the one exception: append-only. |
| Source | `source` | `2026-08-07 <topic>.md`, or the material's own title | **Write-once.** |
<!-- IF:ANCHOR -->
| {{ANCHOR_TYPE}} | `{{ANCHOR_TAG}}` | `{{ANCHOR_NAME}}.md` | Slow edit in place. |
<!-- /IF:ANCHOR -->

One type tag per note. A second tag is added only when it earns a real query — the same bar a MoC has to clear. `meta` is outside this vocabulary rather than another type: it marks a note as being about the vault itself, and belongs only to notes in `98 - User Guide/`.

<!-- IF:ANCHOR -->
`{{ANCHOR_NAME}}` is the **anchor note** — the standing description of the subject this work orbits. There is exactly one, and every note needing that context **links to it rather than restating it**. Facts about who or what {{ANCHOR_NAME}} is, who the people are and what systems they run are maintained there and nowhere else.
<!-- /IF:ANCHOR -->

All files use YAML frontmatter, tags in inline flow style (`tags: [concept]`). Dates are always `YYYY-MM-DD` — a key that holds a month is named so it says so (`started_month: 2025-11`), never a month in a date field.

### The status vocabulary is closed

`status:` is not free text. Retrieval ranks candidate notes by authority using this field, so a value nobody enumerated silently mis-ranks the note that carries it.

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
<!-- IF:ANCHOR -->
| `{{ANCHOR_TAG}}` | `active` |
<!-- /IF:ANCHOR -->

`unverified` is orthogonal to the concept ladder and outranks it: a note at any maturity carries `unverified` wherever belief outruns verification. A value outside this table is a defect, not a nuance — adding one is an edit to this file.

### A question note is earned two ways

Either **someone is actually waiting on the answer** and something is held up by not having it, or **the vault has recorded a contradiction** — two notes, or two sources, asserting things that cannot both be true.

The second half exists because a contradiction is a *defect the vault must be able to close*, and it has exactly one honest home. Written into whichever note it touches, it cannot be resolved, cannot be marked done, and quietly turns a note about the subject into a note about the vault's own bookkeeping. So the contradiction gets its own question note, and the affected notes carry **one line** pointing at it — never the argument, never both sides restated. When it is settled, the question closes the normal way and the affected notes are corrected; the mention goes away with the disagreement.

A ragged aside in a meeting write-up is still not a question. Gaps, trailing-off and unfollowed tangents are the normal texture of raw material, not a supply of open questions. What earns a note is an actual incompatibility between things the vault now asserts.

### Question numbering is permanent

A question note keeps its number in the filename so it holds a stable identity while the grouping in `Open Questions` changes freely. Numbers are never reused and never renumbered, because both inbound links and the index key on them; a new question takes the next unused integer above the highest that exists. The separator is a **plain hyphen**, not an em dash. `blocking: true` means work genuinely stops — the ⚠ Blocking section of `Open Questions` is keyed on that field, and it is worthless if it fills up.

<!-- IF:REMOTE -->
Numbers are permanent **once a question note reaches `main`**. Before that they are not: two branches will both claim the next free number, git will not flag it because the filenames differ, and the duplicate surfaces only after merge. A question note that has not yet been merged may therefore be renumbered, and the second branch to merge is the one that moves.
<!-- /IF:REMOTE -->

## How a note is shaped

The templates in `99 - Templates/` are a **menu, not a checklist.** Three things are required of any note: frontmatter, an H1, and — for everything except decisions and questions — a one-line callout saying what it is. Everything after that exists because the note has something to put there.

- **No heading over nothing.** A section is omitted rather than filled with "(none yet)" or a placeholder. An empty section is a promise the note doesn't keep.
- **No empty frontmatter key.** `resolved_by:`, `supersedes:`, `superseded_by:`, `resolves:` and `participants:` appear the day they have a value, not held blank against the chance.
- **No `## See also` section**, anywhere except a MoC. Obsidian's backlinks pane already answers "what points here", and outbound links belong in the sentence that gives a reader a reason to follow them. A MoC is exempt because a MoC *is* a list of links; that is the whole of its job.
- **No "Role in this work" section.** There is one scope. A sentence on why a note matters goes in its callout or its prose, not under a heading of its own.
- **No vault bookkeeping inside a note.** A note holds knowledge about the subject. Why it was written in one language, which precedent its shape follows, what an earlier version said, how it differs from a note someone might confuse it with, an argument about a disagreement elsewhere in the vault — none of that is subject knowledge, and all of it reads as content to whoever finds the note later. **The line is that confidence travels with the claim and bookkeeping does not.** `status: unverified`, a sentence marking a figure as our reading rather than established, an inline `per [[source]]` — those qualify the claim they sit beside and belong in the note. A recorded contradiction belongs in its own question note, with one line here pointing at it. Everything else belongs in `Changelog.md` or nowhere.
- **Length follows content.** Most atomic notes fit on a screen. A long one is usually holding two ideas.
- **The H1 mirrors the filename**, minus the date a dated filename already carries: `2026-08-12 Adopt X.md` has the H1 `# Adopt X`. A question note is the exception — it keeps its number, because the number is its identity.

Structure that has to be argued for is structure worth having. Structure that arrives because a template had a slot for it is what makes a knowledge base tiring to read.

## Formatting

**Prose is not hard-wrapped.** One paragraph, one line; one list item, one line; the editor soft-wraps. A fixed column width buys nothing for prose, and Obsidian silently unwraps any paragraph a human edits, so a wrapped vault becomes a half-wrapped one within a few sessions.

This holds for everything authored here: the notes folder, `CLAUDE.md`, `README.md` and `docs/`. It does not hold for received material in `03 - Sources/`.

Em dashes are fine in prose. In filenames and H1s they render inconsistently outside Obsidian, so both use a plain hyphen.

Tables, code fences and YAML frontmatter are exempt from all of the above.

Wikilinks resolve by filename across the whole vault, so they never carry a path: `[[Ingestion Pipeline]]`, never `[[02 - Notes/Ingestion Pipeline]]`. An unresolved `[[link]]` is a legitimate marker that a note is worth writing, not a defect — content is never invented to satisfy one.

**Notes are written in {{LANGUAGE}}.** A source keeps whatever language it arrived in, per write-once; promoted notes are written in {{LANGUAGE}} and quote the original inline where the exact wording carries meaning. A bilingual vault fragments search, links and glossary terms.

## Where knowledge lives

| Material | Belongs in |
|---|---|
| Meeting, brainstorm, pairing session | `03 - Sources/` (template: Session) |
| Transcript, research report, export, anything third-party | `03 - Sources/` (template: Source) |
| Anything pasted in whole, screenshots, attachments | `03 - Sources/` |
| A file dropped for later processing | `01 - Inbox/` — transient; empty once ingested |
| A durable idea that came out of a source | atomic note in `02 - Notes/` |
| A settled call | `02 - Notes/YYYY-MM-DD <verb-led title>.md`, tagged `decision`, registered in `Decisions` |
| A direction not yet settled | `02 - Notes/YYYY-MM-DD <title>.md`, tagged `proposal` |
| A new unknown | its own question note, registered in `Open Questions` |
| A term or a metric that wants defining | the note tagged `reference` — a glossary or a catalog |
<!-- IF:ANCHOR -->
| Who or what {{ANCHOR_NAME}} is — people, systems, shape | the note tagged `{{ANCHOR_TAG}}`, in `02 - Notes/` |
<!-- /IF:ANCHOR -->

**Knowledge never lands silently.** What gets promoted out of a source is proposed and confirmed before it is written — the person who produced the material is the only one who can catch a misreading, and they can only do it while they are still in the room. The steps for doing that are a procedure, not an invariant; they live with the ingest skill.

**Less is promoted than feels natural.** The failure mode here is not a missing note but a vault of plausible notes nobody needs, where every heading is filled and nothing signals what matters. A source yielding two real ideas produces two notes. Something worth recording but not worth a note becomes a line in an existing one. Something that is only context for a decision nobody has made yet stays in the source, and the source is the record.

## What each note type promises

### Sources are write-once, formatting included

**`03 - Sources/` is exempt from the shaping and formatting rules above, and write-once outranks both.** Once a source note has landed it is not edited, not tidied, not corrected, and not reformatted — not even to bring it in line with a convention adopted later. It keeps whatever wrapping and structure it arrived with. The point of the folder is that it still says exactly what it said on the day it landed; a cleanup pass that rewrites the sources destroys the only thing they were for.

**Every file that arrives lands here verbatim, whoever wrote it.** Authorship is not the test — a document we wrote ourselves is an artefact whose exact wording is the thing, no less than a transcript from outside. A file is never summarised, restructured or paraphrased on its way in, and a note promoted out of it is an addition, never a replacement. The test is only whether it arrived as a discrete document.

Two shapes land here, and the rule covers both:

- **Received or authored material** — a transcript, a research report, an export, a document we wrote ourselves. A short provenance header we wrote sits above a `---` rule; everything below it is the material, unchanged.
- **An artifact index** — our own description of binaries and unreadables sitting beside it (PDF, HTML export, screenshot). Entirely our prose, and still frozen once written, because it is the record of what arrived. **This shape is for material that genuinely cannot be carried as text, and is never a substitute for text we could have kept.** Reaching for it to avoid copying a long document is how the vault loses the artefact it was supposed to be preserving.

**The original leaves `01 - Inbox/` only once its verbatim source note exists** — or once someone says on the record that it need not be kept. Deleting an inbox file before it has been preserved destroys the only copy the vault will ever have, and nothing here will report the loss.

The one thing that may be touched afterwards is a wikilink whose target got renamed. The alternative is a knowingly broken link, and that is a reference repair rather than an edit.

### Decisions are append-only

A decision is reversed by writing a **new** dated note with `supersedes:` set, and `superseded_by:` set on the old one. A detail is corrected by a new note that *amends* it, saying so in both. The body of a decision that has shipped is never rewritten — the trail of how thinking changed is the point. Every decision is registered in `00 - MoC/Decisions.md`.

A decision that answers an open question carries `resolves:`; the question note gets `status: resolved` and `resolved_by:`, and its link moves to **Resolved** in the index. A question note is never deleted.

<!-- IF:NOGIT -->
Nothing enforces this. There is no version history under this vault, so a rewritten decision leaves no trace and no tool will ever report it. The rule is the whole of the enforcement — which is why it is stated here at this length, and why the review skill asks outright what was edited rather than working it out.
<!-- /IF:NOGIT -->

### There is no standing synthesis

"What is the current state of X" is answered by **reading**: the note for X, plus the newest decisions that mention X, synthesized in the moment. That synthesis is not written to a file unless a snapshot is explicitly wanted. Standing documents like `Architecture.md` or `Current State.md` go stale within weeks and then actively mislead, so this vault does not keep any.

### The changelog is a log of events, not a standing document

`00 - MoC/Changelog.md` is the one exception to "MoCs churn freely": it is append-only, exactly like a decision, except kept as one file instead of one per event. Every ingest appends a single dated entry — what changed and where it landed, linking back to the unit's source note — and past entries are never rewritten or reorganized, even once the notes they point at have moved on. This does not contradict "no standing synthesis": the changelog never claims to describe the current state of anything, only the sequence of what changed and when.

<!-- IF:GIT -->
Git records what changed at the commit level; the changelog is the one place to scan every addition in order without walking history note by note. A `/review` commit of hand-edited notes does not get an entry — the changelog tracks ingest runs.
<!-- /IF:GIT -->
<!-- IF:NOGIT -->
**In this vault the changelog is the only audit trail there is.** Nothing else records how the vault reached its current shape. Ingest and review both append here — a hand edit is as much a change as an ingest, and without this file nothing would remember it. So does vault-healthcheck, but **only when a run actually changed something**: a pass that found nothing, or that only reported, writes nothing, because a log full of "checked, all fine" is noise in the one file meant to be signal.
<!-- /IF:NOGIT -->

Do not add a per-note history section to an individual note. The changelog is the one sanctioned log, and it lives in exactly one file.

### Confidence travels with the note

Much of what is written here will never have been verified. Those notes say so in their own words, at the top, and carry `status: unverified`. They separate *what we believe* from *what we must verify* rather than blending the two, because written-down impressions become unquestioned facts within about a week.

**That marking is part of the content, and it travels.** Anything drawn out of this vault carries the confidence the note gave it — an unverified claim repeated without its warning has been silently promoted to fact. The same holds at the boundary: knowledge that came from the vault and knowledge that came from somewhere else are different things, and a reader who cannot tell them apart has lost the only safeguard the vault provides.

## Never write sensitive data

Credentials and secrets, personal data about identifiable individuals, and confidential material are never written into this vault — not in `02 - Notes/`, not in `03 - Sources/`, not in `01 - Inbox/`.

- **Credentials** — API keys, tokens, passwords, private keys, connection strings, `.env` contents, anything that authenticates to a real system.
- **Personal data** — a full name paired with a contact detail, a date of birth, a national ID, a home address, or an individual record identifier.
- **Confidential material** — anything marked confidential, plus pricing, contract terms and commercial figures.

**Aggregate and definitional material is fine**, and this half matters as much as the other: metric definitions, vendor and system names, staff names alongside their roles, organisation-level figures. The line is the individual record, not the mention. A screen that over-fires is a screen that gets ignored.

Redact before a file enters `01 - Inbox/`, or keep it out entirely and write a note *about* it instead. In doubt, it does not get written — ask.

**The screen protects permanence, not disclosure.** By the time anything can be screened it has been read, and reading is transmission — say that plainly rather than implying a firewall. Permanence is the half that cannot be undone.

<!-- IF:GIT -->
Git history is permanent: a commit that lands cannot be quietly withdrawn. If sensitive data does land in a commit, it needs a history rewrite<!-- IF:REMOTE --> and a force-push that breaks every clone<!-- /IF:REMOTE -->. That gets said immediately rather than hoped away.
<!-- /IF:GIT -->
<!-- IF:NOGIT -->
There is no commit history here, and that changes nothing about permanence. A file in a synced folder already exists in the provider's version history, in its trash, and on every other device the folder reaches; deleting it locally undoes none of that. Anything written through Claude was transmitted to an API before it was saved.
<!-- /IF:NOGIT -->

## Out of scope

**Tasks are not tracked here.** A dedicated task tracker handles that. A `## Tasks` list inside a note is fine as a side note; no task infrastructure is built around it, and no task queries or dashboards.

**No plugins are assumed.** No Dataview, no Tasks, no Templater. Templates use Obsidian's core `{{date:YYYY-MM-DD}}` and `{{title}}` variables, which are **not** substituted when a file is written directly — fill them in by hand. Every index in `00 - MoC/` is hand-curated, and the one-line annotation on each link is the point: it is a precomputed relevance judgement that a generated list cannot make, and it is what lets a reader skip most notes rather than open all of them.

**Procedures are not described here.** How to ingest a file, how to answer a question, how the review flow works — those belong to the skill that performs them. `docs/` holds the design, the reasons behind the rules above, and what is still unsettled.
