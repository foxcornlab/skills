---
name: component-lab
description: "Prototype and compare UI component variants in isolation before committing to one. Use when a team is choosing between component designs or needs to prove a component handles every state."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: design
---
# Component Lab

## When to use
Use this when a single component carries real weight: a pricing card, a data table row, a checkout form, a navigation pattern, or anything reused across the product. The lab isolates the component so variants can be compared fairly and edge cases can be forced on demand, instead of arguing from one happy path screenshot in a full page.

## Inputs
Define the component job in one sentence, where it will appear, the data it receives, and the actions it supports. Collect the design tokens, the framework or prototype tool in use, and any accessibility requirements. Agree the decision criteria before building variants, such as clarity, density, build cost, or conversion, so the winner is chosen against something.

## Workflow
1. Build a small lab page or frame with controls for variant, viewport width, theme, and data set. Keep the lab separate from production code or clearly marked as a prototype.
2. Create two to four genuine variants, not one design in four colors. Vary structure, density, or interaction model. Label each variant with the idea it tests.
3. Wire every state into the lab: default, hover, focus, active, disabled, loading, empty, error, and success where relevant. Add toggles for long text, missing data, large numbers, and right to left layout if the product needs it.
4. Feed the lab realistic data, including the awkward cases: a name that wraps to three lines, a price with many digits, an image that fails to load. Perfect sample data hides the failures that matter.
5. Compare variants against the agreed criteria in a short scorecard. Note build and maintenance cost honestly; the prettiest variant that needs a new dependency may lose for good reason.
6. Record the decision and the losing variants with reasons, so the choice is not relitigated next quarter.

## Verification
Keyboard through each variant and confirm focus order and visible focus. Check contrast in every state, not only default. Resize the lab to the narrowest supported width and confirm nothing overlaps or clips. If the component will be coded, have a developer estimate the winning variant before the decision is final.

## Output
Deliver the lab, the variant set with labels, the state matrix, the scorecard, and a decision note naming the chosen variant and what to build. Include the edge case data sets so the production build can be tested against the same cases.

## Guardrails
Do not let the lab become a shadow product that ships by accident. Do not compare variants with different content and call it a fair test. Do not copy a third party component's distinctive design or code; build variants from your own tokens and patterns. If no variant passes the criteria, say so and iterate rather than crowning the least bad option.
