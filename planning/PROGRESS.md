# Website Modernisation Planning

Status: discovery and decision-making

This document records the discussion, decisions, assumptions, and open questions
for the Temporary Friends website changes. It should be updated as decisions are
made, before implementation begins.

## Goals

- Move the project from npm to Yarn Berry.
- Upgrade dependencies and reduce exposure to known vulnerabilities.
- Introduce dedicated Sanity data loaders/repositories.
- Improve perceived and actual website loading performance.
- Replace the current colour system with a three-colour theme.
- Create a new landing experience for the album `Fighting the Windmills`.

## Current project facts

- The project is a Next.js App Router application with embedded Sanity Studio.
- Sanity queries are currently declared close to pages and call
  `sanity/lib/fetchData.js` directly.
- `fetchSanityData()` always passes `{ cache: 'no-store' }`.
- The home page performs separate queries for the latest release and next show.
- The current home page uses static background images from `public/`.
- `app/theme.css` already centralises colour variables, but uses a larger
  generated palette rather than three source colours.
- The dependency manifest currently has `package-lock.json` and no Yarn files.
- The manifest contains `next@16.5.0` and `eslint-config-next@15.5.12`, which need
  compatibility review during the upgrade.
- The previous committed manifest used `next@15.5.12`, matching
  `eslint-config-next@15.5.12`; the current Next 16 change was made after that.
- `ideas/field/Temporary Friends.html` contains a windmill-navigation landing
  prototype and its own colour tokens.
- `ideas/cutout/windmillCutout.html` and `ideas/cutout/rotor.js` are currently
  empty.
- There is no automated test suite or coverage requirement in the repository
  guidelines.
- The working tree was clean before this planning file was added.

## Existing architecture relevant to the work

- `app/` contains routes, layouts, metadata, and the Sanity Studio route.
- `components/` contains reusable layout, shared, card, and CSS-module UI.
- `sanity/lib/` contains the Sanity client, image builder, environment helpers,
  and the current generic fetch helper.
- `sanity/schemaTypes/` defines shows, discs, platforms, social links, and band
  members.
- `app/page.jsx` is the primary landing page and currently owns two GROQ queries.

## Proposed work sequence

This is a proposal, not an implementation commitment.

1. Confirm product, deployment, and compatibility requirements.
2. Establish a baseline with dependency audit, lint, build, and a performance
   measurement of the current landing page.
3. Migrate package management to Yarn Berry and document the chosen Yarn version.
4. Upgrade dependencies in a controlled pass, resolving framework and lint
   compatibility together.
5. Introduce TypeScript incrementally, starting with shared types and utilities
   before converting loader and route code.
6. Design and implement Sanity loaders with explicit query ownership and cache
   policy.
7. Measure the data-loading changes and tune image, rendering, and caching
   behaviour.
8. Replace the colour tokens with a small semantic theme built from the agreed
   three source colours.
9. Turn the selected `Fighting the Windmills` concept into the new landing page.
10. Validate responsive, accessibility, reduced-motion, metadata, lint, build,
   and production-start behaviour.

## Initial recommendations

- Use Yarn Berry with the `node_modules` linker, a repository-pinned Yarn version,
  and zero-install disabled unless deployment requirements say otherwise.
- Treat dependency upgrades as a compatibility exercise, not only a lockfile
  refresh. Keep the framework, React, eslint, and Sanity packages aligned.
- Use server-side loader modules with narrowly named functions, for example
  `getLatestRelease()` and `getUpcomingShows()`, rather than classes by default.
  Classes can be introduced if loaders need injected clients, policies, or test
  doubles.
- Replace unconditional `no-store` fetching with an explicit freshness policy.
  Public Sanity content is a good candidate for timed revalidation, with on-demand
  invalidation considered if publishing needs near-instant updates.
- Keep semantic colour variables such as `--bg-primary`, `--text-primary`, and
  `--accent` separate from the three source colour values. This makes the theme
  change safer than replacing colour literals throughout components.
- Treat the windmill prototype as a design reference, then rebuild it as native
  React and CSS/SVG components so it remains accessible, responsive, and maintainable.

## Yarn Berry options

Yarn Berry is Yarn 2 or newer. The important choice is how dependencies are made
available to Node and tools such as Next, ESLint, and Sanity Studio.

### `node_modules` linker

- Yarn installs a normal `node_modules/` directory.
- Most packages, IDEs, hosting platforms, and debugging tools work as expected.
- Yarn still provides Berry’s lockfile, workspace features, and dependency checks.
- This is the recommended migration path for this project because it minimises
  runtime and deployment surprises.

### Plug'n'Play (PnP)

- Yarn does not create `node_modules/`.
- Dependencies are resolved through Yarn’s generated loader files.
- Installs can be faster and undeclared dependencies are caught more strictly.
- Some packages, IDE integrations, scripts, and hosting setups need extra
  configuration or may not work cleanly.

### Zero-install

