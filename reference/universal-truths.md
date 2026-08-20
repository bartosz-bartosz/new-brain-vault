# The universal truths — why each rule is what it is

`assets/CLAUDE.md` states the rules. This file holds the derivation behind them, for the moments when a scaffolded vault raises a case the template did not anticipate and someone has to reason rather than look up. Read it before departing from anything in the assets.

The whole thing was derived from one working vault — a client-engagement knowledge base that ran for about two weeks, created a folder, deleted it, shipped a template set, cut half of it, and wrote down why each time. Almost every rule below is a scar.

---

## 1. The layer set is fixed; subject folders never are

The instinct when starting a knowledge base is to fix the folder structure. The source vault tried that and learned the opposite lesson: it created `04 - Accounts/`, found it had exactly one member and no prospect of a second, and deleted it as *"structure standing ahead of the work."*

The resolution is the load-bearing idea of this whole template:

> **What is fixed is the layer set, and it is fixed because each layer is defined by *how its notes are read and written* — not by what they are about.** Indexes churn and hold no knowledge. The inbox is transient. Atomic notes are the knowledge. Sources are write-once and never reformatted. Meta notes are about the vault. Templates are blanks.

Those distinctions survive any change in subject matter. *"Notes about the client"* did not. So: six folders, always all six, and **never a seventh named after a topic.** Every structural question resolves to "add a MoC."

The `04`–`97` numbering gap is the escape hatch, and it has been used once already: `98 - User Guide/` was born when a note about the vault turned out to belong to neither the index layer nor the knowledge layer. A genuinely new *way of reading and writing* takes a number in the gap. A new *subject* takes a MoC.

## 2. Type by tag, never by folder

The deeper reason `04 - Accounts/` had to go was not tidiness. **A folder and a tag that both encode type will eventually disagree, and then neither can be trusted.** One encoding, one source of truth, and retrieval greps frontmatter instead of walking directories.

The corollary is that the two folders which *do* stand apart — `00 - MoC/` and `03 - Sources/` — must be justified on the read/write axis, not the subject axis. Indexes churn freely and hold no knowledge; sources are write-once and never reformatted. Those are durable properties of how the files are handled. That is the test for any future exception.

No link broke when the folder was deleted: Obsidian resolves wikilinks by filename, and six inbound links — two of them inside write-once sources — survived untouched. Which is the same property that makes flat storage safe.

## 3. Flat is the option-preserving choice, not a permanent one

`02 - Notes/` has no subfolders because no structure should be imposed before the work reveals what structure it wants. The general→specific tree lives in the MoC layer, where re-grouping is one edit and moves no files.

And it is reversible in one direction only, which is why it is the right default: subfolders can be added to `02 - Notes/` later without breaking a single link, because links key on filenames. Committing to a folder tree early cannot be undone as cheaply.

## 4. One vault, one scope

The source vault carried no project tag, for the plain reason that there was one project. The general rule is stronger and worth stating outright: **one vault, one declared scope. If you find yourself wanting a scope tag, you have two vaults.**

This is what makes a single template serve a client engagement, a small department, a three-person team and one person working alone. Those are *scope shapes*, not *structure shapes*. The layer set does not move between them. Only three things do: whether there is an anchor note, the working language, and how many people write.

Scope is declared **positively and negatively**. The negative half is not decoration — it is what lets `/ingest` refuse material, which is the only defence against a vault that slowly becomes about everything.

## 5. The anchor generalizes; `account` does not

The source vault had a note tagged `account`: the standing description of the client. The invariant underneath is *the standing description of the subject the work orbits is maintained in exactly one note, and every other note links to it rather than restating it.*

What that subject is varies — a client, a product, a system, a team — and a solo worker's vault may have none. So it is one optional declared type, named at setup. Do not ship `account` into a vault that has no client.

A vault earns an *additional* type at the same bar a MoC clears: a real query it cannot otherwise serve. The source vault has exactly one example (`dashboard`), added after the notes existed.

## 6. Structure grows only by adding a MoC

- Earned by roughly five or more related notes a reader would want to enter through one door. **Never for a category that so far has only a name.**
- Grouping inside a MoC changes freely; atomic filenames do not, because links key on them.
- Every atomic note is reachable from `Home` within a hop or two. A note no MoC links to either belongs in an existing index, or is evidence a new cluster just earned one. **That is the drift detector** — and it is free, because it falls out of navigating normally.
- A MoC holds no knowledge of its own. An explanation that finds its way into one wants to be an atomic note.

The same logic governs `Open Questions.md` and `Decisions.md`: they are created the day they have a first member. An index announcing it is empty is a heading over nothing.

## 7. Templates are a menu, not a checklist

This is the most empirically earned rule in the set, and the most tempting to abandon.

