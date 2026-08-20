# Storage modes — the one axis that varies

Everything else in this template is fixed. Storage is the single place where the environment reaches into the rules, so it is isolated into one declared mode rather than smeared through the skills as a dozen "if you have git" asides.

## The three modes

| | **A. git + remote** | **B. git, no remote** | **C. no git** |
|---|---|---|---|
| Typical case | team vault on Azure DevOps / GitHub | one machine, wants history | synced folder (MEGA, Dropbox, iCloud) or purely local |
| Sync before writing | pull `main` | — | check sync has settled |
| Landing a change | branch → commit → push → PR | commit on current branch | write the files |
| `/review` change detection | the diff | the diff | **ask what was edited** |
| Write-once sources | git can check it | git can check it | convention + `/review` asking |
| Rewritten-decision detection | from history | from history | **not detectable** |
| Audit trail | commit log + `Changelog` | commit log + `Changelog` | **`Changelog` only** |
| `/review` appends to `Changelog` | no | no | **yes** |
| Question-number permanence | once merged to `main` | immediate | immediate |
| `.gitignore` | yes | yes | no |
| `01 - Inbox/.gitkeep` | yes | yes | no |
| `.obsidian/` | gitignored, per-machine | gitignored | **syncs** — shared, and a conflict source |

**Default to C.** Most vaults are a synced folder, and the two-level root layout is identical in every mode, so nothing is lost by starting there and adding git later.

## Conditional tokens

Assets carry fenced conditionals. In markdown bodies:

```markdown
<!-- IF:GIT -->
… included only in modes A and B …
<!-- /IF:GIT -->
```

Inside YAML frontmatter an HTML comment is invalid, so the fence is a YAML comment instead:

```yaml
# IF:ANCHOR
account: "[[Some Client]]"
# /IF:ANCHOR
```

Fences also appear **inline**, mid-sentence, where only a clause differs:

```markdown
Permanence is the irreversible half<!-- IF:GIT --> — a commit cannot be quietly withdrawn<!-- /IF:GIT -->.
```

| Token | True in | Means |
|---|---|---|
| `IF:GIT` | A, B | there is version history to read |
| `IF:NOGIT` | C | there is not, and the rules must say so |
| `IF:REMOTE` | A | there is a shared copy — branches, PRs, pulls, merge collisions |
| `IF:NOREMOTE` | B, C | nothing to pull; nobody else's copy to collide with |
| `IF:LOCALGIT` | B | git but no remote — commit and stop, do not create branches |
| `IF:ANCHOR` | any, if an anchor was declared | the vault has a standing subject note |

`IF:NOGIT` implies `IF:NOREMOTE`. `IF:LOCALGIT` is exactly `GIT && NOREMOTE`.

**Stripping rule:** when a token is true, delete only its fence lines and keep the content. When false, delete the fences *and* everything between them. A block-level fence occupies its own line and the whole line goes; an inline fence is deleted in place, leaving the surrounding sentence intact — watch the punctuation on both sides when the block is dropped.

## Placeholders

All placeholders are `{{UPPERCASE_WITH_UNDERSCORES}}`. That is deliberate: templates and `CLAUDE.md` legitimately contain Obsidian's own **lowercase** `{{date:YYYY-MM-DD}}` and `{{title}}`, which must survive untouched. The post-build check is therefore `grep -rn '{{[A-Z_]\+}}'`, never a bare `{{`.

| Placeholder | Example |
|---|---|
| `{{VAULT_NAME}}` | `Flobo Brain - Recruitment` |
| `{{VAULT_DIR}}` | the directory name, for the tree diagram |
| `{{SCOPE_SENTENCE}}` | what this vault is, one sentence — **carries its own markdown and its own full stop**, e.g. `**Data platform engagement with [[Acme Corp]]** — the pipeline as the deliverable.` Never wrapped in `**…**` by the surrounding asset, or it double-bolds. |
| `{{SCOPE_STATEMENT}}` | the positive scope, as a sentence |
| `{{OUT_OF_SCOPE}}` | the negative list, comma-separated, no trailing period |
| `{{LANGUAGE}}` | `English` |
| `{{DATE}}` | today, `YYYY-MM-DD` |
| `{{ANCHOR_NAME}}` | `Elysium PC` — the note's filename, no extension |
| `{{ANCHOR_TAG}}` | `account` — lowercase, singular |
| `{{ANCHOR_TYPE}}` | `Account` — title case, for tables |
| `{{STORAGE_MODE_DESCRIPTION}}` | one sentence for `docs/design.md` |
| `{{ANCHOR_DECISION}}` | one sentence for `docs/design.md`, including "none, and why" |
| `{{SCOPE_SUBJECT}}` | short noun phrase used in prose: `the recruitment function` |

## What deliberately stays out

Branch policies, build validation, `azure-pipelines.yml`, an LLM PR-review agent, and a `scripts/validate.py` schema checker. All of those are mode-A infrastructure that belongs to a vault that has outgrown this template. Mode A ships the branch-and-PR *steps* in the skills and nothing pipeline-shaped.

## The one thing to get right in mode C

Do not quietly delete the sentences that justify append-only decisions and write-once sources. In a versioned vault the justification is "git would remember if you broke it." In mode C there is no such backing, and deleting the sentence leaves the rules looking enforced when they are not.

The mode-C wording says so outright: the discipline is the entire enforcement, nothing will notice if you break it, and that is exactly why the rule is written down and why `/review` asks out loud. Same rule, truthful justification. An honest limitation is a usable one; an implied guarantee is not.
