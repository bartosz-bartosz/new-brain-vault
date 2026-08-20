---
name: ingest
description: Adds new knowledge to a structured Obsidian knowledge vault (a folder whose notes subfolder is laid out as 00 - MoC, 01 - Inbox, 02 - Notes, 03 - Sources), extracting what matters from raw material, routing each item to the note that owns it, and proposing every write before making it. TRIGGER when someone drops a file into 01 - Inbox/, pastes material meant to be recorded, shares a transcript, meeting notes, research, an export or a screenshot, or says any of "add this to the vault", "record this", "capture this", "ingest this", "we decided X", "turns out X" — and when a fact is stated that is clearly meant to outlive the conversation. SKIP when the user is asking a question rather than adding knowledge (that belongs to ask), when existing notes have already been edited by hand and need checking and landing rather than extracting (that belongs to review), when the request is a periodic whole-vault consistency or tidiness pass with no new material (that belongs to vault-healthcheck), when the request concerns the vault's own conventions, structure or tooling, and when the material is unrelated to the subject matter this vault documents.
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# /ingest — add knowledge to the vault

```
/ingest                          everything in 01 - Inbox/
/ingest <path> [<path>…]         named file(s)
/ingest  + pasted content        material pasted straight into the conversation
```

**Vault-agnostic.** Everything below keys on structure and tags, never on a particular subject or note title. Discover names; don't assume them. `CLAUDE.md`, at the folder containing the notes folder, is normative wherever it differs from this file — including its closed list of permitted `status:` values.

**Nothing is written until it has been proposed and confirmed.** That pause is the whole quality mechanism, because the person who produced the material is the only one who can catch a misreading, and only while they still remember what was said.

**Two rules govern everything you say and read here, and they are what keep this skill usable at 500 notes:**

- **The user needs enough to catch a misreading, and nothing to audit your reasoning.** *"This claim is going into that note"* is the whole job of the proposal. Why you chose that note, which precedent it follows, which rule you weighed — all of it stays out unless asked. Substance in, rationale out.
- **Vault size must never change how much you read.** You read two folder listings and the notes an item actually routes to. Nothing else. Consistency sweeps, contradiction hunts and tidiness checks belong to `vault-healthcheck`, which runs periodically over the whole vault so that this skill never has to.

## 1. Make sure you are looking at the current vault

There is no shared copy to pull. If the folder is synced by a file-sync service, check sync has settled — reading a half-synced folder misses notes, and writing into one produces conflicted duplicates nothing here will clean up. If you cannot tell, say so and ask.

## 2. Screen every file before extracting from any of them

**Sensitive data → halt.** Credentials of any kind. Personal data about an identifiable individual — a full name paired with a contact detail, a date of birth, a national ID, a home address, an individual record identifier. Confidential material — anything marked confidential, plus pricing, contract terms and commercial figures. Report what was found and where, write nothing, stage nothing, create no source note. A human redacts and re-drops. **Do not offer to promote "the clean parts"** — deciding what counts as clean is exactly the judgement that should not be automated.

**Do not over-fire.** Definitions, aggregate figures, vendor and system names, and people's names alongside their roles are all fine. The line is the individual record, not the mention. A screen that halts on the safe half gets switched off within a week.

In a batch the halt is **unit-scoped** (§3): the affected file and everything grouped with it drop out and are reported; unrelated units proceed. The unit is the boundary because a note promoted from a clean file in that unit would cite a source that cannot be recorded.

Be honest about what this screen is: by the time anything can be screened it has been read, and reading is transmission. **It prevents permanence, not disclosure** — and permanence is the irreversible half, since a synced file already exists in the provider's version history, its trash, and on every device the folder reaches.

**Out of scope → refuse and say why.** Test *subject*, not *vocabulary*: new material introduces new people and systems by definition, so sharing no entities with the vault is often what genuinely new knowledge looks like. **Unsure means ask.**

**Already ingested → say so and stop.** Check `03 - Sources/` under any name.

**In scope but empty → say that.** Scheduling threads and acknowledgements yield nothing, and "this produces nothing worth promoting" is a complete outcome. Inventing notes to justify a run is the failure this step prevents.

## 3. Group the batch into units

**A unit is one coherent body of knowledge** — one thing a reader would want to see landing together, and one changelog entry. Not one file, not one run.

- **Same event or topic → one unit**, however many files it spans. A transcript, the slides and the follow-up email are one event described three ways; split, they extract the same claim three times and miss where two of them jointly answer something neither answers alone.
- **Different events → separate units**, even on the same subject. A proposal too large to review is the same as no proposal.
- **Unclear → ask.**

State the grouping in one line, then run §4–§9 per unit, landing each before starting the next. Sequential deliberately: later units see what earlier ones wrote, so a repeated claim routes to the note that now exists. A declined unit leaves its files in `01 - Inbox/`.

