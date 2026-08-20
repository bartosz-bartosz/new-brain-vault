---
name: ask
description: Answers any question whose answer belongs in the knowledge vault (a folder whose notes subfolder is laid out as 00 - MoC, 01 - Inbox, 02 - Notes, 03 - Sources), reading the fewest notes needed, quoting them rather than paraphrasing, and carrying each note's stated confidence into the answer. TRIGGER on any question about the subject matter this vault documents, whether or not the user types the skill name — "what is X", "who is X or who does X", "what did we decide about X", "what is the status of X", "is X still open", "what does <term> mean", "where does <figure> come from", "list all <type>", "why did we…", "do we know whether…" — and on follow-up questions continuing that thread. Trigger even when the answer looks obvious or already known, because answering from memory rather than from the vault is the exact failure this prevents; much of a vault is explicitly unverified, and a fluent answer from general knowledge is indistinguishable from a sourced one at the point someone reads it. SKIP when the question is about the vault's own conventions, structure, schema or tooling (CLAUDE.md, README.md and docs/ answer those), when the request is to write, add, promote or edit anything (that belongs to ingest), when the request is a periodic whole-vault consistency, tidiness or audit pass rather than a question about content (that belongs to vault-healthcheck), or when the work is unrelated to the documented subject matter.
allowed-tools: Read, Grep, Glob
---

# /ask — answer from the vault

`/ask <question>` — resolve a question against the vault, cite what it came from, and be explicit about what the vault does not cover.

**This skill is read-only and must stay that way.** Writing is `/ingest`'s job, and it requires confirmation this skill never asks for. If answering reveals a gap worth recording, say so and offer — do not create the note.

**Vault-agnostic.** Everything below is keyed to the *structure*, never to a particular subject or note title. Discover names, don't assume them. Any vault with this layout works.

## 1. Orient — cheap, once per session

The notes folder is the directory containing `00 - MoC/` and `02 - Notes/`; it is named after the vault rather than `vault`. Find it by those two folders; don't hardcode a path or assume a name.

Then spend two cheap calls before anything else:

- **List `02 - Notes/`.** Filenames in this layout are meaningful and links resolve by filename, so one listing gives you the vault's entire vocabulary. This is the highest-value call available and it costs almost nothing.
- **List `00 - MoC/`.** Tells you which indexes exist. An open-questions index and a decisions index are conventional; anything else was earned by a cluster and is a strong routing hint.

`CLAUDE.md`, at the folder containing the notes folder, is normative where it differs from this skill — including its closed list of permitted `status:` values, which the authority ranking in §4 keys on.

**Route on tags, never on folders.** A note's type is carried by its `tags:` frontmatter; the folder it happens to sit in is not a reliable signal and gets reorganised. Only two folders mean anything to retrieval — `00 - MoC/` holds indexes and `03 - Sources/` holds raw material — and both matter for *how* they are read rather than *what* they are about. To find every note of a kind, grep frontmatter.

**Exclude `99 - Templates/` from every scan.** Templates carry the same tags and statuses as real notes, so an unfiltered frontmatter grep silently counts them — an enumeration reports one note too many, and a lookup can land on a skeleton and read its placeholder text as fact. Nothing in that folder is knowledge.

## 2. Route by what the question asks for

Pick the entry point before searching. Most questions resolve in **one to three note bodies**; grepping the whole vault is a routing failure, not a strategy.

| The question asks for | Entry point | Bodies |
|---|---|---|
| What's open / unknown / blocking | the open-questions index; fall back to a frontmatter scan for `tags: question` | 1 |
| What was decided, and when | the decisions index, then the dated notes it names | 1–3 |
<!-- IF:ANCHOR -->
| Who someone is, org facts, what the subject runs | the anchor note, tagged `{{ANCHOR_TAG}}` — one frontmatter grep finds it | 1 |
<!-- /IF:ANCHOR -->
| What a term means | notes tagged `reference` — glossary-shaped first | 1 |
| What X is, where X names a note | the note whose filename matches X | 1 |
| Where a figure or metric comes from | the catalog-shaped `reference` note | 1 |
| Current state of X | the note for X, plus newer decisions naming X — see §4 | 2–4 |
| Everything of a kind ("all proposals", "every unverified note") | frontmatter scan only | 0 |
| Something thematic with no obvious note name | `Home` → the group covering it → the note | 2–3 |

Worked examples of the three commonest shapes:

- *"List all unanswered questions"* → an enumeration. The open-questions index **is** the answer: one file, already grouped and annotated. Cross-check per §3 and stop.
- *"What system does this run on?"* → the note listing it almost certainly exists under a recognisable name. Match it directly. If nothing matches, `Home` groups notes by theme — go to the group covering source systems.
<!-- IF:ANCHOR -->
- *"Who owns this on their side?"* → people live in the anchor note, never scattered through the other notes. One file.
<!-- /IF:ANCHOR -->

## 3. Spend in cost order

Always exhaust a cheaper signal before reaching for a dearer one:

1. **Filenames** (`Glob`) — the vocabulary. Highest precision per token in the whole vault.
2. **Frontmatter** (`Grep` on `^tags:`, `^status:`, `^blocking:`, `^date:`) — type, status and date without opening anything.
3. **A MoC** — small, all links, and its one-line annotations exist precisely to tell you whether opening a note is worth it. Treat them as a precomputed relevance index.
4. **An atomic note body.**
5. **Links out of notes already read** — expand only toward the unanswered part of the question.
6. **`03 - Sources/`** — last resort.

