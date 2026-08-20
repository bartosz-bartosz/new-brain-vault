---
name: vault-healthcheck
description: Runs a periodic whole-vault consistency and tidiness pass over a structured Obsidian knowledge vault (a folder whose notes subfolder is laid out as 00 - MoC, 01 - Inbox, 02 - Notes, 03 - Sources) — finding unregistered notes, broken and stale links, schema violations, placeholder text, duplicate or near-duplicate notes, stale index annotations and contradictions between notes, then proposing fixes in one batch. TRIGGER when someone asks for a vault healthcheck, a consistency check, a tidy-up or an audit, asks "what is broken/stale/orphaned/inconsistent here", asks whether the vault has drifted, or wants a periodic maintenance pass with no particular change in mind. SKIP when new raw material is being added (that belongs to ingest), when a specific set of hand edits needs checking and landing (that belongs to review), and when the user is asking a question about vault content (that belongs to ask).
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# /vault-healthcheck — the periodic whole-vault pass

**This is the one skill allowed to read the whole vault.** `ingest` reads two listings and the notes it routes into; `review` reads the changed notes and what they touch. Both are deliberately bounded so they stay usable when the vault is large, and both defer their leftovers here. This is where the leftovers get caught.

Run it periodically — after a busy stretch of ingests, before relying on the vault for something that matters, or on whatever cadence the person maintaining it prefers. Not after every ingest; the point of bounding the other skills is lost if this one runs as their epilogue.

**Vault-agnostic.** Keys on structure, tags and frontmatter, never on a particular subject or note title. `CLAUDE.md`, at the folder containing the notes folder, is normative wherever it differs from this file — it holds the closed list of permitted `status:` values, the type vocabulary, and the note-shaping rules this skill checks against. **Read it first**, every run: checking a vault against a remembered schema is how a healthcheck reports drift that does not exist.

**Detection and repair are separate.** Find everything, propose in one batch, fix only what is confirmed.

## 1. Establish the ground

- Check sync has settled and no conflicted duplicates exist. A conflicted pair means two devices edited one note and the service gave up — report it and stop, because every check below would be reading an arbitrary half.
- Note a stray `.obsidian/` in the **root** folder, beside `CLAUDE.md`: Obsidian was opened one level too high, which pulls the docs and skills into its search and graph.
- Read `CLAUDE.md` for the schema. Exclude `99 - Templates/` from every scan that follows — templates carry real tags and statuses and their placeholder text reads like content.

## 2. What to check

Grouped by severity, because that is how the report is ordered. Cheap mechanical checks first; the judgment ones are last and are the reason this is a skill rather than a script.

### Broken — something does not resolve or cannot be found

- **Unresolved wikilinks.** Resolve every `[[link]]` against filenames across the whole vault. An unresolved link is legitimate when it marks a note worth writing — that is the convention — so the finding is not the link itself but the link that looks like breakage: one whose target used to exist, one that differs from a real filename by a rename-shaped edit, or one nobody would read as a deliberate stub.
- **Unregistered notes.** Every atomic note belongs to a MoC and must be reachable from `Home` in a hop or two. A note nothing links to is invisible to the reader and to retrieval. Report the orphans; a cluster of them is usually evidence that a MoC has been earned rather than that each needs a home.
- **Notes missing from the changelog.** Notes that exist but were never recorded as arriving — in a vault with no version history, the only way an unrecorded write shows up at all. **Do this as a plain filename grep against `Changelog.md`, nothing more.** Entries name notes in prose, so matching them semantically means reading the whole log and reasoning about every entry, which is the unbounded behaviour this skill's caps exist to prevent. A filename that appears nowhere in the log is the finding; anything subtler is not worth the read.

### Wrong — the note violates the schema

- **No type tag, or more than one.** Type is carried by the tag, never by the folder, and every routing decision downstream keys on it.
- **`status:` outside the closed list** for that type. Retrieval ranks on this field, so an invented value silently mis-ranks the note that carries it.
- **Empty frontmatter keys** held blank against future use — `resolved_by:`, `supersedes:`, `participants:` and the like appear the day they have a value.
- **Question-note identity broken** — a number duplicated across two notes, a number missing from a filename, or an `id` that no longer matches the filename. Numbers are permanent and never reused; this is the one identifier the vault treats as stable.
- **A resolved question that is not properly closed**, or a closure missing one of its four parts: `resolves:` on the decision, `status: resolved` and `resolved_by:` on the question, and the link moved to **Resolved** in the index.
- **Frontmatter dates in the wrong shape** — `YYYY-MM-DD` everywhere, and a key holding a month named so it says so.

### Untidy — real but nobody is blocked

This is the linter the other skills deliberately deferred until the conventions had seen real use. They have now.