- The repository commits Yarn’s cache and generated installation metadata.
- A clone can often run without installing dependencies again.
- Git history and checkout size increase, and the cache must be maintained.
- It is independent of the linker choice and is not currently recommended here.

## Decisions made

No product or implementation decisions have been finalised yet. The
recommendations above are provisional and require confirmation during grilling.

## Open decisions and risks

- Which Yarn Berry release and install mode should CI and deployment use?
- What does “latest” mean for dependencies: latest stable releases, or the latest
  versions compatible with the current Node and hosting environment?
- Which performance symptoms matter most: server response time, first render,
  image load, client JavaScript, or Sanity freshness?
- Should loaders be functions or classes, and should they be shared by metadata,
  static params, pages, and API routes if those are added later?
- How quickly must newly published Sanity content appear on the website?
- Are the three colours fixed brand values, or should the system support changing
  them from configuration later?
- Which sections should the new landing page expose through windmill navigation?
- Which existing navigation, homepage highlights, metadata, and assets should be
  retained, replaced, or moved?
- What are the required mobile, accessibility, browser, and reduced-motion
  behaviours for the interactive landing page?

## Discussion log

### 2026-12-06 — Initial repository inspection

- Confirmed the repository structure and current package manager state.
- Confirmed existing graph data was available and used it for architecture context.
- Inspected the current Sanity fetch path, theme tokens, home page, and landing
  prototypes.
- Added this planning document before implementation work.

### 2026-12-06 — Product direction confirmed

- Upgrade to the latest stable package releases, including major versions, where
  compatibility can be resolved.
- Do not retain Next 15 just because it was the previous committed version.
- Prefer Yarn Berry with `node_modules`; PnP and zero-install need no adoption
  unless deployment constraints later justify them.
- Cache Sanity-backed data for up to one hour, with a mechanism to detect or
  invalidate changes considered during implementation.
- Move all GROQ queries out of `page.jsx` files into dedicated loader functions.
- Prioritise skeleton-first rendering for every page that depends on Sanity data.
- Use one central theme with three editable source colours.
- Add a dark/bright theme toggle that defaults to the system preference.
- Replace the current homepage with the new album landing experience.
- Use all existing subpages as landing-page destinations, rather than assuming a
  fixed four-section windmill navigation.
- Treat the existing prototypes as inspiration. The `ideas/cutout` direction is
  preferred for motion and cleanliness, but the blade design should remain open
  until the friend-provided SVG is available.
- `Fighting the Windmills` is not currently present in Sanity and is a visual
  direction for the new landing, not content that must be displayed immediately.
- The landing should continue presenting the latest Sanity release, as the
  current homepage does.
- Deliver the work in small phases, starting with data architecture and moving
  toward the visual landing experience.

## Current decisions

- **Package upgrades:** latest stable, including major releases.
- **Previous Next version:** useful as compatibility history only; Next 15 is not
  a target unless the upgrade investigation finds a concrete blocker.
- **Yarn mode:** Berry with the `node_modules` linker; no zero-install by default.
- **Sanity cache target:** up to one hour for public content.
- **Data access:** dedicated loader functions own Sanity queries; pages consume
  loader results.
- **Loading UX:** skeleton outlines should render before Sanity-backed content.
- **Theme:** three editable source colours plus semantic derived variables. Bright
  mode may switch the background to the primary colour and adjust contrast.
- **Theme preference:** follow the system preference without cookies or local
  storage. A manual toggle changes the current session only.
- **Homepage:** the album landing becomes the primary homepage experience.
- **Landing references:** the cutout concept is the stronger reference, while the
  final blade/SVG design remains open.
- **Delivery:** incremental phases, data first and visual work later.
- **Landing navigation:** destinations are `Shows`, `Music`, `Streaming`, and
  `Band`, in that order. `Home` is not a destination because the landing itself
  is the homepage.
- **Release content:** use the latest release from Sanity, as the current site
  does. Do not add a separate local album configuration for `Fighting the Windmills`.
- **Landing SVG:** use a temporary SVG abstraction until the final SVG is provided.
- **Performance validation:** measure the current baseline and compare it after
  each major phase.
- **Loader scope:** cover all existing Sanity query use cases.
- **Theme control:** provide a light/dark toggle, initially using the system
  preference, without cookies or local storage.
- **TypeScript migration:** add TypeScript incrementally before implementing
  loaders; avoid a risky all-at-once rewrite.
- **File organisation:** use domain-oriented folders. Keep related types,
  loaders, queries, and feature UI close to the domain while keeping routes and
  shared infrastructure separate. See `docs/project-structure.md`.
- **Landing content:** expose a compact latest-release item linking to `Music`
  and a compact show item linking to `Shows` from the blade experience.
- **Show content:** use the nearest upcoming show. If none exists, show an empty
  state such as `Sorry, no upcoming shows planned` with the `Shows` link still
  available.
- **Landing density:** keep both items together if they fit responsively; split
  them into separate sections or interactions if the layout becomes crowded.

## Grilling rounds

Questions and answers will be added here after each round. Each answer should
include the decision, rationale, and any consequence for implementation.