**Never open a source unless the question is about provenance**, or a note explicitly names it as the record. Sources are the largest files in the vault and the notes exist so nobody has to read them.

**For enumerations, verify the index.** Read the index, then confirm with one frontmatter grep. Where they disagree, **frontmatter is ground truth** and the index has drifted — answer from frontmatter and mention the drift, because that is a real defect someone should fix.

**Stop when the question is answered**, or when you can state precisely what is missing. Not when the vault is exhausted. Past roughly six note bodies you have mis-routed — go back to `Home` rather than grepping wider.

## 4. Three mandatory overlays

**Decisions.** A vault of this shape keeps no standing synthesis on purpose, so a note alone never answers "what is the current state of X". Decision filenames are dated, so they can be ordered without being opened: list them, open only those that postdate the note or name X. Skipping this yields an answer that was true months ago, stated in the present tense.

**Open questions.** Before answering anything factual, check whether an open question note covers the same ground. This is free — the question notes carry their subject in the filename, so the listing from §1 already tells you. If one exists, **the vault's own answer is "not settled yet"**, and no note of lesser authority may be presented as settling it. Give what is known, then name the open question.

**Confidence, as a selection rule.** Status is not just something to report at the end — it decides which note wins when two disagree, and whether a claim may be stated at all. Authority runs roughly:

| Rank | Note | Weight in an answer |
|---|---|---|
| 1 | `decision`, active | Settled. The authority on what was agreed. |
| 2 | `reference`, live<!-- IF:ANCHOR --> · the anchor note, active<!-- /IF:ANCHOR --> | Definitional and organisational fact. |
| 3 | `concept`, stable or evolving | Current best understanding. Solid, still improving. |
| 4 | `concept`, stub or exploratory | Partial by admission — say what is missing. |
| 5 | anything `unverified` | **Belief, never fact.** Always attributed: "the vault believes…", never "it is…". |
| 6 | `proposal`, draft | A shape to react to. Not adopted, not a plan. |
| 7 | `proposal`, exploratory | Explicitly not a recommendation. Never reported as an intention. |
| 8 | `decision`, superseded | Historically true, currently wrong. Only ever cited alongside what replaced it. |

Prefer the highest-ranked note that actually answers the question, and when a lower-ranked one contradicts it, say both and say which governs. A single unverified note is a thin basis for a confident answer — if that is all there is, the answer says so.

Also carry any believe-versus-verify split or per-item confidence column from inside the note. Those are content, not metadata.

## 5. Answer

**Quote; don't paraphrase.** The notes were written carefully, once, by someone who had the context. Their wording already carries the hedging, the scope limits and the admissions of ignorance — and paraphrase is exactly where those quietly disappear. "An API exists but we have not used it and almost everything below is belief" becomes "the API supports X" in one careless rewrite, and nothing in the output shows that it happened.

So when a note states the answer, **quote it**, marked as a quote and verbatim. Trim with an ellipsis if it is long; never trim away a qualifier. These are written to be quoted directly:

- a glossary or reference entry defining a term
- the `## Decision` section of a decision note
- the `**Question:**` line of a question note
- a concept note's opening callout

**Synthesize only when quoting cannot work** — the answer genuinely spans several notes, or the question asks for a list, a count or a comparison. When you do synthesize, say so, and keep every qualifier the sources carried.

Then:

- **Lead with the answer.** Then support it.
- **End with the references that carried it**, as a short line naming each note and its status: `From: [[Some Concept]] (evolving) · [[Its Interface]] (unverified) · [[Q7 - Whether it is viable]] (open)`. List what the answer actually rests on — not every file you opened getting there. The status belongs on the line because a reader scanning only that line should still see which parts are belief.
- **Mark the boundary.** Knowledge from the vault and knowledge from anywhere else are different things and must be visibly different in the answer. Answering partly from general knowledge is fine; doing it silently is not — that defeats every safeguard the vault has, and it does so invisibly.
- **Name the gaps.** If the vault does not cover something, say so plainly. If the gap looks worth recording, offer to raise a question note — `/ingest` writes it, after confirmation.
- **Match the question's scope.** An enumeration wants a list. A factual lookup wants a sentence, not an essay.

## 6. Never

- **Never write.** No notes, no edits, nothing landed — including the question note a gap suggests.
- **Never present training-data knowledge as vault knowledge**, and never restate an unverified claim as settled.
- **Never paraphrase a hedge out of existence.** If the rewrite is more confident than the note, quote the note instead.
- **Never cite a note without its status** where that status is anything other than settled.
- **Never invent content to resolve an unresolved `[[link]]`.** In this layout an unresolved link is a deliberate marker that a note is worth writing; report it as a gap.
- **Never read the whole vault.** If that feels necessary, the routing was wrong.
- **Never guess between two plausible readings of an ambiguous question** — ask which was meant.

## 7. When the structure doesn't match

If there is no `00 - MoC/Home.md`, or the folder scheme is absent, say so rather than improvising: this skill assumes the layout, and a vault without it needs a different approach. Say what you found instead.
