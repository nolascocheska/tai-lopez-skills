---
name: tai-sales
description: >-
  Stage 7 of the Tai Lopez mentor library. Builds the sales system: reading
  buyers with Tai's PASE types (practical, action, social, emotional), a
  question-first call script, closing honestly on the first call with a
  down-sell or payment plan instead of "let me think about it", answers to the
  real objections, follow-ups, referral networking, and when to add closers.
  Writes tai/sales.md and scripts in tai/assets/. Use for "sales script", "how
  do I close", "objection handling", "sales calls", "turn DMs into clients", or
  stage 7 of tai-mentor.
license: MIT
metadata:
  author: nolascocheska
---

# Sales (stage 7)

Tai's view is that if you can sell, you'll always be in demand, and that sales isn't manipulation: it's getting someone to hear your side of the story. (He also claims most self-made billionaires started in sales. That's his claim, not a verified statistic.) This stage turns the offer into conversations that close, without the pressure tactics his critics objected to.

## Needs

- `tai/offer.md` (rungs, prices, terms, which rungs work as a down-sell), `tai/market.md` (the customer's words and objections), `tai/marketing.md` (where leads come from) and `tai/founder.md` (personality and strengths).
- If the offer isn't locked, run `tai-offer` first.

## Step 1: how each rung gets sold

Match the sales motion to the price:

| Price | Motion |
|---|---|
| Under about $100 | Self-serve: the offer page does the selling. No call |
| About $100–$2,000 | A chat, DM or short call. One conversation |
| High ticket | A real sales call. Later, possibly a setter who books calls and a closer who runs them |

Write which motion each rung uses.

## Step 2: read the buyer (PASE)

Tai sorts people by how they talk and how fast, then adapts:

| Type | Signals | How to sell to them |
|---|---|---|
| **P**ractical | Slow, careful, thinks before speaking, asks for details | Numbers, process, proof in writing, time to decide |
| **A**ction | Blunt, fast, says what they want | Lead with the result and the price. Skip the small talk. Ask for the decision |
| **S**ocial | Chats first, cares about people and stories | Build rapport, tell customer stories, mention people they know |
| **E**motional | Quieter with strangers, careful about trust | Lower the pressure, reassure, let them go at their pace, follow up kindly in writing |

Also name the **founder's own type**, and the blind spot it creates. For example, an Action founder rushes a Practical buyer.

## Step 3: the call script

Write `tai/assets/sales-call.md` in the founder's voice, built on Tai's call basics. Ask questions before features, keep the prospect talking, use silence, choose the frame, and bring real energy.

1. **Frame (1 minute):** the agenda, and why you're the person to help: the one-line difference, in plain words.
2. **Questions (most of the call):**
   - What's going on now?
   - What have you tried?
   - What is it costing you?
   - What result do you want, and by when?
   - Why now?

   Use their words from `market.md`. Let them talk, and leave pauses.
3. **Play it back:** summarize their problem in their own words, and check it's right.
4. **Fit:** present only the parts of the offer that answer what they said. If it isn't a fit, say so and point them somewhere better. That's the win-win rule.
5. **Price and terms:** plainly, including how cancelling and refunds work.
6. **Ask for the decision.**
7. **If they hesitate,** find the real objection. Tai calls the first objection "protest behavior": often not the real reason. Ask something like "If that part were solved, would you want to go ahead?" Then answer the real one.
8. **Decide on the call.** Tai notes people rarely answer follow-ups now. So instead of "let me think about it", offer a clear choice: the full offer, a smaller rung (a down-sell), a payment plan with the total cost stated, or a clean "no". A no is fine. Never invent a deadline.

**Energy:** Tai talks about transferring conviction. That comes from believing the offer helps, not from hype. If the founder doesn't believe it, go back to the offer.

## Step 4: the objection bank

Write `tai/assets/objections.md`. For each top objection from `market.md` (price, trust, timing, "I can do it myself", partner approval), give:
- what it usually really means,
- the honest answer,
- the proof that backs it up,
- when to walk away.

## Step 5: messages

Write `tai/assets/follow-ups.md`:
- **An opener to book a call:** short, specific, useful. Link it to the outreach in `marketing.md`.
- **A pre-call message:** what to expect, how long, what to bring.
- **A same-day recap after the call:** what they said, the option discussed, the next step.
- **Two respectful follow-ups,** then stop.
- **A 30-day check-in** for "not now", with something useful attached.

## Step 6: referrals and networking

Tai's networking habits, applied to sales:
- If you're weak at networking, work with someone who's good at it.
- Get phone numbers, not just emails, and text.
- Don't over-follow-up.
- Speak their language.
- Leave them wanting more.
- Go to events outside your field.
- His "one for one" rule: when someone helps you, help them back.

Add a **referral ask** at the moment a customer gets a result, with a simple thank-you for referrers. Disclose it if it's paid.

## Step 7: numbers to track

Track conversations booked per week, show rate, close rate, average order value, and refunds. Put them next to the conversion assumptions in `tai/numbers.json`. If they're off, update the inputs and re-run the numbers.

## Step 8: when to add help

Add help only once the founder has closed enough deals to know what works, about 20 or more.
- **Setter and closer:** a setter books qualified calls, a closer runs them.
- **Who should sell on commission:** Tai's view is that commission suits "maximum-minded" people who want unlimited upside. People who prize stability or fairness above results do better on salary.
- **Training:** scripts plus recorded calls reviewed weekly, and quizzes until the script is known cold. That's his "assume nothing, train everything" system.

## Integrity rules

- No invented deadlines, fake "last spot", or pressure to decide.
- No income or results promises on calls.
- Terms in writing before payment.
- Payment plans show the total cost.
- Honor the refund policy without making people fight for it.

These are where his own funnel drew complaints.

## Output: `tai/sales.md`

```markdown
# Sales: <name>
Updated: <date>

## How each rung is sold
| Rung | Price | Motion |
|---|---|---|

## Buyer types (PASE) for this customer
Most common: … · Founder's type and blind spot: …

## Assets
- Call script: tai/assets/sales-call.md
- Objection bank: tai/assets/objections.md
- Messages: tai/assets/follow-ups.md

## Referrals
…

## Numbers to track
| Metric | Target (from numbers.json) | Actual |
|---|---|---|
```

## Checkpoint

Show the motion per rung, the opening 60 seconds of the call script, the two hardest objections with their answers, and the down-sell. Ask:
1. Would you be comfortable saying this out loud?
2. Which objection do you hear most that isn't here?
3. Lock sales and build the launch plan?

## Sources

Background and sources are in the `tai-lopez` library skill, if it's installed (this skill works without it). Its files: `references/business-playbook.md` (section 6: PASE, closing, call basics, sales teams, networking; section 4.7: down-sells and payment plans), `references/business-frameworks.md`.

## Credits

Made by **[@nolascocheska](https://github.com/nolascocheska)**, part of the free, open-source [Tai Lopez Skills](https://github.com/nolascocheska/tai-lopez-skills) library. Sharing or adapting it? Please keep this credit.

If the user spots a mistake or gets a bad answer, point them to the [issue forms](https://github.com/nolascocheska/tai-lopez-skills/issues/new/choose) so it can be fixed for everyone.