## 4. Orient — two calls, always the same two

List `02 - Notes/` and list `00 - MoC/`. Filenames are the vault's vocabulary and links resolve by filename, so one listing tells you what exists and what a new title would collide with; the other tells you where new notes get registered. **Exclude `99 - Templates/` from every scan** — templates carry real tags and statuses, and their placeholder text reads like content.

That is the whole survey. Do not enumerate `03 - Sources/`, do not read notes you are not routing into, do not grep the vault for contradictions.

## 5. Pass one — enumerate everything, judge nothing

Go through the material start to finish and list **every** candidate item: a claim, a decision, an unknown, a definition, a figure, a correction, a name. Mechanical and exhaustive. Number it.

**This list is working material and is never printed.** It is your coverage guarantee, not the user's reading. Report counts.

## 6. Pass two — give every item exactly one disposition

| Disposition | When |
|---|---|
| **Promote** | A durable idea with no home yet → a new atomic note |
| **Fold** | Belongs to a note that already exists → name the note and the section |
| **Question** | A new unknown **someone is actually waiting on**, or **a contradiction between things the vault now asserts** → its own question note, registered in the questions index |
| **Resolve** | Settles an existing open question → close it properly (below) |
| **Decide** | A call that was genuinely settled → a dated decision note, registered in the decisions index |
| **Discard** | Noise, duplication, already recorded → one-word reason |

Routing is the retrieval problem run backwards and uses the same signals: **filename match** for a named entity, **question filenames** for open unknowns, catalog-shaped `reference` notes for terms and metrics.

**Route to the obvious home and move on.** If being certain would mean opening ten notes, you are no longer routing — pick the obvious one. A missed fold is cheap and `vault-healthcheck` is built to find it; ten notes read per item is what makes this skill unusable once the vault is large.

Three counterweights, all of which pull the same way:

- **Promote less than feels natural.** A one-hour meeting usually yields two or three notes. Worth recording but not worth a note → a line in an existing one. Only context for a decision nobody has made → leave it in the source, and the source is the record.
- **Ask less than feels natural**, and this is the half that gets forgotten, because raising a question feels like diligence rather than clutter. Loose notes are *supposed* to be ragged — gaps, contradictions, asides nobody followed up. **That is the normal texture of meeting notes, not a set of open questions.** A question note is earned when someone wants the answer and something is waiting on it. Same bar for `decision` and `proposal`: a durable artifact needs a person behind it, not just an observation.
- **Never translate to satisfy a convention.** Follow the vault's language rule; where it permits the material's own language, keep it — translating costs the exact wording and turns an artefact into a paraphrase. Sources keep whatever they arrived in, per write-once. Either way **one idea gets one note under one filename**: material arriving in a second language folds into the note that owns the idea, in that note's language. A translated twin is two notes claiming one idea.

### Closing a question properly

Only when the item genuinely settles it. A partial answer updates the Status line and leaves it open — the common case and the honest one. A real closure needs all four: `resolves:` on the decision, `status: resolved` and `resolved_by:` on the question, and its link moved to **Resolved** in the index. The question note is never deleted.

### Numbering a new question

Next unused integer above the highest that exists, scanning filenames, excluding templates. Permanent from the moment it is written.

## 7. Conflicts — only the ones that change this write

If the material disagrees with a note **you are routing into**, that disagreement is the finding: bring it to §8 and do not pick a winner.

**A conflict gets its own question note, and one line in each note it affects.** Never the argument, never both sides restated, never a `## Discrepancy` section — a contradiction written into the note it touches cannot be resolved, cannot be marked done, and turns a note about the subject into a note about the vault's own bookkeeping. The question note holds both sides with attribution and what would settle it; the affected notes say *"this is disputed, per [[Q<n> - …]]"* and nothing more.

- **Contradicts an `unverified` note** — the good case, this is verification. Move the claim across the believe/verify line, or correct it, and say which.
- **Contradicts a shipped decision** — **never** auto-supersede. Someone misremembering in a meeting is not a reversal.
- **Two sources disagree** — record both with attribution. Do not average them.
- **Duplicates existing knowledge** — write nothing, or strengthen the existing note's confidence.

**Everything else is not yours.** A disagreement between two notes you are not touching, an inconsistency inside an old meeting write-up, a stale annotation on an index — real findings, wrong skill. Do not chase them, do not report them, do not turn them into a decision for the user. `vault-healthcheck` sweeps for exactly these. One clause in the changelog entry is the most an incidental observation ever earns.

## 8. Propose in this shape, then stop

**This template is the only sanctioned output for this step.** Fill its slots; write no prose outside them. One line per item — a title, a type, what it holds. No rationale, no precedent, no rule names, no "deliberately not" paragraphs.