- **Vault bookkeeping written into a note.** A section arguing a contradiction rather than linking the question note that owns it; a sentence explaining why the note is in the language it is in, which precedent its shape follows, or how it differs from a note someone might confuse it with. Confidence about a claim is not bookkeeping and stays — `status: unverified`, "this is our reading rather than established", an inline `per [[source]]`. The test is whether it qualifies a claim or explains the vault.
- **An artefact bundled with the criteria for judging it** — a brief and its rubric, a script and its scoring table, in one note. Two things read by different people at different moments, which the invariant makes two notes and a small index.
- **A file in `03 - Sources/` that is a summary rather than the material.** Every file that arrived should be here verbatim; an `artifact-index` covering something that could have been carried as text is the artefact having been lost. Undetectable in general, so check the cheap version: a source note with no `---` rule and no material below it, where nothing beside it explains why.
- **Headings over nothing** — a section containing "(none yet)", a placeholder, an ellipsis standing in for content, or nothing at all.
- **`## See also` anywhere but a MoC**, where the backlinks pane already answers what points here.
- **Em dashes in filenames or H1s**, which render inconsistently outside Obsidian.
- **An H1 that does not mirror its filename**, minus a date the filename already carries. Question notes keep their number — that is the exception, not a violation.
- **Hard-wrapped prose** in anything authored here. Received material in `03 - Sources/` is exempt from this and from every other tidiness check.
- **A stale `Home` status callout.** It is the most-read sentence in the vault and the first thing to go quietly wrong: it claims the inbox is empty when it is not, counts gaps that have since been filled, or names a note that no longer exists.
- **Stale MoC annotations** — a one-line annotation describing a note that has since moved on. These are hand-curated on purpose, which means nothing but this check will ever notice.

### Drifting — the judgment half

No validator will do these, and they are why the skill exists at all.

- **Contradictions between notes.** Two notes asserting incompatible things, or a note contradicting a shipped decision. Surface both with attribution; **never pick a winner**, and never auto-supersede a decision. A confirmed contradiction becomes a question note with a one-line mention in each note it affects — that is where a conflict lives, so it can eventually be closed.
- **Open questions nobody has touched.** A contradiction recorded months ago and never settled is drift, not diligence. Report the age, not a nudge.
- **Duplicates and near-duplicates.** Two notes claiming one idea — including a **translated twin** in a vault holding more than one language, which is the specific failure the language rule forbids. Also two titles for the same entity, and a note that has quietly become a second copy of a section in another.
- **Notes holding two ideas.** Length is the tell, not the rule: a long note is usually two.
- **`unverified` notes that nobody has revisited.** Belief that has outlived its check without ever being confirmed or dropped. This is the most consequential kind of drift a vault of this shape has, because an unverified claim reads as fact within a week of being written.
- **A cluster with no MoC.** Roughly five or more related notes a reader would want one door into. Adding a MoC is the only structural move available, and this is how the work signals it has earned one.
- **`01 - Inbox/` not empty.** Transient by design; a file sitting there for a long time is either forgotten or blocked.

**One thing this cannot check.** Whether a shipped decision was rewritten or a source under `03 - Sources/` was edited after landing is undetectable without version history — the file is only ever available as it is now, never as it was. Where there is no history behind the vault, do not check it, do not infer it, and do not report the vault clean on it. `review` asks the person outright; that remains the only mechanism, and this skill says so rather than implying coverage it does not have.

## 3. Report in this shape

**Severity order, counts first, and the whole report fits on a screen.** A healthcheck that returns eighty findings gets skimmed and then ignored, which is worse than not running it.

```
**<N> notes checked** — <count> broken, <count> wrong, <count> untidy, <count> drifting

Broken
- `<Note>` — <what, in one line>

Wrong
- `<Note>` — <what>

Untidy — <count> items
- <grouped by kind, one line per kind, naming at most three notes each>

Drifting
- <one line, ending in what you would do about it>

Clean: <the check groups that found nothing>
```

- **Omit empty sections**, but list the clean groups in one line so a reader knows what was actually checked.
- **`Untidy` groups by kind, not by note.** *"Hard-wrapped prose — 7 notes"* beats seven bullets.
- **Cap each section at ten lines**; past that, give the count and the worst three. Say plainly that you capped it — a silent truncation reads as "that was everything".
- **Nothing outside the template.** No rationale, no narration of how you checked. If asked, explain then.
- **A clean vault is a two-line report.** Say so and stop; do not manufacture findings to justify the run.

## 4. Fix what is confirmed

Ask before writing, and make the batch answerable in one word. Offer the split that actually matters:

- **Mechanical fixes** — repairing a rename-broken link, registering an orphan in the MoC that obviously owns it, correcting a `status:` to the permitted value, deleting an empty section, unwrapping prose. Safe to apply as a batch on one confirmation.
- **Judgment fixes** — merging duplicates, splitting a note, resolving a contradiction, dropping or confirming an `unverified` status, adding a MoC. Each needs its own answer, because each is a decision about knowledge rather than about formatting.

Never fix by yourself: a contradiction, a decision that looks rewritten, anything under `03 - Sources/`, or a question number. And never silently repair something on the way past while reporting — detection and repair stay separate so the report stays trustworthy.

**Land it in the changelog only if something was actually changed.** One dated entry saying what was fixed and what was left, grouped as knowledge rather than as a file list. A run that found nothing, or that only reported, writes nothing — a changelog full of "checked, all fine" is noise in the one file that is supposed to be signal.

## 5. Never

- **Never fix without confirming**, and never repair silently while reporting.
- **Never pick a winner in a contradiction**, and never supersede a decision.
- **Never edit anything under `03 - Sources/`**, except repairing a wikilink whose target got renamed.
- **Never renumber or reuse a question number.**
- **Never report clean on what cannot be detected.** Say which checks are impossible without version history.
- **Never return a report that has to be scrolled.** Counts, severity, caps, and an honest word about what you truncated.
- **Never run as an epilogue to `ingest` or `review`.** They are bounded so they stay fast; this is the periodic pass that lets them stay that way.
