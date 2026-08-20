#!/usr/bin/env python3
"""Scaffold a knowledge-base vault from ../assets/.

Usage:
    python3 scaffold.py config.json

The config is the resolved interview answers. Everything mechanical happens here
— placeholder substitution, conditional stripping, choosing the right variant of
`How This Works`, the anchor template — because that is the part hand-editing
twenty files reliably gets wrong.

Judgement stays outside: the interview, the scope wording, git init and the
post-build read-through are the skill's job, not this script's.

config.json:
{
  "parent":       "/home/you/vaults",
  "mode":         "A" | "B" | "C",
  "VAULT_NAME":   "Acme Data Platform",     also names the notes subfolder
                                            (NOTES_DIR) unless overridden
  "SCOPE_SENTENCE":            "**...** — ...",   carries its own markdown + full stop
  "SCOPE_STATEMENT":           "...",
  "OUT_OF_SCOPE":              "no x, no y",       no trailing period
  "SCOPE_SUBJECT":             "the engagement",
  "LANGUAGE":                  "English",
  "STORAGE_MODE_DESCRIPTION":  "...",
  "ANCHOR_DECISION":           "...",
  "anchor": {"ANCHOR_NAME": "Acme Corp",
             "ANCHOR_TAG":  "account",
             "ANCHOR_TYPE": "Account"}      omit the key entirely for no anchor
}
"""
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

MODE_TOKENS = {
    "A": {"GIT", "REMOTE"},
    "B": {"GIT", "NOREMOTE", "LOCALGIT"},
    "C": {"NOGIT", "NOREMOTE"},
}
ALL_TOKENS = {"GIT", "NOGIT", "REMOTE", "NOREMOTE", "LOCALGIT", "ANCHOR"}

TEMPLATES = ["Concept", "Decision", "MoC", "Proposal", "Question",
             "Reference", "Session", "Source"]
GUIDE = ["User Guide", "Vault Structure", "Navigating Notes", "Working With Claude"]
FOLDERS = ["00 - MoC", "01 - Inbox", "02 - Notes", "03 - Sources",
           "98 - User Guide", "99 - Templates"]

INLINE = re.compile(r"<!--\s*IF:([A-Z]+)\s*-->(.*?)<!--\s*/IF:\1\s*-->")
FENCE = re.compile(r"^\s*(?:<!--\s*(/?)IF:([A-Z]+)\s*-->|#\s*(/?)IF:([A-Z]+))\s*$")

problems = []


def strip_conditionals(text, true_tokens, where):
    def repl(m):
        tok, body = m.group(1), m.group(2)
        if tok not in ALL_TOKENS:
            problems.append(f"{where}: unknown token IF:{tok}")
        return body if tok in true_tokens else ""

    prev = None
    while prev != text:                      # nested inline fences
        prev = text
        text = INLINE.sub(repl, text)

    out, skip, opened = [], [], []
    for i, line in enumerate(text.split("\n"), 1):
        m = FENCE.match(line)
        if m:
            closing = bool(m.group(1) or m.group(3))
            tok = m.group(2) or m.group(4)
            if tok not in ALL_TOKENS:
                problems.append(f"{where}:{i}: unknown token IF:{tok}")
            if closing:
                if not opened or opened[-1] != tok:
                    problems.append(f"{where}:{i}: unbalanced /IF:{tok}")
                else:
                    opened.pop()
                    skip.pop()
            else:
                opened.append(tok)
                skip.append(tok not in true_tokens)
            continue
        if not any(skip):
            out.append(line)
    if opened:
        problems.append(f"{where}: unclosed fence(s) {opened}")
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out))