The source vault shipped a template with a fixed section list per type. Two weeks of real notes showed the cost: `## See also` appeared in **47 of ~60 files** and was almost entirely redundant with both the body prose and the backlinks pane. `## Role in <the engagement>` appeared in **10 of 11 concept notes** — a heading naming the only subject there was, under which each note restated its own callout. Every note also carried `resolved_by:`, `supersedes:`, `superseded_by:` and `resolves:` blank, held against the chance of needing them.

All of it was deleted. What replaced it: **frontmatter, an H1, and a one-line callout are required; every other heading has to earn its place by having something under it.**

> Structure that has to be argued for is structure worth having. Structure that arrives because a template had a slot for it is what makes a knowledge base tiring to read.

## 8. Less is promoted than feels natural

The failure mode of a knowledge base is not the missing note. It is **a vault of plausible notes nobody needs, where every heading is filled and nothing signals what matters.**

So: a source yielding two real ideas produces two notes. Something worth recording but not worth a note becomes a line in an existing one. Something that is only context for a decision nobody has made yet stays in the source — *and the source is the record.* That last clause is what makes under-promoting safe: a missed promotion is recoverable by re-reading the source, which is worth more than any checklist.

## 9. Knowledge never lands silently

Everything promoted out of a source is proposed and confirmed first. The reason is specific: **the person who produced the material is the only one who can catch a misreading, and only while they are still in the room.** A review comment written after they have left is a much weaker instrument — which is why an automated review, if one ever exists, is a second net rather than the primary gate.

Two consequences of that ordering, both learned the hard way:

- **Write after confirmation, not before.** Writing the source note first quietly broke write-once, because the confirmation step can change what gets extracted, and a session note's *what was promoted* section cannot be filled until the yield is known.
- **Separate extraction from judgement.** Pass one enumerates every candidate mechanically, numbered, unfiltered. Pass two assigns each a disposition, and none may be left without one. Mixing the two is how item seven on a long transcript never gets enumerated at all — the model evaluates item one, gets interested, and the coverage hole leaves no trace in the output.
- **Show the discards, grouped and brief.** A reader who sees *"discarded 6 items (scheduling, greetings)"* can catch a bad discard. A reader shown nothing cannot.

## 10. Conflicts are surfaced, never resolved

An ingest that quietly picks a winner between the vault and new material destroys the thing the vault is for. Each kind has a fixed handling:

- **Against an `unverified` note** — this is *verification*, and the good case.
- **Against a shipped decision** — **never** auto-supersede. Someone misremembering in a meeting is not a reversal.
- **Two sources disagree** — both claims with attribution, plus a question. Never an average.

Conflict-checking is bounded to the notes an item actually touches — the set already being opened to route it. A full-vault sweep is expensive and unwanted.

## 11. There is no standing synthesis

*"What is the current state of X"* is answered by reading: X's note, plus the newest decisions that mention X, synthesized in the moment. That synthesis is not written to a file unless a snapshot is explicitly wanted.

`Architecture.md` and `Current State.md` go stale within weeks and then **actively mislead** — worse than absent, because a reader cannot tell. The changelog is not a counter-example: it records the sequence of what changed and never claims to describe what is true now.

## 12. Confidence travels with the note

Much of a young vault has never been verified. Those notes say so in their own words, at the top, and carry `status: unverified`, because **written-down impressions become unquestioned facts within about a week.**

The half that is easy to miss: **that marking is part of the content, and it travels.** An unverified claim repeated without its warning has been silently promoted to fact, and nothing in the repetition shows it happened. Same at the boundary between vault knowledge and general knowledge — a reader who cannot tell them apart has lost the only safeguard the vault provides.

This is also why the retrieval side exists as a skill at all. Asked a question about a named system, a model will answer fluently from training data, in a session the user reasonably believes is grounded in their own notes. Every safeguard the vault builds is defeated at the point of use, without anything appearing to go wrong.

## 13. Retrieval is routed, not searched

Full-text search sits **fourth** in the cost order, below filenames, frontmatter and MoC annotations. This is empirical: grepping a common term returns five notes and ranks the right one third, while descending `Home` → the thematic group → the note's callout answers in two hops without opening a note body.

Filenames are meaningful in this layout, and MoC annotations exist precisely to say whether a note is worth opening. Grep discards both signals at exactly the moment someone reaches for it. This is also why an MCP server was designed and then cut: its primary affordance is search, and a tool surface leading with search would quietly undo this decision.

**Quote rather than paraphrase.** Notes are written once, carefully, by someone holding the context, and their wording already carries the hedges. Paraphrase is precisely where those disappear — *"an API exists but we have not used it and almost everything below is belief"* becomes *"the API supports X"* in one careless rewrite. Several structures exist to be quoted verbatim: glossary entries, a decision's `## Decision` section, a question's `**Question:**` line, a concept's callout.

