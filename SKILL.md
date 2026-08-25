---
name: new-brain-vault
description: Creates a new atomic-note knowledge-base vault — the six-folder layout, the conventions, the three working skills and the note templates — for a project, a small department, a few-person team or one person working alone. TRIGGER when someone asks for a new knowledge base, a new vault, a knowledge vault for a project or team, wants to set conventions up for a folder of notes that has none, wants an existing pile of notes turned into a proper vault, or names this skill. Also trigger when someone has just copied or split a folder of notes out of somewhere else and wants it made into a real vault. SKIP when the vault already exists and the request is to add knowledge to it (that belongs to ingest), to answer a question from it (ask), or to check hand edits (review); and skip for a personal Obsidian vault built around daily notes, journals and tasks — that is a different template with a different spine.
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# /new-brain-vault — scaffold an atomic knowledge-base vault

Builds a vault of the shape described in `reference/universal-truths.md`: six fixed folders, atomic notes flat with type carried by tag, structure that grows only by adding an index, and four skills that read from it, write to it, check what was edited by hand, and sweep it periodically for drift. The first three are deliberately bounded — they read only what they are working on — which is what keeps them usable at scale and what the fourth exists to compensate for.

**One template, four scope shapes.** A client project, a small department, a goal-oriented team of three, one person working alone — all get the *same* structure. Those are scope shapes, not structure shapes. Only three things differ: whether there is an anchor note, the working language, and how many people write.

**This is not the personal-vault template.** There is no timeline layer here — no daily notes, no journal — and tasks are explicitly out of scope. Dated notes are raw input, not a diary. If the request is for a personal vault built around dailies and task lists, say so and use `CLAUDE_VAULT_TEMPLATE.md` instead.

## 1. Decide which mode this is

**Fresh** — a new empty vault. Go to §2.

**Adopt** — a folder of loose notes already exists (someone split a project out of a bigger vault, or has been keeping notes with no conventions). Same interview, then §5 instead of §4. Check first: if the folder already has a `CLAUDE.md` and a subfolder containing `00 - MoC/` and `02 - Notes/`, it has been scaffolded — stop and ask what is actually wanted. Key on those two inner folders, never on the notes folder's name, which is the vault's name rather than `vault`.

## 2. Interview — five questions, and no more

Ask them together, in one pass, and offer a recommendation on each so the answer can be a nod. Do not ask anything not on this list; everything else is derived.

1. **Name.** Title Case with literal spaces; ASCII hyphen for compounds — `Flobo Brain - Recruitment`. **Never `%20` in a directory name.** That string appears in some existing vaults only as a `git clone` artifact of a URL-encoded remote path; it is not a naming style and must not be imitated. Confirm the parent directory too.

   This name is used **twice** — for the root folder and again for the notes folder nested inside it, which is what Obsidian opens. That is deliberate, not a bug to tidy: Obsidian labels a vault by the folder you opened, so naming the inner folder `vault` gives every knowledge base on the machine an identical switcher entry, and the root folder gets opened by mistake — which drags `CLAUDE.md`, `docs/` and `.claude/` into Obsidian's search and graph, and leaves a stray second `.obsidian/` there.

2. **Scope — positively and negatively.** One sentence for what this vault covers, and an explicit list of what does not belong. Push for the negative half; *"anything not about X"* is not usable. `/ingest` refuses material on that list, and a vault with no stated boundary slowly becomes about everything.

3. **Storage mode** — A (git + remote), B (git, no remote), or C (no git; synced folder or one machine). Read `reference/storage-modes.md` before asking. **Recommend C** unless the vault is genuinely shared through a git remote; the root layout is identical in every mode, so git can be added later without restructuring anything.

4. **Working language.** One language for authored notes, or more than one — ask which, and do not assume one. A vault whose material is genuinely produced in two languages is better off saying so than forcing a translation pass on every document it records. If more than one, the rule that makes it safe is **one idea, one note, one filename** — never a translated twin — and the accepted cost is that a full-text search in one language will not surface notes titled in the other. Sources keep whatever they arrived in either way.

