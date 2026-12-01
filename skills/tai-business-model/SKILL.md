---
name: tai-business-model
description: >-
  Stage 4 of the Tai Lopez mentor library. Picks the business model that fits
  the founder from the models Tai teaches (service agency, coaching and courses,
  personal brand, ecommerce brand, partnerships for equity, buying and
  relaunching brands), lays it out on one page, and runs real unit economics and
  a 12-month projection with the bundled numbers script. Writes tai/model.md and
  tai/numbers.json. Use for "what business model", "do the numbers", "is this
  profitable", "unit economics", "break-even", or stage 4 of tai-mentor.
license: MIT
metadata:
  author: nolascocheska
---

# Business model (stage 4)

The same idea can be run as several different businesses. A video editor can freelance, run an agency, sell a course, or take equity in clients. This stage picks the model that fits this founder's strengths, money and time, then proves with numbers that it can work.

## Needs

- `tai/brief.md`, `tai/founder.md` (strengths, roles, time, money), `tai/idea-test.md` and `tai/market.md` (customer, prices, competitors).
- Ask for anything missing that the numbers need, in one round: prices, delivery cost per sale, expected new customers per month, cancellation rate for subscriptions, and what a customer costs to get. If they don't know, use labeled assumptions with a range, and say which test would replace each one.

## Step 1: the models Tai teaches

Score the realistic candidates (usually two to four) on the six factors in the table below. Then recommend one primary model, and say what could come later.

| Model | What it is | Fits | Watch out for |
|---|---|---|---|
| **Service or agency** (his social media marketing agency course) | Sell an outcome to businesses, such as leads, content or ads, on a monthly retainer. Start by doing the work yourself, pick one niche, then document and hire | Freelancers, consultants, skilled operators; little capital | Founder time caps growth; churn; scope creep |
| **Coaching, courses and mentorship** (his own model: 67 Steps, VIP membership, mentorship by application) | Package expertise as a ladder: free content, a cheap product, a course or membership, then high-ticket coaching | Coaches, consultants, experts with proven results | Results must be real; heavy upselling erodes trust; refund load |
| **Personal brand, audience first** (*The 3 Trends*) | Build attention on social media first, then make money from it: your own products, services, sponsorships, affiliates, events | Creators, anyone willing to publish daily | Slow to start; platform dependence; disclosure rules |
| **Ecommerce or product brand** (his 67 Ecommerce course) | Sell a product online, ideally your own brand rather than generic dropshipping, driven by content, influencers and ads | Product people with some capital and an eye for marketing | Inventory, margins after ads and returns, copycats |
| **AI automation agency** (his 2025 pick for a starter business) | Set up ready-made AI tools for a business's repetitive tasks, for a setup fee plus a monthly retainer | Founders comfortable with tools | Needs one solid case study first; tools change fast |
| **Buy a small business or franchise** | Buy an existing business, often from an owner retiring with no successor, or a small franchise | Founders with some capital and low risk tolerance | Due diligence; debt; needs an accountant and a lawyer |
| **Home-sharing management** | Start with your own spare rooms, then manage short-term rentals for other owners | Local operators | Local short-term-rental laws; sublease rights |
| **Partnership for equity** (his "investor, partner or advisor" role) | Bring marketing or distribution to an existing business for equity or a revenue share instead of a fee | People with an audience or growth skill | Legal agreements; misaligned partners; slow payout |
| **Buy and relaunch a brand** ("brands don't die", the REV thesis) | Buy a fallen brand's name cheaply and relaunch it online | Experienced operators with real capital | Highest risk. REV's mixed results and the SEC case show the danger. Raising outside money needs securities lawyers |

**The six factors** (1–5 each):
- **Founder fit:** do their strengths cover this model's critical job?
- **Capital needed** versus what they have.
- **Time to the first dollar.**
- **Margin** after delivery and acquisition.
- **Scalability** without the founder's hours.
- **PVP fit:** can virality carry it, and can paid traffic pay back?

**Once a model is chosen, follow its step-by-step playbook** in this skill's `references/model-playbooks.md`: the agency's seven steps and tiers, the ecommerce starter sequence, the course formula, the personal-brand tactics, partner screening, and funding choices.

Tai's own path is a useful pattern to suggest when it fits: **sell a service first** (cash and proof), **turn what you learn into a product** (leverage), then **take equity** in businesses you help grow.

## Step 2: the one-page model

- **Customer** (from `market.md`) and the **one-line difference** (from `idea-test.md`).
- **Revenue:** each rung that will be sold. The offer stage refines them.
- **Delivery:** what has to happen for each sale, who does it, and how long it takes.
- **Channels:** where customers come from (PVP order: product, then virality, then paid).
- **Key costs:** delivery per sale, fixed costs per month, startup costs.
- **Key partners and resources:** suppliers, tools, people (from the Law of 33% map).