**Status is a selection rule, not a disclaimer** — it decides which note wins when two disagree, before anything is written into an answer. And an open question note is a *negative* authority signal: where one covers the ground, the vault's own answer is "not settled," and nothing of lesser rank may be presented as settling it.

**Indexes are checked, not trusted.** Every enumeration reads the index and confirms it against a frontmatter scan; frontmatter wins and the drift gets reported. That makes each enumeration a free consistency check on the MoC layer.

## 14. `99 - Templates/` is excluded from every scan

Templates carry the same tags and the same statuses as real notes. An unfiltered frontmatter grep counts them, so an enumeration reports one note too many; a lookup can land on a skeleton and read its placeholder text as fact. This is a small rule with a nasty failure mode, and it belongs in `CLAUDE.md` rather than only in the skills.

## 15. The status vocabulary must be closed

Retrieval ranks candidate notes by authority using `status:`. The source vault's ranking table included values that appeared in no template and no schema (`undecided`, `stub`), its `Home.md` used `active` where the template said `live`, and one note invented two keys nobody had listed. A field that retrieval ranks on and nobody enumerated will silently mis-rank the note that carries it.

So the permitted values are listed per type in `CLAUDE.md`, and a value outside the list is a defect rather than a nuance. `unverified` is the one orthogonal value: it applies at any maturity and outranks the ladder.

## 16. Instructions layer by durability, not by audience

The source vault's `CLAUDE.md` at one point carried four jobs — schema, procedure, human setup, and build status — and it opened by naming four audiences, which was the tell.

Splitting by audience fails because audiences multiply, and **how someone uses the vault says nothing about what is true of it.** Split by durability instead:

| File | Test |
|---|---|
| `CLAUDE.md` | Would this hold if the vault were used a completely different way? |
| `.claude/skills/*/SKILL.md` | Is this a sequence someone performs? |
| `docs/design.md` | Is this rationale, history, or roadmap? |
| `98 - User Guide/` | Would someone read this to learn how to work here? |

`CLAUDE.md` is normative wherever they overlap. Two deliberate exceptions: the in-vault guide duplicates the rules in plain language, because Obsidian is rooted at the notes folder and a root README is invisible to the person who most needs it; and the sensitive-data rule is stated in full in both, because it is the one rule where a pointer is more dangerous than a repetition.

A corollary worth enforcing: **standing status belongs in `docs/`, where staleness is expected and dated.** `CLAUDE.md` forbidding the vault to keep standing synthesis while itself carrying build status is the contradiction to avoid.

## 17. Never write sensitive data — and get the justification right

The rule ships verbatim in every vault, with a stated floor and a stated counterweight. The counterweight matters as much as the prohibition: **aggregate and definitional material is fine.** A screen that over-fires is a screen that gets switched off.

The justification is the part that has to be reframed rather than inherited. The source vault grounded it in git history being permanent. That is true and insufficient:

> **The screen protects permanence, not disclosure.** By the time anything can be screened it has been read, and reading is transmission.

Transmission-to-an-API is not a git property. Neither is permanence: a synced file already exists in the provider's version history, in its trash, and on every other device the folder reaches. So the rule holds identically in every storage mode, and the wording says which mechanism applies rather than implying a firewall that does not exist.

## 18. No plugins, and hand-maintained indexes are the point

No Dataview, no Tasks, no Templater. Templates use Obsidian's core `{{date:YYYY-MM-DD}}` and `{{title}}`, which are not substituted when a file is written directly — they get filled in by hand.

This is a trade, not an omission. A hand-written MoC annotation — *"one line on why a reader would open it"* — is a **precomputed relevance judgement**. A generated list carries none, which is exactly the signal that lets both a person and a retrieval pass skip most notes instead of opening all of them. A vault that wants Dataview has to argue for it.

## 19. Tasks are not tracked here

A dedicated tracker handles that. A `## Tasks` list inside a note is fine as a side note; no infrastructure, no queries, no dashboards. This is the single clearest divergence from a personal Obsidian vault, and it is what makes the layer set as small as it is — there is no timeline layer here at all, and dated notes are raw input rather than a journal.

---

## Inherited but unproven

Two things to disclose in every vault this template creates, because a rule presented as battle-tested when it is not is its own kind of error.

**The append-only decision machinery has never been exercised.** The source vault recorded **zero** decision notes; its `Decisions.md` said *"None yet — deliberately."* So `supersedes:`, `superseded_by:`, `resolves:`, `resolved_by:`, `status: superseded` and the supersession flow across all three skills are reasoned, not proven. Expect rough edges the first time a decision is genuinely reversed, and fix them in `CLAUDE.md` rather than working around them.

**The conventions had two weeks of use, not two years.** They were revised six times in that fortnight, which is evidence of care and also of youth. Where a scaffolded vault finds a rule wrong, the right move is to change it in that vault's `CLAUDE.md`, note it in that vault's `docs/design.md`, and — if it generalizes — bring it back here.