5. **Anchor note** — is there a standing subject the work orbits: a client, a product, a system, a team? If yes, its note name (`Elysium PC`), its tag (`account`), and the title-case type label for tables (`Account`). If no, say **none** explicitly — a solo or internal vault often has none, and shipping an unused `account` type is exactly the "structure ahead of the work" this layout exists to avoid.

Deliberately **not** asked, and worth saying if someone expects them: sensitivity class (the floor is identical in every vault), timeline types (there is no timeline layer), task tooling (tasks are out of scope), folder-vs-backlink balance (settled: backlinks), daily-note structure (there are none), plugins (none assumed).

## 3. Resolve the substitutions

From the answers, fix every value in the placeholder table in `reference/storage-modes.md`, and the conditional tokens:

| Mode | True tokens |
|---|---|
| A | `GIT`, `REMOTE` |
| B | `GIT`, `NOREMOTE`, `LOCALGIT` |
| C | `NOGIT`, `NOREMOTE` |

Plus `ANCHOR` if an anchor was declared. Everything else is false.

Restate the resolved set back to the user in four or five lines before writing anything. A wrong scope sentence is cheap to fix now and rewritten into eleven files later.

## 4. Build — fresh

**Run `scripts/scaffold.py`.** Write the resolved answers to a JSON config (its docstring gives the shape), then:

```bash
python3 scripts/scaffold.py config.json
```

It creates the tree, substitutes every placeholder, strips the conditionals, picks the right `How This Works` variant, copies the anchor template under its declared name or not at all, writes `.gitignore` and `.gitkeep` in git modes, and runs the mechanical half of §6. It refuses to overwrite an existing directory.

**Do this rather than copying and editing twenty files by hand.** Substitution across twenty files with six conditional tokens is exactly the work that gets 95% right and ships a vault with a stranded `account:` key in one template. The script either reports clean or names the file.

Two ordering facts it encodes, worth knowing if you ever bypass it: conditionals are stripped **before** substitution (a placeholder inside a dropped block is irrelevant, not unresolved), and only `{{UPPERCASE}}` placeholders are ours — Obsidian's lowercase `{{date:YYYY-MM-DD}}` and `{{title}}` must survive into the templates.

Then finish by hand, because these need judgement or credentials the script must not hold:

1. **Modes A and B:** `git init`, `git add -A`, one commit — `scaffold: <vault name> knowledge base`.
2. **Mode A only:** add the remote **the user named** and push `main`. Never invent a remote URL, and never create a remote repository.
3. **Mode C only:** if the folder is under a sync service, tell the user to exclude `.obsidian/workspace.json` and `.obsidian/cache` from sync. Do not edit the service's config yourself.
4. **Read `CLAUDE.md` and `How This Works.md` through once**, then the rest of §6.

