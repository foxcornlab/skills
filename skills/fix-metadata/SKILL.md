---
name: fix-metadata
description: "Audit and repair page titles, descriptions, social cards, canonicals, and structured data. Use when pages share badly, index wrongly, or ship with missing or duplicate metadata."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: quality
---
# Fix Metadata

## When to use

Use this when shared links show the wrong title or image, search results look duplicated or truncated, a new section launches without social cards, or a site migration risks losing indexing. It covers titles, meta descriptions, canonical URLs, robots directives, Open Graph and Twitter card tags, icons, feeds, sitemaps, and structured data. It is about correctness and clarity, not keyword stuffing.

## Inputs

Gather the list of routes or page types in scope, the production base URL, how metadata is generated in the codebase (framework metadata API, templates, or a CMS), brand name rules, default share image, and any pages that must stay out of search. If the base URL is unclear, ask. Guessing it creates broken canonicals everywhere.

## Workflow

1. Inventory what each page type actually emits. Fetch rendered HTML, not just source templates, because client side tags and framework defaults often differ from what authors expect. Record title, description, canonical, robots, social tags, and structured data per page type.
2. Rank problems by harm. Blocker: wrong canonical, accidental noindex, or production pages pointing at staging. Serious: missing or duplicate titles and descriptions on important pages, broken share images. Moderate: weak copy, missing icons, stale structured data. Minor: ordering and formatting.
3. Fix titles first. Each page gets a unique, plain title that names the page, then the brand where it helps. Keep the important words early. Avoid repeating the same title across list, detail, and search pages.
4. Write descriptions as honest summaries a person would click. One or two sentences, specific to the page, no keyword lists, no promises the page does not keep. Generate them from real page content where the pattern allows, with a safe fallback.
5. Set canonicals deliberately. One canonical per page, absolute URL, matching the preferred host, protocol, and slash style. Paginated, filtered, and parameterised variants need an explicit decision, not an accident.
6. Repair social cards. Set type, title, description, URL, and an image that exists, loads fast, and has the right dimensions. Check that the image URL is absolute and publicly reachable without login.
7. Check robots directives, sitemap entries, and structured data together. A page in the sitemap should not be noindexed. Structured data must match visible content, use valid types, and never invent ratings, prices, or dates.
8. Add icons and manifest basics if missing, and make sure error pages and private pages carry sensible titles without leaking details.
9. Put defaults in one shared place and per page overrides where content differs, so the next page inherits correct behaviour.

## Verification

Re-fetch rendered HTML for each page type and diff against the inventory. Validate structured data with a parser or validator and fix every error, not just warnings you dislike. Preview at least one share card per page type. Confirm no staging host, localhost, or placeholder text remains in production tags. Check a 404 and a private route as well as the happy path.

## Output

Report per page type: what was wrong, what it emits now, and the evidence you fetched. List blockers fixed first, then the rest by severity. Note any copy decisions that need owner approval, and any pages intentionally excluded from indexing with the reason.

## Guardrails

Do not invent facts for structured data. Do not canonicalise distinct pages to the homepage to tidy up. Do not add tracking parameters to canonical or share URLs. Do not promise ranking changes. If content is thin or duplicated, say metadata cannot fix that and name the content problem.
