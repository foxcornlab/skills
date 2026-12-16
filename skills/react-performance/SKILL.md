---
name: react-performance
description: "Profile and fix slow rendering, oversized bundles, and wasteful data fetching in a React app. Use when interactions lag, pages load slowly, or re-renders feel out of control."
license: MIT
metadata:
  author: Vineeth Kumar (foxcornlab)
  version: "1.0.0"
  category: quality
---
# React Performance

## When to use

Use this when typing lags, lists stutter, a page ships far more JavaScript than it needs, or nobody can explain why a component renders fifty times. It covers render cost, state placement, memoisation, bundle size, code splitting, data fetching waterfalls, and image and font loading. Measure first. Most performance folklore makes code worse without making the app faster.

## Inputs

Find how to run the app in production mode, the slow routes or interactions, target devices and networks, and any existing budgets or analytics. Note the React version and framework, because server components, streaming, and compiler features change what the right fix looks like.

## Workflow

1. Reproduce in a production build. Development mode is slower and lies about render counts. Record a browser trace and, where available, a React profiler session for the exact interaction.
2. Rank problems by user impact. Blocker: input delayed or main thread blocked. Serious: slow first load on key routes, waterfalls that serialise data. Moderate: wasteful renders in hot components. Minor: small bundle savings. Work down the list.
3. Fix waterfalls before micro optimising renders. Fetch independent data in parallel, start requests early, preload route data where the framework supports it, and cache with clear invalidation instead of refetching on every mount.
4. Shrink what ships. Analyse the bundle, split heavy routes and rarely used features behind lazy loading, and check for duplicate libraries, oversized date or icon packs, and server only code leaking into the client bundle.
5. Place state as low as it can go. State at the top re-renders the world. Split contexts by how often they change, keep fast changing values out of broad providers, and pass stable callbacks only where a memoised child actually benefits.
6. Memoise with evidence. Use memo, useMemo, and useCallback where profiling shows expensive work or broken memo boundaries, not by default everywhere. Every memo has a cost and a maintenance burden.
7. Tame long lists. Virtualise when rendering hundreds of rows, keep row components light, use stable keys, and avoid inline objects that defeat memoisation in hot paths.
8. Move work off the critical path. Defer non urgent updates with transitions where appropriate, debounce expensive filtering, and push heavy computation to a worker only when traces justify the complexity.
9. Check images, fonts, and third party scripts on the same routes. They often cost more than React does. Set image sizes, preload the critical font, and load analytics and widgets late.
10. Re-profile the same interaction and compare numbers under identical conditions.

## Verification

Report before and after for the same route and interaction: load timing, bundle size for the route, render counts or profiler duration, and input responsiveness where you can measure it. Run the existing test suite and a quick manual pass so a performance fix does not quietly break behaviour. Test on throttled CPU or a real mid range device if available, and label simulated results as simulated.

## Output

List findings by severity with evidence, the change made, and the measured delta. Separate wins you proved from changes that are merely tidier. Name remaining costs, what fixing them would involve, and any tradeoffs in complexity or freshness of data.

## Guardrails

Do not memoise everything on instinct. Do not rewrite state management for a problem profiling has not shown. Do not trade correctness, such as stale data or missing updates, for speed without flagging it. Do not report development mode numbers as user experience. If the bottleneck is the backend or network, say so and stop polishing the client.