If the script cannot run, the manual equivalent is: create the notes folder named after the vault with all six subfolders inside it, copy every asset, substitute (`{{NOTES_DIR}}` is the notes folder's name), strip fences, choose one `How This Works` variant and drop its `.git`/`.sync` suffix, and copy `Anchor.md` to `<Anchor Type>.md` only if an anchor was declared. Note that under `assets/` the template tree is still called `vault/` — that is source, not output, and it does not get renamed.

## 5. Build — adopt

Same as §4, with one addition and one prohibition.

**Move every existing note into `01 - Inbox/`.** Not `02 - Notes/`.

That is the whole point of this mode. Those notes have no frontmatter, no type tag, no index entry and no confirmed content, and promoting them is `/ingest`'s job — which requires reading each one and proposing before writing. A scaffolder that drops five untagged files into `02 - Notes/` has silently landed knowledge, which is the one thing this vault forbids. Being in the inbox is the honest description of their state.

Do not rewrite, retag, reformat or rename them on the way in. Then report: how many notes are waiting, and that `/ingest` is the next step.

## 6. Check before reporting done

`scripts/scaffold.py` already ran the mechanical half and either printed `checks passed` or named the file. Re-run these only if you built by hand — a stranded placeholder in a shipped vault is the failure mode this whole step exists for.

```bash
NOTES="<vault>/<vault name>"      # the notes folder, named after the vault

grep -rn '{{[A-Z_]\+}}'        <vault>/   # stranded placeholders
grep -rn 'IF:'                 <vault>/   # unresolved fences
grep -rn '^[a-z_]\+:[[:space:]]*$' "$NOTES/"   # empty frontmatter key
grep -rn ': \[\]'              "$NOTES/"  # empty list value
grep -rn '\[\[[0-9][0-9] - '   "$NOTES/"  # path-qualified wikilink
grep -rn '^## See also'        "$NOTES/"  # only 00 - MoC/ may match
```

All six must come back empty (bar `00 - MoC/` on the last). Two of them are deliberately narrow, and loosening them re-introduces false positives that train people to ignore the whole check:

- **`grep '{{'` on its own is wrong.** The templates legitimately contain Obsidian's lowercase `{{date:YYYY-MM-DD}}` and `{{title}}`, which must survive. Only uppercase placeholders are ours.
- **Anchor the frontmatter-key, `See also` and wikilink patterns to line start and to the notes folder.** Unanchored, they match the prose in `CLAUDE.md` that *documents* those very rules — a sentence ending in a colon, the words "See also" inside an explanation, the counter-example `[[02 - Notes/…]]`. Those are correct content, not defects.

Then, by reading:

- **No anchor declared?** Grep for the word `account` and for any anchor tag — a resolved-to-nothing conditional leaves no `{{` behind, so this is the one failure the placeholder grep cannot catch. Check `99 - Templates/Session.md` frontmatter in particular.
- **Mode C?** `CLAUDE.md`, all four skills, `README.md` and `How This Works.md` must contain no commit, branch, push, pull or PR language. And `Changelog.md` and the `review` skill must both say the changelog is the only audit trail. `vault-healthcheck` is written mode-agnostic on purpose: the checks needing history — was a shipped decision rewritten, was a source edited after landing — are ones it declines to make rather than fake, in every mode. Do not add a mode conditional to it.
- **Modes A/B?** The sync-and-land steps must be present, not stripped.
- Every seeded note carries exactly one type tag, `98 - User Guide/` notes all carry `meta`, and every `status:` value appears in `CLAUDE.md`'s table.
- **The status table in `98 - User Guide/Vault Structure.md` matches `CLAUDE.md`'s row for row.** It is a deliberate second copy, for people rather than for Claude, and a copy that has drifted is worse than no copy — someone reads the guide, writes a value the schema does not permit, and retrieval mis-ranks the note without complaining.
- `Home` reaches every seeded note in a hop or two, and `Decisions.md` / `Open Questions.md` do **not** exist yet.
- No heading anywhere with nothing under it, and no `## See also` outside `00 - MoC/`.

Then tell the user: where the vault is, that Obsidian opens the **inner** folder — the one named after the vault, not the root that holds `CLAUDE.md` — to set the attachment location to `03 - Sources/`, and that `README.md` and `User Guide` are the two places to start. Say why the two folders share a name, or it reads like a mistake and someone renames the inner one back to `vault`.

## 7. Never

- **Never create a seventh top-level folder in the notes folder,** and never a subfolder in `02 - Notes/`. If the vault seems to want one, it wants a MoC.
- **Never pre-create an index.** `Decisions.md` and `Open Questions.md` arrive with their first member. An index announcing it is empty is a heading over nothing.
- **Never promote adopted notes.** They go to `01 - Inbox/` and stop.
- **Never name the notes folder `vault`,** and never "fix" the root and notes folders sharing a name. Both are deliberate; §2 gives the reason.
- **Never ship an anchor type into a vault that declared none.**
- **Never weaken the sensitive-data rule for a vault that "has nothing sensitive."** The floor is identical everywhere, and the counterweight — aggregate and definitional material is fine — ships with it.
- **Never invent a git remote, create a remote repository, or push somewhere the user did not name.**
- **Never quietly delete the sentences justifying append-only decisions and write-once sources in mode C.** Use the mode-C wording, which says plainly that the discipline is the whole of the enforcement. An implied guarantee is worse than a stated limitation.
- **Never add Dataview, Tasks, Templater, a validator script or a task dashboard.** Each is a deliberate omission with a reason in `reference/universal-truths.md`.
- **Never write real credentials, personal data or confidential material into a vault you are scaffolding**, including as example content. Examples are fabricated.
