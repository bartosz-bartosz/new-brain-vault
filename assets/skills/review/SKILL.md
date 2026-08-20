---
name: review
description: Reviews and lands changes made by hand to a structured Obsidian knowledge vault (a folder whose notes subfolder is laid out as 00 - MoC, 01 - Inbox, 02 - Notes, 03 - Sources) — screening them for sensitive data, checking them against the rules a text editor cannot enforce, looking for notes that should change as a consequence, and recording what knowledge changed. TRIGGER when someone says they edited notes directly, edited something in Obsidian, fixed or corrected a note, wants their changes checked or landed, or asks what is unrecorded. SKIP when new raw material is being added rather than existing notes edited (that belongs to ingest), when nothing specific was edited and the request is a periodic whole-vault consistency, tidiness or audit pass (that belongs to vault-healthcheck), and when the user is asking a question about vault content (that belongs to ask).
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# /review — check and land hand-made changes

For knowledge that arrived through a text editor rather than through `ingest`. Obsidian enforces none of this vault's rules, so the door a person edits through has no gate on it. This is the gate.

**This is not an ingest.** The writing already happened, so there is nothing to propose before writing. The job is to check what was written, find what should follow from it, and land it properly.

**Vault-agnostic.** Keys on structure and tags, never on a particular subject or note title. `CLAUDE.md`, at the folder containing the notes folder, is normative wherever it differs from this file.

**Deliberately narrow.** It checks for damage, not for style. Wrapping, `## See also`, em dashes in filenames and full schema validation belong to `vault-healthcheck`, which sweeps the whole vault periodically. Do not add them here — this skill stays small enough to run on every batch of hand edits, and that only works while its scope is damage.

<!-- IF:REMOTE -->
## 1. Sync with the shared copy first

Fetch and fast-forward `main` before screening the diff — the hand edits under review might touch, or answer, a note that changed upstream since this copy was last updated. If `main` fast-forwards cleanly, the hand edits sit on top of it exactly as before, and everything below proceeds normally.

If it doesn't fast-forward cleanly, the incoming change and the hand edit touch the same note. **That is a conflict, not something to resolve here.** Say so plainly and stop — which version wins is not this skill's call, any more than a contradiction between two sources is `ingest`'s.
<!-- /IF:REMOTE -->
<!-- IF:NOREMOTE -->
## 1. Check the copy is settled

There is no shared copy to sync with. If the folder is synced by a file-sync service, check that sync has settled and that no conflicted duplicates have appeared — one sitting next to a note under review means two people edited it and the service gave up. Naming differs by service, so look for near-duplicate basenames rather than one fixed string. That is a conflict, not something to resolve here: say which files, and stop.

While you are looking at the tree, note a stray `.obsidian/` in the **root** folder, beside `CLAUDE.md`. It means Obsidian was opened one level too high, which puts the docs and the skills into its search and graph. Mention it once and move on — it is a tooling slip, not a knowledge change, and it is the user's to delete.
<!-- /IF:NOREMOTE -->

## 2. Establish what changed

Everything below operates on a change set. Get one, and be explicit about how complete it is — a review with an unacknowledged hole in it is worse than no review, because it reports clean.

<!-- IF:GIT -->
Read it from git. Cover all three, or the review has a hole in it:

- modified tracked files
- **untracked new files** — a note created in Obsidian is invisible to a plain diff and is exactly the case most likely to be unregistered
- already-staged changes

The diff gives you the *before* as well as the *after*, which is what makes §4's first two checks possible at all.
<!-- /IF:GIT -->
<!-- IF:NOGIT -->
**Ask.** There is no version history under this vault, so there is no diff to read and no way to work out what changed. "What did you edit?" is the whole of the mechanism, and it is not a weakness to apologise around — it is the honest interface.

Ask for it roughly; a list of note names is enough, and "I rewrote the note on X and added one about Y" is a complete answer. Two things help:

- **Offer an mtime listing as a memory aid**, not as an answer: the most recently modified files under the notes folder, newest first. It jogs memory and catches a file someone forgot. It is not a change set — a sync pull touches mtimes too, and an edit made last week won't be near the top.
- **Say what this cannot see.** You have the file as it is now, never as it was. So §4's first two checks — was a shipped decision rewritten, was a source edited — cannot be *detected*; they can only be *asked about*. Ask about them directly rather than reporting the vault clean on them.

If the answer is "I don't remember," say that the review will be partial and check what the mtime listing suggests. Do not silently upgrade a partial review into a clean bill.
<!-- /IF:NOGIT -->

Separate notes-folder changes from everything else. Edits to `CLAUDE.md`, `docs/` or the skills are not knowledge and skip every check below except the first — note them, and land them apart from knowledge changes.

## 3. Screen for sensitive data

**The reason this skill exists.** Credentials of any kind — keys, tokens, passwords, private keys, connection strings, `.env` contents. Personal data about an identifiable individual — a full name paired with a contact detail, a date of birth, a national ID, a home address, or an individual record identifier. Confidential material — anything marked confidential, plus pricing, contract terms and commercial figures.

Aggregate and definitional material is fine — metric definitions, vendor and system names, staff names alongside their roles, organisation-level figures. The line is the individual record, not the mention, and a screen that halts on the safe half stops being run.

If anything is found, **stop and land nothing.** Say exactly where it is.

The difference from `ingest` matters here and must be said plainly: **the material is already written to disk.** It has to be removed from the file itself before anything in that change set is recorded.

