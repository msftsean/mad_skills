# Skills Runbook

A local-first runbook for Matt Pocock's 14 agent skills (`mattpocock/skills`), styled after the Claude.ai design language: ivory background, coral accent, Fraunces serif display, Geist sans body, editorial spacing.

The site is a **single static HTML file** — no build step, no dependencies beyond two Google Fonts.

## Contents

- **Overview** — what the pack is and how it composes
- **Setup & conventions** — the per-repo files every skill assumes (`CONTEXT.md`, `docs/adr/`, `docs/agents/`)
- **14 skill pages** — full guidance distilled from each `SKILL.md`, grouped:
  - *Foundations*: `setup-matt-pocock-skills`, `grill-with-docs`, `grill-me`
  - *Architecture & refactor*: `improve-codebase-architecture`, `zoom-out`, `caveman`
  - *Build & test*: `tdd`, `prototype`, `diagnose`
  - *Plan & ship*: `to-prd`, `to-issues`, `triage`, `handoff`
  - *Meta*: `write-a-skill`
- **Workflows** — three end-to-end playbooks (refactor, bug hunt, new feature)
- **Cheat sheet** — every slash command on one page

## Run it locally

### Easiest — just open the file

The site is fully static. Open `index.html` directly in any browser.

### With uv (recommended)

[`uv`](https://docs.astral.sh/uv/) reads the PEP 723 inline metadata in `serve.py`, picks the right Python, and runs it — no virtualenv needed.

```bash
uv run serve.py
# → http://localhost:8765 (auto-opens in your default browser)

# Custom port:
uv run serve.py --port 9000
```

Or the bash launcher:

```bash
./start.sh
```

### Without uv

`serve.py` has no dependencies, so plain Python also works:

```bash
python serve.py
```

## Source

Skills installed globally via:

```
npx skills@latest add mattpocock/skills -g --skill '*' --agent github-copilot -y
```

Skill files live at `~\.agents\skills\` and are auto-loaded by GitHub Copilot CLI in any new session.

## License

Content is derived from the `SKILL.md` files in `mattpocock/skills` (MIT). Styling and prose are original.
