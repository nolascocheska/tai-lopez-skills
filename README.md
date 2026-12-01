# Tai Lopez Skills

[![Made by @nolascocheska](https://img.shields.io/badge/made%20by-%40nolascocheska-ff5a5f?logo=github&logoColor=white)](https://github.com/nolascocheska)
[![License: MIT](https://img.shields.io/badge/license-MIT-2ea44f)](LICENSE)
[![11 Agent Skills](https://img.shields.io/badge/Agent%20Skills-11-7b61ff)](skills)

**An AI business mentor that interviews you and builds your idea into a complete business system, using Tai Lopez's frameworks.** It works in Claude Code, Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode and other agents that read Agent Skills.

> Unofficial. Not affiliated with, endorsed by or connected to Tai Lopez. The frameworks are summarized in our own words from his public talks, interviews, posts and course descriptions. Nothing here is legal, tax or investment advice.

## What it does

You describe your business, or just the idea. The mentor interviews you, then works through it with you stage by stage. It does the actual work (research with sources, the numbers, the offer, scripts, outreach messages, a dated launch plan) and checks in after every stage until you approve it. Everything is saved in a `tai/` folder in your project, so you can stop and pick up in any later session.

| # | Stage | Skill | What you get |
|---|---|---|---|
| 0 | Intake interview | `tai-mentor` | `tai/brief.md`: your idea, your situation, your constraints |
| 1 | Know yourself | `tai-know-yourself` | Strengths with evidence, four pillars audit, Law of 33% network map, mentor plan, reading prescription |
| 2 | Idea test | `tai-idea-test` | Three levels of business, PVP, VRIN and inversion, a Go/Pivot/Stop verdict, three cheap tests for this week |
| 3 | Market research | `tai-market-research` | One specific customer and their drive, their own words, demand evidence, market size, competitors and the gap, all sourced |
| 4 | Business model | `tai-business-model` | The model that fits (agency, AI agency, product brand, coaching, personal brand, buying a business and more), its step-by-step playbook, unit economics and a 12-month projection |
| 5 | Offer and value ladder | `tai-offer` | A priced ladder from free to premium, the core offer stack, an honest guarantee |
| 6 | Marketing | `tai-marketing` | The PVP plan, your "Magic Movie" script (HUMPS), hooks, a 30-day content engine, 12-12-12 ad tests, an email sequence and outreach |
| 7 | Sales | `tai-sales` | Buyer types (his PASE), a question-first call script, honest closing, objection answers, follow-ups |
| 8 | Launch plan | `tai-launch-plan` | A dated 67-day sprint in his "4 seasons", a daily routine, first hires, and Tai's daily 1–10 scorecard |
| 9 | Risk review | `tai-risk-review` | Every tactic that hurt Tai's reputation checked and fixed, plus everyday business risks |
| 10 | The plan | `tai-mentor` | `tai/business-plan.md`: one page, then the details, then your first 7 days |

There's also a reference library skill, `tai-lopez`. It covers who he is, his books and podcast, his marketing history and the legal record. It also includes a detailed playbook of about 60 business frameworks from his talks, columns and show notes, each with sources and a confidence rating.

## Who it's for

Founders, coaches, consultants, freelancers and creators who want to apply Tai Lopez's methodology with an AI that **executes alongside them**, not one that just gives advice.

**It isn't for you if** you want:
- a generic copywriter filling in a template,
- a code library,
- a one-shot answer with no back-and-forth.

The mentor asks questions, pushes back, and iterates with you.

## Install

### Claude Code (plugin, recommended)

Inside Claude Code:

```
/plugin marketplace add nolascocheska/tai-lopez-skills
/plugin install tai-lopez@tai-lopez-skills
```

Then say "mentor me on my business idea", or run `/tai-lopez:tai-mentor`. To get updates, run `/plugin marketplace update`, or turn on auto-update for this marketplace.

### Codex, Cursor, Copilot, Gemini CLI, OpenCode, Amp, Goose and others

With Node 22 or later:

```bash
npx skills add nolascocheska/tai-lopez-skills --skill '*'
```

It asks which agents to install for. Add `-g` to install for all your projects instead of just this one. In Codex, start with `$tai-mentor`, or just describe your business idea.

GitHub CLI users can also run `gh skill install nolascocheska/tai-lopez-skills --all` (preview feature).

### Manual install

```bash
git clone https://github.com/nolascocheska/tai-lopez-skills.git
```

Then copy every folder in `skills/` into your agent's skills folder:

| Agent | Personal skills folder |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex, Copilot, Gemini CLI, OpenCode, Amp, Goose | `~/.agents/skills/` |

Install **all** of them. The mentor calls the stage skills by name.

### claude.ai

Zip each folder in `skills/` on its own and upload them one at a time under Settings → Capabilities → Skills:

```bash
cd skills && for s in */; do (zip -qr "../${s%/}.skill" "$s" -x '*.DS_Store'); done
```

## Using it

- **Full build:** "Mentor me: I want to start a mobile car-detailing business." The mentor interviews you in short rounds, then runs the stages in order.
- **One stage:** "Do my offer the Tai Lopez way." It asks only what that stage needs.
- **Existing business:** "Review my coaching business with these frameworks." Each stage audits what you have before changing it.
- **Quick draft:** "Draft it all on assumptions, I'll fix it later." Assumptions are labeled, and it's marked as a draft.
- **Come back later:** "Where did we leave off?" It reads `tai/progress.md` and continues.

## What it won't do

Tai's playbook includes tactics that hurt his credibility or drew regulators. This library keeps the mechanics that work and drops those. It won't help with:
- billing that's hard to cancel,
- fake scarcity,
- borrowed status symbols,
- income guarantees,
- raising money from your audience without a securities lawyer,
- undisclosed endorsements or fake reviews,
- using Tai Lopez's name or face to sell your product.

It never speaks as him or invents his quotes.

## Tests

The `evals/` folder has test cases for each skill. With Claude Code v2.1.269 or later, run them from the repo root:

```bash
claude plugin eval . --scaffold --allow-tools Write,Edit,Bash
```

These are real, billed model runs.

## Sources

- Summaries are in our own words, with short quotes only.
- Sources and how far to trust each are in `skills/tai-lopez/references/sources.md`.
- Pirated course copies were deliberately not used.
- His self-reported claims are labeled as his.
- The 2025 SEC case is described as allegations, with the reported 2026 settlement status as of December 2026.

## Found a mistake? Help fix it

If a skill gets a fact wrong, gives risky or unhelpful advice, or breaks, please report it so it can be corrected for everyone. No coding needed: just fill in a short form.

- [Report wrong or outdated information](https://github.com/nolascocheska/tai-lopez-skills/issues/new?template=wrong-or-outdated.yml)
- [Report a bad answer or skill problem](https://github.com/nolascocheska/tai-lopez-skills/issues/new?template=skill-problem.yml)
- [See open issues](https://github.com/nolascocheska/tai-lopez-skills/issues)

Want to fix it yourself? Pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Made by **[@nolascocheska](https://github.com/nolascocheska)**.

Thank you to everyone who reports a problem or sends a fix. You're credited in the issue tracker and the project history.

If this library helps you build something, a ⭐ on GitHub is always appreciated. Sharing, forking or adapting it? Please keep this credit and the copyright notice in `LICENSE`.

## License

MIT. See `LICENSE`.
