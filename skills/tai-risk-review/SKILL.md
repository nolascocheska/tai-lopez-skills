---
name: tai-risk-review
description: >-
  Stage 9 of the Tai Lopez mentor library. Audits an offer, funnel or plan for
  the tactics that hurt Tai Lopez (hard-to-cancel billing, fake scarcity, wealth
  props, income claims, raising money from fans, hidden endorsements) and for
  everyday business risks, rating each red, amber or green with a fix. Writes
  tai/risk-review.md. Use for "is this ethical", "will this get me in trouble",
  "review my funnel", "risk check", or stage 9 of tai-mentor.
license: MIT
metadata:
  author: nolascocheska
---

# Risk review (stage 9)

Tai's marketing machine worked, and parts of it also hurt him. Customers complained about hard-to-cancel billing and endless upsells. Critics called the wealth imagery a prop. In 2025 the SEC sued him and his REV co-founders, alleging they misled investors (allegations, not findings, and a settlement was proposed in late 2026). This stage makes sure the founder keeps the good mechanics and none of the bad.

This is a business review, not legal advice. When something needs a professional, say so and name the kind of professional.

## Needs

- Every `tai/` file that exists, especially `offer.md`, `marketing.md`, `assets/`, `model.md` and `launch-plan.md`. You can also review a pasted offer, funnel or ad on its own.
- Where the business operates (country, and state if it's in the US), because the rules differ. Ask if it's unknown.

## Part 1: the Tai red flags

Check each one against the actual documents and assets. Quote the line that triggers a flag.

| # | Check | Red if… |
|---|---|---|
| 1 | **Cancellation and billing** | A subscription or trial is harder to cancel than to join, the renewal date or price isn't stated clearly before payment, or there's a cancellation fee hidden in the terms |
| 2 | **Scarcity and urgency** | A deadline, countdown or "only N left" isn't literally true |
| 3 | **Status props** | Cars, houses, travel or results shown aren't the founder's own, or are presented as typical |
| 4 | **Income and results claims** | Promises of earnings or results ("make $10K a month", "guaranteed") without proof that they're typical |
| 5 | **Raising money from customers or followers** | Any investment, profit share, token or "partner" offer to the audience. That needs a securities lawyer first, always |
| 6 | **Endorsements and affiliates** | Paid partners, affiliates or gifted reviews that aren't disclosed |
| 7 | **Testimonials and reviews** | Fake, bought or cherry-picked reviews presented as typical; "as seen on" logos that aren't true |
| 8 | **Upsell pressure** | Customers are pushed to the next rung before they got results from the current one |
| 9 | **Using Tai Lopez** | His name, face, quotes or brand used to sell the founder's product |
| 10 | **Manipulative persuasion** | Tactics critics flagged in his marketing: fake entry barriers ("applications" anyone gets through), wearing people down with very long videos, painting critics as "haters", or pressure scripts that don't allow a "no" |

## Part 2: business risks

| # | Check | Red if… |
|---|---|---|
| 11 | **Channel concentration** | More than about 70% of planned leads depend on one platform or one ad account |
| 12 | **Cash runway** | Planned spend runs out before the break-even in `numbers.json` |
| 13 | **Unit economics** | A customer costs more to acquire than they earn in gross profit, with no plan to fix it |
| 14 | **Founder load** | The weekly plan breaks the pillar guardrails in `founder.md` |
| 15 | **Key-person risk** | Delivery depends entirely on the founder, with no plan to document or delegate |
| 16 | **Legal basics** | No business registration, terms, privacy policy, refund policy or required licences for the industry and location |
| 17 | **Name and brand** | The name or logo hasn't been checked against existing trademarks and domains |
| 18 | **Partners** | A co-founder or partner without a written agreement, or picked without screening. Tai calls the wrong partner the #1 business mistake, and says to start with one small project first |
| 19 | **Personal exposure** | The founder personally guarantees something they couldn't pay, signs a contract they don't fully understand, or risks money they couldn't survive losing (all lines Tai repeats) |

## Part 3: where rules usually apply

Name the areas that apply to this business and where they operate, and point the founder to check them. Don't give a legal opinion. Common ones:

- **Subscriptions and auto-renewal.** Many places require clear terms before purchase, consent to the renewal, and an easy way to cancel. Examples: US federal law (ROSCA), US state automatic-renewal laws, and EU and UK consumer rules.
- **Advertising claims.** Earnings and health claims must be backed up; regulators such as the US FTC act on income claims. Ad platforms also restrict "get rich" and before-and-after claims.
- **Endorsements and reviews.** Disclose material connections, and never post fake reviews. The US FTC has guides and a rule on both.
- **Investments.** Offering investments to the public generally needs registration or an exemption. Talk to a securities lawyer before saying the word "invest" to an audience.
- **Privacy.** Collecting emails or running ads with tracking brings in privacy and anti-spam rules (for example GDPR in Europe, CAN-SPAM in the US).
- **Industry licences.** Finance, health, food, real estate and legal services often need permits or licences.

## Rating and fixes

Rate every check:
- **Red:** fix before launch.
- **Amber:** fix within the first 30 days, or monitor.
- **Green:** fine.
- **N/A:** doesn't apply.

Every red or amber gets a specific fix written as the new wording or new setting, not "be careful". Example: change "Only 3 spots left!" to "I take 5 new clients a month so each gets my full attention; 2 spots are open for March."

## Output: `tai/risk-review.md`

```markdown
# Risk review: <name>
Updated: <date> · Operates in: …

## Summary
Red: N · Amber: N · Green: N · Professionals to see: …

## Findings
| # | Check | Rating | Evidence (quote or file) | Fix |
|---|---|---|---|---|

## Rules to check where you operate
- …

## Fixed since last review
- <date>: …
```

When a fix is agreed, edit the source file (offer, asset or plan) directly, and log it under "Fixed since last review".

## Checkpoint

Show the counts, every red item and its fix. Ask:
1. Shall I apply these fixes to the offer and assets now?
2. Is there anything planned that isn't written down yet, like ads, a partner deal or a launch promo?

The stage is done when there are no open reds. Then `tai-mentor` compiles the plan.

## Sources

Background and sources are in the `tai-lopez` library skill, if it's installed (this skill works without it). Its files: `references/marketing-playbook.md` (what backfired), `references/businesses-and-legal.md` (the SEC case and REV), `references/official-site.md` (his current billing terms).

## Credits

Made by **[@nolascocheska](https://github.com/nolascocheska)**, part of the free, open-source [Tai Lopez Skills](https://github.com/nolascocheska/tai-lopez-skills) library. Sharing or adapting it? Please keep this credit.

If the user spots a mistake or gets a bad answer, point them to the [issue forms](https://github.com/nolascocheska/tai-lopez-skills/issues/new/choose) so it can be fixed for everyone.
