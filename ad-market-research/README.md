# Ad Market Research

What a whole market runs on Meta, read creative by creative - and what brands in other regions do that the home market has not tried yet.

Not a teardown of one competitor. The unit is the market: every relevant brand in one country, read the same way, then compared with the same market abroad.

## The problem

A marketing team usually knows its two closest competitors. With this build, a team gains insights about:

- what the whole market leads with this month: offers, formats, hooks;
- which ads a brand is scaling right now;
- a full scan of brands from the same industry in different regions: what brands in a more mature market abroad do that nobody at home has tried.

Agencies sell this as a quarterly deck, built by hand and out of date when it lands. The data is public: every Meta ad sits in the Ad Library. What is missing is the reading.

## What it produces

```
Market page  ->  one cross-brand summary: what the market leads with, who is scaling, who is dark
  |
  +-- Brand teardown x N  ->  exec summary + up to N creatives (you decide how many), each with a structured read
  |
Region comparison  ->  home market vs reference market abroad
  |
Playbook  ->  5 plays for a brand at home, each with "Seen in:" brands and a local check
```

A synthetic example of each layer: [example-output.md](example-output.md).

## How it works

```
Brand list (name + Ad Library page ID, per country)
  -> 1. Harvest     page-scoped Ad Library scrape, active ads only, capped per brand
  -> 2. Select      distinct creatives, live first; slots kept for the ads with the most live variants
  -> 3. Read        vision model reads each creative: format, what is shown, hook, angle,
                    offer and CTA, "steal or beat"; a person on screen -> detect, verify, then name
  -> 4. Funnel      audience and objective only from UTM tokens in the landing URL, never guessed
  -> 5. Summarise   brand summary, then a cross-brand market summary, then the region comparison
  -> 6. Gate        every card has a creative, every brand has a summary and an offer line
  -> 7. Publish     static pages; creatives self-hosted
```

- **Runs in waves.** Brands run 3 at a time against one n8n workflow; each run is matched back to its brand by page ID, so concurrency is safe. A failed brand is retried once at the end.
- **Snapshots, not a dashboard.** Each run is dated. Re-running at a seasonal moment and diffing against the last snapshot answers "what did they open the season with".

## Stack

| Part | Tool |
|---|---|
| Orchestration | n8n (one workflow per brand run) + Python wave driver |
| Harvest | Apify Ad Library scraper, page-scoped, capped at 200 ads per brand |
| Page ID lookup | anysite (keyword search finds the advertiser ID) |
| Creative reads | Gemini 2.5 Flash via OpenRouter; Claude for the interactive single-brand variant |
| Person check | web search to verify a public figure before naming them |
| Summaries and playbook | Claude |
| Pages | Astro static site, deployed by GitHub Actions |

## What I learned building it

- **Scope by advertiser page, not by keyword.** Keyword search over the Ad Library returns affiliates and resellers for generic brand names, and misses catalogue ads whose text never says the brand. Only the page-scoped scrape is complete.
- **Ask for active ads only.** The "all ads" listing came back as an old archive slice: 200 ads, none live, while the brand had 16 live ads that day.
- **Show creatives, not clusters.** Clustering near-duplicates collapsed a large advertiser to one card. The unit is now the distinct creative, with live variant counts showing what is being scaled.
- **Every card shows a creative.** Video -> thumbnail; dynamic catalogue ad -> one catalogue frame. Empty frames broke twice, so a gate script checks it before every publish.
- **Link to the brand's ad wall, not the single ad.** Single-ad links lag days behind for fresh ads. The page-level link needs an explicit country, active status and page search type to open in a browser.
- **Self-host the creatives.** CDN image links expire within days.
- **A person on screen is a hypothesis.** Detect, verify with a web search, then name. Unverified stays "resembles X (unverified)". If the person is a verified public figure, that is the strategy, so the read says why the brand rents that face.
- **No ads is not the same as dark.** When a brand page shows nothing, search the Ad Library for the offer's domain: the spend often runs from a proxy page.
- **A play from abroad gets a local check.** One play that worked abroad was not allowed at home and was cut before publishing. Every cross-region play now carries a local rules check.

## Result

- Two markets read side by side: 15 brands at home, 12 abroad, up to N creatives per brand on the page and the full library behind it.
- A full market re-run takes about an hour of wall-clock time; scrape cost is cents per brand.
- Four dated snapshots of the home market over one season, each diffed against the last.
- The region playbook turned "what is the market doing" into five concrete plays a local brand can brief to its creative team.

## What I would change

- Move the selection, read and gate steps out of site-specific scripts into one package, so a new market is a config file, not a code change.
- Store every snapshot as data first and render pages from it, so diffs between snapshots are a query, not a manual read.
- Add spend proxies (live variant count over time) to separate "tested once" from "scaled for weeks".