def main(cfg_path):
    cfg = json.loads(Path(cfg_path).read_text())
    mode = cfg["mode"]
    if mode not in MODE_TOKENS:
        sys.exit(f"mode must be A, B or C — got {mode!r}")

    anchor = cfg.get("anchor") or None
    tokens = set(MODE_TOKENS[mode]) | ({"ANCHOR"} if anchor else set())

    subs = {k: v for k, v in cfg.items()
            if k.isupper() and isinstance(v, str)}
    subs.setdefault("DATE", date.today().isoformat())
    subs.setdefault("VAULT_DIR", cfg["VAULT_NAME"])
    # The notes subfolder is named after the vault, never "vault": Obsidian labels a
    # vault by the folder you opened, so "vault" gives every knowledge base on the
    # machine an identical switcher entry and the root folder gets opened by mistake.
    subs.setdefault("NOTES_DIR", cfg["VAULT_NAME"])
    notes = subs["NOTES_DIR"]
    if anchor:
        subs.update(anchor)

    dest = Path(cfg["parent"]) / cfg["VAULT_NAME"]
    if dest.exists():
        sys.exit(f"{dest} already exists — refusing to overwrite")

    for f in FOLDERS:
        (dest / notes / f).mkdir(parents=True)
    (dest / "docs").mkdir()
    for s in ("ask", "ingest", "review", "vault-healthcheck"):
        (dest / ".claude/skills" / s).mkdir(parents=True)

    def emit(src_rel, out_rel):
        # Strip conditionals FIRST. A placeholder inside a block that is about to
        # be dropped is not unresolved — it is irrelevant — and checking before
        # the strip reports every anchor placeholder in a no-anchor vault.
        text = strip_conditionals((ASSETS / src_rel).read_text(), tokens, out_rel)
        for k, v in subs.items():
            text = text.replace("{{%s}}" % k, v)
        left = re.findall(r"\{\{[A-Z_]+\}\}", text)
        if left:
            problems.append(f"{out_rel}: unresolved {sorted(set(left))}")
        (dest / out_rel).write_text(text)

    emit("CLAUDE.md", "CLAUDE.md")
    emit("README.md", "README.md")
    emit("docs/design.md", "docs/design.md")
    for s in ("ask", "ingest", "review", "vault-healthcheck"):
        emit(f"skills/{s}/SKILL.md", f".claude/skills/{s}/SKILL.md")
    for n in ("Home", "Changelog"):
        emit(f"vault/00 - MoC/{n}.md", f"{notes}/00 - MoC/{n}.md")
    for n in GUIDE:
        emit(f"vault/98 - User Guide/{n}.md", f"{notes}/98 - User Guide/{n}.md")
    emit(f"vault/98 - User Guide/How This Works."
         f"{'git' if 'GIT' in tokens else 'sync'}.md",
         f"{notes}/98 - User Guide/How This Works.md")
    for t in TEMPLATES:
        emit(f"vault/99 - Templates/{t}.md", f"{notes}/99 - Templates/{t}.md")
    if anchor:
        emit("vault/99 - Templates/Anchor.md",
             f"{notes}/99 - Templates/{anchor['ANCHOR_TYPE']}.md")

    if "GIT" in tokens:
        shutil.copy(ASSETS / "gitignore", dest / ".gitignore")
        (dest / notes / "01 - Inbox/.gitkeep").touch()

    # the checks that are worth failing on
    if not anchor:
        for p in dest.rglob("*.md"):
            for i, line in enumerate(p.read_text().split("\n"), 1):
                if re.search(r"\{\{ANCHOR", line):
                    problems.append(f"{p.name}:{i}: anchor placeholder survived")
    for p in dest.rglob("*.md"):
        body = p.read_text()
        if "IF:" in body:
            problems.append(f"{p.name}: unresolved IF: fence")
        if re.search(r"^[a-z_]+:[ \t]*$", body, re.M) or ": []" in body:
            problems.append(f"{p.name}: empty frontmatter key")

    print(f"wrote {dest}")
    if problems:
        print("\nPROBLEMS — fix the assets, delete the output, re-run:")
        for p in problems:
            print("  -", p)
        return 1
    print("checks passed: no stranded placeholders, fences or empty keys")
    print("\nStill to do by hand:")
    if "GIT" in tokens:
        print("  - git init, add, initial commit"
              + ("; add the remote the user named and push main" if mode == "A" else ""))
    print("  - read CLAUDE.md and How This Works.md through once")
    print(f"  - point Obsidian at {notes}/ (the INNER folder, not the root),")
    print("    set attachments to 03 - Sources/")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
