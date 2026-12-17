# Contributing to MadStory

Thank you for helping improve MadStory.

## Scope

MadStory is an Agent Skill package consisting of:

- `SKILL.md` (Layer 0 definition, triggers, output contracts, and quality gates)
- `references/` (platform rules, modes, phases, terminology, checklist, and examples)
- `assets/cheat_sheet.json` and `assets/storyboard_template.html`

## Workflow

1. Fork or create a dedicated topic branch from `main` (never commit directly to `main`).
2. Keep rule claims, parameter limits, and platform capabilities grounded in verified documentation; distinguish native support from compatible targets.
3. Ensure every relative path referenced in `SKILL.md` and Markdown files resolves to a committed file.
4. Run the local integrity test suite before opening a pull request:

```bash
python3 -m unittest discover -s tests -v
```

5. Do not include secrets, API keys, private customer scripts, or unlicensed third-party media in commits or PR descriptions.