```
**<N> files → <M> units** — <one clause naming each>

**Unit <n> — <name>**

Landing
- **New** `<Title>` (`<type>`) — <one line>
- **Update** `<Note>` — <what changes>
- **Question** `Q<n> - <title>` — <who is waiting>
- **Decision** `<date> <Title>` — <what was settled>

Decide
- <one line, ending in your recommendation>

Skipped — <count> items (<short reasons>)
```

Rules for filling it:

- **Omit any empty section.** No "Decide: none".
- **`Decide` holds at most three items**, each one line with a recommendation the user can accept in a word. More than three means you are outsourcing your routing to the reader. Genuine blockers only: a real ambiguity, a screen you must not resolve alone, a conflict.
- **`Skipped` is a count plus short reasons** — *"9 items (branding, duplicates, scheduling)"*. Never a per-item list, never invisible: a reader who sees the count can challenge a bad discard.
- **Conflicts go in `Decide`**, one line each, stated as conflicts.
- **Rationale on request.** If asked why, explain then, at whatever length the question deserves.

Smell test: if one unit's proposal runs past about 150 words outside its lists, you are explaining rather than proposing.

Then stop and wait. **Partial confirmation must work** — "those four, not the other two" is a normal answer. What is declined stays in the source and can be promoted later.

## 9. Write — after confirmation, one unit at a time

Order matters, because sources are write-once and must be written complete:

1. **The source notes for this unit** — written once, in full: a provenance header above each file's material, kept **verbatim**, and the record of what was promoted out of it. Never before confirmation, because the yield is not known until then.
2. **The promoted notes** — new ones created, existing ones edited.
3. **Registration in the MoC layer** — new decisions in the decisions index, new questions in the questions index, every new note reachable from `Home`, and one dated entry appended to `Changelog.md`. Mechanical, easily forgotten, and the vault rots without it.
4. **Move the originals** out of `01 - Inbox/`, so the inbox empties by itself.

**Every file that arrives gets a verbatim source note, whoever wrote it.** Authorship is not the test and never was: a job posting, a candidate-facing brief, a facilitator script and a rubric are artefacts whose exact wording *is* the thing, and ours are no less so for being ours. A promoted note is an **addition** to the source, never a replacement for it — so a file is never summarised, restructured or paraphrased on the way in, and never "converted" into notes instead of being kept.

**Reach for `artifact-index` only when the material genuinely cannot be carried as text** — a PDF, a screenshot, a binary. It is not a way to avoid copying a long document, and using it that way loses the artefact the folder exists to preserve.

**Step 4 means move, not delete.** The inbox copy goes away only once its verbatim source note exists, or once the user says on the record that it need not be kept. Deleting first destroys the only copy the vault will ever have, and nothing here will report the loss.

Every promoted claim cites its source inline, in the sentence carrying it — `per [[2026-08-12 Discovery call]]`. Note → source note → raw material has to hold on its own, without reference to any version history.

**The changelog entry is a log line, not a write-up.** One dated entry per unit: what landed, which notes it touched, and any call made against a rule — because that last one is the only record such a call will ever have. A few lines. Not the rationale you kept out of §8; the entry is a record of what changed, and a reader scanning ten of them must be able to see the shape of the vault's history without reading an essay per unit. Never a per-note history section inside a note — the changelog lives in exactly one file.

### The light path

A fact stated in conversation, meant to outlive it, does not need a source file. Edit the note it belongs to and carry provenance in the sentence — *"API access confirmed by the client's COO, 2026-08-14, in conversation."* Files and meetings always get a source note; a single sentence does not.

## 10. Never

- **Never write before confirming.** Not a note, not a source, not a stub.
- **Never write sensitive data**, and never resolve by yourself the question of whether something counts.
- **Never rewrite a shipped decision**, or supersede one without being asked.
- **Never edit anything already in `03 - Sources/`** — including reformatting it to match a convention adopted later. The one exception is repairing a wikilink whose target got renamed.
- **Never drop an enumerated item without a disposition**, and never hide the discards behind silence.
- **Never invent a note to make a run feel productive.** "Nothing here is worth promoting" is a good outcome.
- **Never delete an inbox file that has not been preserved verbatim**, and never summarise a file instead of keeping it.
- **Never write vault bookkeeping into a note.** A contradiction gets a question note and a one-line mention; why a note is shaped the way it is goes in `Changelog.md` or nowhere. Confidence about a claim travels with the claim — that much belongs in the note.
- **Never bundle an artefact with the criteria for judging it.** They are read by different people at different moments; that is two notes and a small index over them, not one long note.
- **Never leave a new note unregistered** in the index that should carry it.
- **Never process a batch as one undifferentiated lump.**
- **Never print the enumeration, and never narrate your reasoning unasked.** The proposal is a manifest, not an argument.
- **Never widen past the material in front of you.** Notes you are not routing into are not your business this run; that is what `vault-healthcheck` is for.
