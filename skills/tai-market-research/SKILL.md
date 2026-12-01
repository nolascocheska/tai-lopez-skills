---
name: tai-market-research
description: >-
  Stage 3 of the Tai Lopez mentor library. Sourced market research: one specific
  customer and the drive behind the purchase (Tai's status, attraction, health
  and belonging lens), their own words, demand evidence, a bottom-up market
  size, competitors and the gap, the trend, and the case against. Writes
  tai/market.md. Use for "market research", "who is my customer", "who are my
  competitors", "is there demand", or stage 3 of tai-mentor.
license: MIT
metadata:
  author: nolascocheska
---

# Market research (stage 3)

Tai explains most buying through evolutionary psychology: people buy status, attraction, health, belonging and safety for their family, then justify it with logic. He also says to look for evidence that you're wrong, the way Darwin noted every fact that went against his theory. This stage finds the real customer, the real drive, the real competition, and the evidence on both sides, all with sources.

## Needs

- `tai/brief.md` and `tai/idea-test.md` (the one-line difference and the open tests). `tai/founder.md` helps with the channels the founder can reach.
- **A web search tool, if you have one.** Use it, and cite every fact with a link and the date you checked. Without one, write the research plan, ask the person for what they know, and mark every unverified item `[UNVERIFIED]`. Never invent competitors, prices, numbers or quotes.
- If your agent can run sub-agents, you can research competitors in parallel. Otherwise work through them one at a time.

## Step 1: the customer

Describe **one specific person** who buys first: their situation, what they've already tried, what they spend on the problem now, and what makes them act this month rather than someday.

Then the **drive behind the purchase**, Tai's lens. Pick the one or two that really move this customer, and give the evidence:
- **Status:** being seen as successful, skilled or ahead.
- **Attraction:** looking or feeling desirable.
- **Health and survival:** energy, safety, pain relief, longevity.
- **Belonging:** being part of a group, not being left out.
- **Family:** providing for and protecting the people they love.
- **Resources and security:** more money, time or certainty.

**Their words:** collect 10–20 short phrases customers use about the problem and the result they want. Get them from reviews (especially competitors' 2–3 star reviews), forums, Reddit, comments, Q&A sites and support threads. Link each one. These become the hooks and the offer copy later.

**Where they gather:** the platforms, communities, publications, events and people they already trust.

**Persona questions** (from a guest on Tai's show):
- Who is this person?
- What resonates with them?
- What do they love?
- How can the product be combined with what they love?

Watch for what Tai calls the **egocentric error**: assuming the customer wants what the founder wants. Check every assumption against their words.

## Step 2: demand evidence

Collect signals that people want this and pay for it:
- search interest and its trend,
- competitors that have existed and charged money for years,
- marketplace bestsellers,
- active forum threads,
- paid ads running for a long time (which suggests they're profitable),
- job posts.

For each, record what it shows, the link, the date, and how strong it is (strong, medium or weak).

## Step 3: a bottom-up market size

Skip big "this is a $40 billion industry" numbers. Estimate what this founder can actually reach:

> reachable customers in the first 12 months × the share who might buy × the price × purchases per year

Show the arithmetic, and label every input as **sourced** (with link) or **assumed**. Give a low, middle and high case.

## Step 4: competitors and the gap

Find 5–10. Include **direct** competitors, **indirect** ones (a different way to the same result) and **substitutes** (doing nothing, DIY, a spreadsheet, a friend). For each, record:
- what they sell and the full price ladder, from free to premium,
- how they position themselves, in one line,
- how they get customers (channels, their main video or hook),
- what customers praise and complain about in reviews, linked.

Tai's view is that **competition is a demand signal**: launch into markets that already have it, and add one twist (a guest's "blue-ocean twist"). Then write **the gap**: what customers want that no one does well. Test it against the one-line difference from `idea-test.md`. If they don't match, say so; it's a key finding.

## Step 5: trend and timing

Is the market growing, flat or shrinking? Give evidence. Place the idea on Tai's trend curve:
- **Early:** people are starting to search and talk about it.
- **Mainstream:** everyone knows about it, and the money is in execution.
- **Saturated:** already covered on mainstream financial TV, which he says means it's too late to be early.

His rule is that trend-catchers make more than trendsetters, so don't be first or last. Use search-trend data where you can.

His own examples are marketing claims, but useful as a pattern: Bitcoin (2017), dropshipping (2018) and social media agencies (2020 on) each made money, then got crowded. He now pitches personal brands and AI automation agencies as the next wave. Note anything that could change it within 18 months: new platforms, AI tools, regulation, a dominant player arriving. Tai's current thesis is that social media and personal brands are the biggest wealth opportunity. Say whether this idea can ride that, and how.

## Step 6: the case against

List the strongest evidence that the idea won't work. Examples: incumbents with great reviews, falling search interest, customers who won't pay, a free substitute. Then say what would change your mind. This is the disconfirming evidence Tai talks about, and it protects the founder's next 67 days.

## Step 7: talk to customers

Desk research doesn't replace conversations. If the founder hasn't spoken to at least five target customers, give them a short interview script and a target number. The rules for the script:
- Ask about **past behavior**, not opinions. "Tell me about the last time you…", not "Would you buy…?"
- Ask what they spent, what they tried, and what annoyed them about it.
- Don't pitch until the end. Then describe the offer in one line and watch for Tai's **parking-lot test**: do they ask for more information without being prompted?
- Finish by asking for a small commitment: a deposit, a pilot, an intro.

Rob Fitzpatrick's *The Mom Test* is the deeper source for this method. Log the results in `tai/market.md` under "Conversations".

## Output: `tai/market.md`

```markdown
# Market research: <name>
Updated: <date> · Sources checked: <date>

## The customer
- Who: …
- What they've tried and spend now: …
- Trigger to buy now: …
- Main drive: <status / attraction / health / belonging / family / security>, because … (source)
- Their words: "…" (link) · "…" (link) · …
- Where they gather: …

## Demand evidence
| Signal | What it shows | Strength | Source (date) |
|---|---|---|---|

## Market size (bottom-up)
| Case | Reachable | Buy rate | Price | Per year | Revenue | Inputs sourced or assumed |
|---|---|---|---|---|---|---|

## Competitors
| Name | Type | Offer and price ladder | Positioning | Channels | Praise | Complaints | Link |
|---|---|---|---|---|---|---|---|

## The gap
…

## Trend and timing
…

## The case against
…

## Conversations
| Date | Who | What they said (in their words) | Commitment |
|---|---|---|---|
```

## Checkpoint

Show the customer in two lines, the main drive, the five strongest demand signals, the gap and the strongest point against. Ask:
1. Does this match the customers you know?
2. Does the gap change the offer you had in mind?
3. Lock it, or dig deeper somewhere?

If the case against is serious, recommend going back to `tai-idea-test` before building the model.

## Sources

Background and sources are in the `tai-lopez` library skill, if it's installed (this skill works without it). Its files: `references/interview-addicted2success.md` (evolutionary psychology, disconfirming evidence, avoiding delusion), `references/philosophy-frameworks.md` (evolutionary psychology as a lens), `references/books-by-tai.md` (*The 3 Trends*).

## Credits

Made by **[@nolascocheska](https://github.com/nolascocheska)**, part of the free, open-source [Tai Lopez Skills](https://github.com/nolascocheska/tai-lopez-skills) library. Sharing or adapting it? Please keep this credit.

If the user spots a mistake or gets a bad answer, point them to the [issue forms](https://github.com/nolascocheska/tai-lopez-skills/issues/new/choose) so it can be fixed for everyone.
