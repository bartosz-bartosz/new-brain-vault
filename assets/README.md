# {{VAULT_NAME}}

{{SCOPE_SENTENCE}} Internal use only; nothing here is client-facing.

**If you are here to read or add knowledge**, don't start with this folder. Open `{{NOTES_DIR}}/` — the inner folder of that name — as a vault in Obsidian, and read **User Guide**, in its `98 - User Guide/`, then **Home**, in `00 - MoC/`.

**Never write sensitive data into this vault.** No credentials or tokens; no personal data about an identifiable individual — a full name paired with a contact detail, a date of birth, a national ID, an address, or an individual record identifier; no pricing, contract terms or anything marked confidential. Not in a note, a transcript, an inbox drop, or a screenshot. Definitions, aggregate figures, and people's names alongside their roles are fine — the line is the individual record, not the mention. In doubt, ask first.

## What is where

| | |
|---|---|
| `{{NOTES_DIR}}/` | The knowledge base itself. Open this in Obsidian, not this folder. |
| `{{NOTES_DIR}}/98 - User Guide/User Guide.md` | How to read, navigate and add. Start here. |
| `CLAUDE.md` | The rules that always hold, in strict form. What Claude works from. |
| `docs/design.md` | Why it is built this way, and what is unsettled. |

## Obsidian setup

Point Obsidian at the inner `{{NOTES_DIR}}/`, **not** at this outer folder — otherwise its search and graph fill up with documentation and configuration, and you get a second `.obsidian/` here that has no business existing. The two folders share a name because Obsidian labels a vault by the folder you opened, and a switcher full of entries called `vault` is how the wrong one gets opened in the first place.

Then set **Settings → Files and links → Default location for new attachments** to `03 - Sources/`, so pasted images and PDFs land with the rest of the raw material instead of loose in the vault root.

<!-- IF:GIT -->
`.obsidian/` is not committed, so everyone configures their own copy and this step is per-machine.
<!-- /IF:GIT -->
<!-- IF:NOGIT -->
This vault has no version control. `.obsidian/` travels with the folder, so this setting is shared rather than per-machine — set it once. If the folder is synced, exclude `.obsidian/workspace.json` and `.obsidian/cache` from sync if your provider allows it; they churn on every session and are the usual source of `(conflicted copy)` files.
<!-- /IF:NOGIT -->

## Working with it

Four skills, in `.claude/skills/`. You never need to name one — Claude works out which you mean from how you ask.

| | |
|---|---|
| `ask` | Answer a question from the vault. Read-only. |
| `ingest` | Add new knowledge from material. Proposes before writing. |
| `review` | Check and land changes you made by hand in Obsidian. |
| `vault-healthcheck` | Periodic whole-vault pass: what's broken, stale or drifting. |

The first three are deliberately narrow — `ingest` reads only what it is routing into, `review` only what you changed. That is what keeps them quick once there are hundreds of notes, and `vault-healthcheck` is where everything they skip gets caught. Run it now and then, not after every ingest.