<!-- IF:GIT -->
If it turns out to be in an **earlier commit** rather than the pending diff, say so immediately and without softening. It needs a history rewrite<!-- IF:REMOTE --> and a force-push that breaks every clone<!-- /IF:REMOTE -->, and the only thing worse than saying so is not saying so.
<!-- /IF:GIT -->
<!-- IF:NOGIT -->
And be honest about the ceiling: deleting it from the file does not undo a sync. If the folder has synced since it was written, the content already exists in the provider's version history, in its trash, and on every other device the folder reaches. Say that rather than implying the deletion fixed it.
<!-- /IF:NOGIT -->

## 4. Check what an editor cannot

Four checks, each catching something a person can do by accident and nothing else will catch:

- **Was the body of a shipped decision rewritten?** Decisions are append-only. Reversing one means a new dated note with `supersedes:` set, not an edit. Correcting a detail means a new note that amends it.
- **Was anything under `03 - Sources/` edited?** Sources are write-once, including formatting, including to match a convention adopted later. The only legitimate change is repairing a wikilink whose target got renamed.
- **Is a new note registered?** Every new note belongs in a MoC and must be reachable from `Home`. A note nothing links to is invisible to everyone, including the retrieval side.
- **Does a new note carry a type tag, and a permitted status?** Type is carried by the tag, never by the folder. A note without one has no type at all, and every routing decision downstream keys on it. `status:` must be a value `CLAUDE.md` actually lists — retrieval ranks on that field, so an invented value silently mis-ranks the note.

Two more worth watching for, cheap to check while you are here — a question note whose `id` no longer matches its filename, and a question number that now duplicates another. Both break the one identifier the vault treats as stable.

Report these; do not fix them silently. A rewritten decision in particular may be exactly what the person meant, and the fix is a conversation rather than an edit.

## 5. Look for what should follow

The judgment half, and the part no validator will ever do. Bounded to the notes the change actually touches — read the changed note's outbound links and its backlinks, not the whole vault.

- **Does this contradict something?** A note now disagreeing with another is the finding, not a thing to reconcile quietly. A confirmed contradiction earns a question note plus a one-line mention in each note it affects — never a section inside one of them arguing both sides, which can never be closed from where it sits.
- **Does it answer an open question?** Check the question notes whose subject matches. A genuine answer wants the question closed properly; a partial one wants its Status line updated and the question left open.
- **Does it change a note's confidence?** An `unverified` note that has now been verified should say so and lose the status. This is the most commonly missed follow-up, because verifying something feels like the end of the work rather than the start of an edit.
- **Does it belong somewhere else too?** A new term wants the glossary; a new metric wants the catalog<!-- IF:ANCHOR -->; a person, system or organisational fact belongs in the anchor note tagged `{{ANCHOR_TAG}}` rather than restated wherever it came up<!-- /IF:ANCHOR -->.
- **Did it strand anything?** A renamed note leaves dangling links. An unresolved `[[link]]` is legitimate — it marks a note worth writing — but one created by a rename is just breakage.

Propose these and stop. Applying a follow-up is a separate confirmation, and declining one is a normal answer.

## 6. Land it

<!-- IF:GIT -->
Group into coherent units of knowledge, exactly as `ingest` does — one commit per unit, never one per file, never one for an unrelated batch. Hand edits accumulate across sittings and frequently contain two unrelated things.

The message says what **knowledge** changed, not which paths moved: `<affected note names>: <what changed>`, then a body explaining why. Somebody reading it in six months needs that.
<!-- /IF:GIT -->
<!-- IF:REMOTE -->
Branch off the `main` synced in §1 before committing: `git checkout -b review/<who>/<date>-<slug>`, the same naming and `<who>` derivation as `ingest`. A plain `checkout -b` carries the uncommitted hand edits onto the new branch — nothing needs to be stashed first. Push it, open a pull request, and return the checkout to `main` once it's open.
<!-- /IF:REMOTE -->
<!-- IF:LOCALGIT -->
No remote is configured, so commit on the current branch and stop. Do not create branches that have nowhere to merge.
<!-- /IF:LOCALGIT -->
<!-- IF:NOGIT -->
There is nothing to commit, so landing means one thing: **append an entry to `00 - MoC/Changelog.md`.** In this vault that file is the only history there is, and a hand edit nobody recorded is a change nobody can ever trace. One dated entry, grouped into coherent units of knowledge the way `ingest` groups them — never one entry per file, never one for an unrelated batch. Say what *knowledge* changed and name the notes; that line is doing the job a commit message would.

Hand edits accumulate across sittings and frequently contain two unrelated things, so two entries is often the right answer.
<!-- /IF:NOGIT -->

## 7. Never

- **Never let sensitive data land**, and never treat removing it from the working file as having dealt with what<!-- IF:GIT --> is already in history<!-- /IF:GIT --><!-- IF:NOGIT --> has already synced<!-- /IF:NOGIT -->.
<!-- IF:REMOTE -->
- **Never force a sync through a conflict.** If `main` won't fast-forward cleanly against a pending hand edit, stop and say so — do not merge, rebase, or pick a side to make it go away.
<!-- /IF:REMOTE -->
- **Never rewrite a shipped decision** or edit a source, and never quietly repair one someone else broke — report it.
- **Never apply a follow-up without asking.** Detection and action are separate steps.
<!-- IF:NOGIT -->
- **Never report a clean review when the change set came from memory.** Say what was checked and what could not be.
<!-- /IF:NOGIT -->
- **Never widen into a style linter.** Wrapping, section conventions and filename rules belong to a validator, and freezing them here while they are still moving is how tooling ends up contradicting the schema.
- **Never review the whole vault.** The changed notes and what they touch, nothing further — `vault-healthcheck` is the periodic pass that covers the rest, which is what lets this one stay cheap enough to actually run.