## Step 3: the numbers

Write `tai/numbers.json` from the founder's answers. To see the format, run this from the project folder (the script is in this skill's own `scripts/` folder):

```bash
python3 <this skill's folder>/scripts/numbers.py --example
```

Then run:

```bash
python3 <this skill's folder>/scripts/numbers.py tai/numbers.json --out tai/numbers.md
```

If the business already has subscribers, set `existing_customers` on that rung, so they're counted from month 1.

It reports, for each rung, the gross profit per sale, the customer's value against what they cost to acquire, and the payback. Then it gives a month-by-month projection, the first profitable month, the most cash needed, and PASS/FAIL checks. Every figure comes from the inputs. Change the inputs, never the report.

**If you can't run Python**, use the same formulas by hand and show your working:
- Gross profit per sale = price × (1 − payment fee %) − delivery cost.
- Subscription customer value = monthly gross profit ÷ monthly cancellation rate.
- One-time customer value = gross profit per sale (plus any repeat purchases you can justify).
- Value to cost = customer value ÷ acquisition cost. Aim for at least 3.
- Payback = acquisition cost ÷ gross profit per sale or month.

**Read the results with the founder:**
- Which checks fail, and why.
- What happens if acquisition costs 50% more, or the price drops 20%? Change the inputs and run again.
- **Which growth lever to pull.** There are two ways to more profit: cut costs or raise sales. And three ways to raise sales: more customers, more per customer (a higher rung), and more often (repeat purchases). Set targets by lever.
- **Check the five P's.** Tai adds **Personnel** to product, price, place and promotion. Who delivers, sells and runs it? A model with no people plan isn't finished.
- **The fix levers, in Tai's order:**
  1. Make the product better so customers stay and refer (P).
  2. Build referral and word of mouth to cut acquisition cost (V).
  3. Raise the price or add a higher rung (the value ladder).
  4. Only then add paid traffic (P).

## Step 4: the money plan

Tai's view is that the best return is spending on your own brain and business. He also says to keep emergency savings, and to keep expectations low for passive market returns. Apply that to the startup money:
- What goes to **skills** (one course, book or mentor that removes the biggest gap),
- what goes to the **minimum needed to deliver**,
- what goes to the **first tests**,
- and what stays as a **buffer**.

Don't borrow, or take money from friends or followers, for an unproven idea. If outside money comes up, use the funding section of `references/model-playbooks.md`:
- Bootstrap to keep control, or raise when opportunities outgrow your cash.
- Plan the exit before raising.
- Pick investors who've won in the category.
- Any investment from customers or followers needs a securities lawyer first.

This explains the trade-offs; it isn't personal financial advice.

## Step 5: how it scales

The path in three moves: **do it yourself** until it works, **write the steps down**, then **hire or partner** for the parts that aren't the founder's strengths (see the role plan in `founder.md`). Name the revenue level, or the weekly hours, at which each move happens.

## Output: `tai/model.md`

```markdown
# Business model: <name>
Updated: <date>

## Recommended model
<model> because … · Later: …

## Model comparison
| Model | Founder fit | Capital | Time to first $ | Margin | Scale | PVP fit | Total |
|---|---|---|---|---|---|---|---|

## One-page model
- Customer and difference: …
- Revenue rungs: …
- Delivery: …
- Channels: …
- Key costs: …
- Partners and resources: …

## Numbers (from tai/numbers.md)
- Key figures: gross profit per sale, value to cost, first profitable month, cash needed
- Checks failing: … · Fixes: …
- Stress test: acquisition +50% → … · price −20% → …

## Money plan
| Use | Amount | Why |
|---|---|---|

## How it scales
…
```

## Checkpoint

Show the recommended model with its reason, the key numbers, any failing checks and the top fix. Ask:
1. Do these inputs match reality? Which ones are guesses?
2. Are you comfortable with the cash needed and the first profitable month?
3. Lock the model and design the offer?

## Sources

Background and sources are in the `tai-lopez` library skill, if it's installed (this skill works without it). Its files: `references/business-frameworks.md`, `references/philosophy-frameworks.md` (brands don't die, SMMA, low-to-high ticket), `references/interview-addicted2success.md` (money views), `references/businesses-and-legal.md` (REV).

## Credits

Made by **[@nolascocheska](https://github.com/nolascocheska)**, part of the free, open-source [Tai Lopez Skills](https://github.com/nolascocheska/tai-lopez-skills) library. Sharing or adapting it? Please keep this credit.

If the user spots a mistake or gets a bad answer, point them to the [issue forms](https://github.com/nolascocheska/tai-lopez-skills/issues/new/choose) so it can be fixed for everyone.
