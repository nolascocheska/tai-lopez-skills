# tai-lopez skill

A Claude skill covering Tai Lopez:
- biography and timeline
- frameworks (four pillars, Law of 33%, 67 Steps, the HUMPS "Magic Movie")
- the books he wrote and recommends
- his YouTube channel and all 753 podcast episodes
- a 2015 long-form interview
- his official site and its offers, prices and refund terms
- the marketing behind his ads
- his businesses (REV, RadioShack, Pier 1…)
- the 2025 SEC case and 2026 settlement
- his voice and meme lore

Snapshot date: **1 December 2026**. The legal story was still moving, so the skill tells Claude to check the web for anything newer.

## Layout

| Path | What it is |
|---|---|
| `SKILL.md` | Entry point: when to use the skill, accuracy rules, and which reference to read |
| `references/` | Topic files Claude loads as needed. `podcast-episodes.tsv` is the full episode list |
| `evals/` | Six test cases (prompt, expected result, one grader file per check) |
| `docs/` | This README. Not needed by Claude |

## Install

**Claude Code:** clone it into your skills folder.

```bash
git clone https://github.com/nolascocheska/tai-lopez-skill.git ~/.claude/skills/tai-lopez
```

**claude.ai:** build a `.skill` file without the repo extras, then upload it under Settings → Capabilities → Skills.

```bash
cd ~/.claude/skills && zip -qr tai-lopez.skill tai-lopez -x '*.DS_Store' 'tai-lopez/.git/*' 'tai-lopez/evals/*' 'tai-lopez/docs/*' 'tai-lopez/.gitignore'
```

## Sources

- Everything is summarized in our own words, with short quotes only.
- Sources and how far to trust each are in `references/sources.md`.
- Pirated course copies were deliberately not used.
