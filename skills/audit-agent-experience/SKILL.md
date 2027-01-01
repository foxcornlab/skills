---
name: audit-agent-experience
description: "Audit how a website reads to AI agents: crawl access, machine-readable content, and discovery files. Use when agents misread, cannot fetch, or cannot cite a site that looks fine to humans."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.2.0"
  category: quality
---
# Audit Agent Experience

## When to use

Use this when a site looks fine in a browser but agents fetch it badly,
quote it wrong, or cannot find what it offers. Humans get the rendered
page; agents get raw HTML, robots rules, sitemaps, and whatever
machine-readable files the site remembered to publish. The gap between
those two views is where agent traffic quietly fails.

## Inputs

- The site URL and the pages that matter most: home, docs, pricing,
  product, contact, and anything agents should cite
- What agents should be able to do: read, cite, compare, buy, book,
  or call an API
- Current discovery files if any: robots.txt, sitemap, llms.txt,
  agent instructions, structured data, API docs

## Workflow

1. **Fetch like an agent.** Request key pages without JavaScript and
   read what comes back. If the meaning lives only in rendered DOM,
   canvas, or images, agents are guessing. Note what survives: headings,
   main text, links, prices, dates.
2. **Check the gates.** Read robots.txt and any bot rules. Confirm the
   agents you want are allowed, the ones you do not are actually
   blocked, and no rule accidentally locks out your own docs or
   sitemap. A gate nobody tested is a rumour.
3. **Audit discovery.** Sitemap present, current, and listing canonical
   URLs. Structured data that matches the visible page, not a stale
   copy of it. Machine-readable summaries, such as an llms.txt or
   markdown versions of key pages, that say what the site is and where
   the important things live.
4. **Test the answers.** Ask an agent the five questions your visitors
   actually ask and check the citations. Wrong prices, old pages, and
   invented features usually trace back to stale or contradictory
   machine-readable content, not to the model.
5. **Fix at the source.** Prefer server-rendered text, honest metadata,
   and one canonical page per fact over prompt-side workarounds. Every
   fact an agent needs should exist once, in text, at a stable URL.
6. **Re-fetch and prove it.** Repeat the raw fetch and the five
   questions. The audit closes when the agent view and the human view
   finally agree.

## Verification

- Key pages carry their meaning without JavaScript
- Robots rules allow intended agents and protect what they should
- Sitemap, structured data, and summaries match the live pages
- Five real questions answered correctly with correct citations
- No fact lives only in an image, a script, or a stale duplicate page

## Output

A short audit: agent-view findings per page, gate and discovery
problems ranked by impact, the five-question test results, and fixes in
the order to apply them. Quote raw responses sparingly and exactly.

## Guardrails

- Audit only sites you own or are authorised to assess
- Respect the site's own access rules while testing them
- Do not stuff pages with hidden text aimed at agents; that is cloaking
  with extra steps, and it backfires
- Machine-readable does not mean machine-only; humans keep the good page
- Measure again after changes instead of declaring victory
