# Gemini Execution Plan

This file is the execution contract for Gemini CLI and its sub-agents.

The goal is to modernise the Temporary Friends website in small, reviewable
groups. Gemini must not continue to the next group until the user replies with
`ok`.

## Operating rules

- Work only inside the repository root.
- Read `AGENTS.md` and this file before starting any group.
- Do not commit, push, publish, or delete user work.
- Do not overwrite unrelated changes.
- Prefer existing dependencies and project conventions.
- Use `apply_patch` or an equivalent safe patch mechanism for edits.
- Do not run `npm install`, `npm update`, or `npm audit fix` after Yarn migration.
- Do not upgrade packages by blindly rewriting the lockfile.
- Do not start a later group before the user explicitly replies `ok`.
- If a task discovers a decision that is not covered here, stop and ask the user.
- If a command fails, record the command, error, likely cause, and next action.
- Keep this file updated after every subtask and group.

## Checkbox protocol

Use exactly these states:

- `[ ]` not started
- `[~]` currently in progress
- `[x]` finished and validated
- `[!]` blocked or needs user input; add an explanation below the task

When a sub-agent starts, mark its task `[~]`. Mark it `[x]` only after its
output has been reviewed and its focused validation has passed. A group is
finished only when all required tasks are `[x]` or an explicit blocker is
documented.

## Sub-agent coordination

- Before launching sub-agents, divide work by file ownership.
- Parallel sub-agents must not edit the same file.
- Read-only investigation tasks may run in parallel with implementation tasks.
- One coordinator must review and integrate all sub-agent results.
- A sub-agent must report:
  - files inspected or changed;
  - decisions made;
  - commands run and results;
  - risks or unresolved questions.
- Do not ask multiple sub-agents to independently modify shared manifests,
  lockfiles, global CSS, or the same route component.

## Global acceptance criteria

- `yarn lint` passes.
- `yarn build` passes.
- `yarn start` serves the production build successfully.
- No secrets or `.env` files are added to Git.
- Existing routes continue to render unless an intentional change is recorded.
- Sanity queries are not declared inside `app/**/page.jsx` files.
- Sanity-backed routes provide useful skeleton UI while data is pending.
- Public Sanity data uses an explicit cache policy, not accidental defaults.
- The site supports system-preferred light/dark mode and a session-only toggle.
- The landing remains usable with keyboard navigation, reduced motion, and no
  final external SVG asset.

## Required pause behaviour

At the end of every group, Gemini must:

1. Stop all sub-agents.
2. Run the group validation commands.
3. Update the checkboxes and the group report.
4. Summarise changed files, risks, and validation results.
5. Wait for the user to reply `ok`.

Do not begin the next group in the same turn.

---

## Group 0 — Baseline and technical inventory

**Purpose:** establish facts before changing package management, data fetching,
or UI architecture.

**Parallel-safe sub-agent tasks:**

- [ ] **0.1 Dependency and runtime inventory**
  - Inspect `package.json`, `package-lock.json`, `.nvmrc`, CI files, hosting
    configuration, and documentation.
  - Determine the actual Node.js version expected by local and production
    environments.
  - Run a read-only vulnerability audit if the available tooling supports it.
  - Record direct dependencies, peer dependencies, and known version conflicts.
  - Pay special attention to `next`, `react`, `eslint`,
    `eslint-config-next`, `sanity`, and `next-sanity`.

- [ ] **0.2 Sanity query inventory**
  - Find every `fetchSanityData`, `client.fetch`, GROQ query, metadata query,
    and `generateStaticParams` data path.
  - Map each query to its route, returned fields, freshness needs, and image use.
  - Identify duplicate queries and opportunities to use one loader result.
  - Do not modify application files.

- [ ] **0.3 Performance baseline**
  - Build and serve the current application using the existing package manager.
  - Capture build duration, route output, Sanity request count if observable,
    homepage response timing, and client bundle information.
  - Run Lighthouse or an equivalent local measurement if available.
  - Record limitations when Sanity credentials or a browser are unavailable.

- [ ] **0.4 UI and theme inventory**
  - Trace `app/theme.css`, `app/globals.css`, CSS modules, inline colours,
    metadata theme colours, and manifest colours.
  - Identify all layout components and all pages that need skeleton states.
  - Inspect `ideas/field/Temporary Friends.html` and the empty cutout files.
  - Do not modify application files.

**Coordinator tasks:**

- [ ] 0.5 Consolidate reports without duplicating investigation.
- [ ] 0.6 Add baseline measurements and confirmed file ownership to this plan.
- [ ] 0.7 Decide whether any missing environment information requires the user.

**Validation:**

```bash
git status --short
node --version
git log -3 --oneline
```

**Group report:**

- Status: not started
- Findings:
- Validation:
- User questions:

**STOP. Await `ok`.**

---

## Group 1 — Yarn Berry migration and dependency upgrade

**Depends on:** Group 0 and confirmed Node/deployment constraints.

**Purpose:** make Yarn Berry the only package manager, then upgrade to the latest
stable compatible package releases, including major versions.

**Parallel-safe investigation tasks:**

- [ ] **1.1 Compatibility research**
  - Check current stable releases and peer-dependency requirements using
    authoritative package metadata or documentation.
  - Verify compatibility among Next, React, React DOM, eslint, and
    `eslint-config-next`.
  - Verify Sanity package compatibility with the chosen Next version.
  - Do not edit manifests or lockfiles.

- [ ] **1.2 Deployment compatibility review**
  - Inspect deployment scripts/configuration and confirm Yarn Berry support.
  - Confirm the required `packageManager` field and Corepack behaviour.
  - Recommend the exact Yarn version to pin.
  - Do not edit manifests or lockfiles.

**Coordinator implementation tasks:**

- [ ] **1.3 Configure Yarn Berry**
  - Add the pinned `packageManager` field to `package.json`.
  - Add `.yarnrc.yml` with `nodeLinker: node-modules`.
  - Generate the Yarn lockfile using the chosen Yarn version.
  - Do not enable PnP or zero-install.

- [ ] **1.4 Upgrade dependencies**
  - Update direct dependencies and dev dependencies together where their peer
    ranges require it.
  - Keep unrelated scripts and application code unchanged.
  - Resolve all install, lint, and build compatibility errors.

- [ ] **1.5 Remove npm package-manager artefacts**
  - Remove `package-lock.json` only after the Yarn install succeeds and the
    repository confirms Yarn is the intended package manager.
  - Check `.gitignore` and documentation for stale npm instructions.

- [ ] **1.6 Security and reproducibility check**
  - Run the Yarn vulnerability audit available for the selected Yarn version.
  - Review advisories instead of applying automatic fixes blindly.
  - Confirm the lockfile is deterministic by reinstalling or using the CI mode.

**Validation:**

```bash
yarn --version
yarn install --immutable
yarn lint
yarn build
```

**Group report:**

- Status: not started
- Changed files:
- Dependency upgrade notes:
- Security findings:
- Validation:
- User questions:

**STOP. Await `ok`.**

---

## Group 2 — TypeScript foundation and incremental migration

**Depends on:** Group 1.

**Purpose:** introduce TypeScript before loader implementation so loader return
shapes, Sanity documents, and component props are typed from the beginning.

This is an incremental migration, not a simultaneous rewrite. Preserve runtime
behaviour while converting files. Use strict checking where practical, but do
not hide unknown Sanity data behind `any`; use `unknown`, nullable types, and
small type guards where runtime validation is needed.

**Parallel-safe sub-agent tasks:**

- [ ] **2.1 TypeScript configuration review**
  - Inspect `jsconfig.json`, aliases, Next configuration, ESLint configuration,
    and the existing TypeScript version.
  - Propose `tsconfig.json` settings compatible with Next App Router and the
    current source tree.
  - Do not edit files.

- [ ] **2.2 Runtime shape inventory**
  - Inspect Sanity schemas and current query consumers.
  - Document nullable fields, arrays, image references, slugs, dates, and
    optional links that need types.
  - Do not edit files.

- [ ] **2.3 Migration boundary proposal**
  - Propose a file conversion order that avoids editing the same files in
    parallel.
  - Prefer shared types and utilities before route components.
  - Do not edit files.

**Coordinator implementation tasks:**

- [ ] **2.4 Add TypeScript configuration**
  - Add `tsconfig.json` with the existing `@/*` alias and Next-compatible
    compiler settings.
  - Keep `allowJs` enabled temporarily if needed during migration.
  - Do not remove `jsconfig.json` until the alias and editor behaviour are
    verified after migration.

- [ ] **2.5 Convert shared utilities and types**
  - Convert `lib/`, Sanity environment/client/image utilities, and shared data
    shape declarations to `.ts` where practical.
  - Type environment variables, route helpers, image builders, and utility return
    values.

- [ ] **2.6 Convert Sanity schema/configuration files**
  - Convert schema definitions and Sanity configuration only where the current
    Sanity APIs provide useful types.
  - Preserve schema runtime behaviour and Studio structure.

- [ ] **2.7 Convert reusable components**
  - Convert cards, shared sections, layout components, and hooks to `.tsx`/`.ts`.
  - Add explicit props for existing component contracts.
  - Keep CSS Module imports and rendered markup stable.

- [ ] **2.8 Convert route files**
  - Convert pages, metadata routes, `layout`, and dynamic route parameters.
  - Type `params`, metadata generation, and nullable loader inputs without
    changing query ownership yet.

- [ ] **2.9 Remove temporary JavaScript compatibility**
  - Enable the agreed strictness level after all converted files pass.
  - Remove `allowJs` and `jsconfig.json` only if no JavaScript source requires
    them and the project still resolves aliases correctly.

- [ ] **2.10 Reorganise files by domain ownership**
  - Follow `docs/project-structure.md`.
  - Move domain UI into `components/features/<domain>/` where that improves
    ownership clarity.
  - Move Sanity query-related types and future loaders into
    `sanity/domains/<domain>/`.
  - Keep route entrypoints in `app/` and shared infrastructure in `lib/` or
    `sanity/lib/`.
  - Search all importers before each move and remove stale duplicate files.
  - Do not combine this with loader implementation; establish the structure
    first, then let Group 3 add loader logic into it.

**Validation:**

```bash
yarn lint
yarn build
npx tsc --noEmit
```

If the repository uses a locally installed TypeScript binary, prefer `yarn tsc
--noEmit` instead of `npx`. Record any intentionally retained JavaScript files.

**Group report:**

- Status: not started
- TypeScript configuration:
- Converted files:
- Remaining JavaScript files:
- Validation:
- User questions:

**STOP. Await `ok`.**

---

## Group 3 — Sanity loaders and explicit caching

**Depends on:** Group 2.

**Purpose:** move query ownership out of route components and make freshness
behaviour explicit.

**Parallel-safe sub-agent tasks:**

- [ ] **3.1 Loader API design**
  - Propose naming, return shapes, error behaviour, and cache policy for loaders.
  - Prefer small functions such as `getLatestRelease()` and
    `getUpcomingShows()` over a generic repository framework.
  - Preserve the existing Sanity client and image builder unless a concrete
    upgrade requires changes.
  - Do not edit files.

- [ ] **3.2 Route-to-loader mapping**
  - Map every current query to a loader module and route consumer.
  - Include page metadata and static parameter generation.
  - Identify whether any query can be reused without changing its returned data.
  - Do not edit files.

**Coordinator implementation tasks:**

- [ ] **3.3 Create loader modules**
  - Place loaders in a consistent location, preferably `sanity/loaders/` or
    `sanity/lib/loaders/` after checking local conventions.
  - Keep GROQ strings and query parameters inside loader modules.
  - Return only fields required by consumers.
  - Use stable function names and JSDoc where return shapes are non-obvious.

- [ ] **3.4 Replace direct query usage**
  - Update all pages, metadata functions, and static parameter functions to call
    loaders instead of importing the generic fetch helper or declaring GROQ.
  - Ensure no query remains in `app/**/page.jsx` or related route files.

- [ ] **3.5 Implement one-hour freshness**
  - Use Next-supported revalidation or equivalent explicit cache options.
  - Avoid unconditional `cache: 'no-store'` for public Sanity content.
  - Document that hourly revalidation checks on a later request, not continuously.
  - Preserve a path for future Sanity webhook invalidation.

- [ ] **3.6 Preserve error and empty states**
  - Keep missing-release behaviour safe.
  - Keep the nearest-upcoming-show query and show the empty state
    `Sorry, no upcoming shows planned` when no result exists.

**Validation:**

```bash
yarn lint
yarn build
rg "fetchSanityData|client\.fetch|\*\[_type" app
```

The final search should show no route-owned Sanity queries. Any intentional
exception must be documented in the group report.

**Group report:**

- Status: not started
- Loader modules:
- Cache policy:
- Routes migrated:
- Validation:
- User questions:

**STOP. Await `ok`.**

---

## Group 4 — Skeleton-first loading UX

**Depends on:** Group 3.

**Purpose:** show stable page outlines while Sanity-backed content resolves.

**Parallel-safe sub-agent tasks:**

- [ ] **4.1 Loading-state inventory**
  - List every Sanity-backed route and section.
  - Define the minimum useful skeleton shape for each section.
  - Do not edit files.

- [ ] **4.2 Accessibility and motion review**
  - Define loading semantics, focus behaviour, reduced-motion behaviour, and
    colour contrast requirements.
  - Do not edit files.

**Coordinator implementation tasks:**

- [ ] **4.3 Add route and section loading boundaries**
  - Use App Router `loading.jsx` files where route-level fallback is appropriate.
  - Use React Suspense boundaries for independent homepage sections.
  - Keep the latest release and upcoming show capable of resolving independently.

- [ ] **4.4 Build reusable skeleton styles**
  - Follow existing CSS Module conventions.
  - Match final layout dimensions closely to reduce layout shift.
  - Respect `prefers-reduced-motion`.

- [ ] **4.5 Add the upcoming-show empty state**
  - Render the planned message without treating it as a loading state.
  - Keep the `Shows` navigation link available.

**Validation:**

```bash
yarn lint
yarn build
```

Manually check slow-network behaviour, keyboard navigation, reduced motion, and
the no-upcoming-show case.

**Group report:**

- Status: not started
- Routes/sections covered:
- Validation:
- Remaining visual issues:

**STOP. Await `ok`.**

---

## Group 5 — Theme system and system-preferred light/dark mode

**Depends on:** Group 4.

**Purpose:** replace the large palette with three source colours and semantic
variables, then add a session-only light/dark toggle.

**Fixed source colours:**

- Background: `#181825`
- Primary: `#BE9971`
- Accent: `#BE9971`

The apparent duplicate primary/accent value must remain explicit until a design
decision changes it.

**Parallel-safe sub-agent tasks:**

- [ ] **5.1 Colour-token migration inventory**
  - Find all direct colour literals and existing theme variable consumers.
  - Propose semantic mappings without editing files.

- [ ] **5.2 Theme interaction design**
  - Define system preference detection, light/dark CSS strategy, no-storage
    behaviour, hydration safety, and reduced-motion behaviour.
  - Do not edit files.

**Coordinator implementation tasks:**

- [ ] **5.3 Replace theme tokens**
  - Keep three editable source variables at the top of the theme.
  - Derive semantic variables for backgrounds, text, borders, links, focus, and
    surfaces.
  - Update metadata and manifest theme colours where appropriate.

- [ ] **5.4 Implement system preference and toggle**
  - Use `prefers-color-scheme` as the initial preference.
  - Add a client-side light/dark toggle with no cookies and no local storage.
  - Avoid hydration mismatch and avoid a blocking theme script unless necessary.
  - Ensure the toggle is keyboard accessible and labelled.

- [ ] **5.5 Audit contrast and component coverage**
  - Check navigation, cards, links, focus rings, skeletons, overlays, and images.
  - Record any contrast exceptions requiring design input.

**Validation:**

```bash
yarn lint
yarn build
```

Manually check system light/dark preference, toggle behaviour, keyboard use,
refresh behaviour, reduced motion, and mobile layouts.

**Group report:**

- Status: not started
- Source variables:
- Semantic mappings:
- Validation:
- Contrast issues:
- User questions:

**STOP. Await `ok`.**

---

## Group 6 — New interactive landing page

**Depends on:** Groups 3–5 and the baseline from Group 0.

**Purpose:** replace the current homepage with a clean windmill-inspired landing
that uses temporary SVG artwork and existing Sanity content.

**Landing requirements:**

- The landing is the homepage; do not add a `Home` destination.
- Navigation destinations appear in this order: `Shows`, `Music`, `Streaming`,
  `Band`.
- The visual direction should favour the clean movement and arrow interaction
  from `ideas/cutout`, not copy the existing blade prototype literally.
- Use a temporary SVG abstraction until the final friend-provided SVG exists.
- Show the nearest upcoming show, or `Sorry, no upcoming shows planned`.
- Show the latest release from Sanity.
- Link the show item to `Shows` and the release item to `Music`.
- Keep the show and release together if they fit; split them if responsive
  density becomes excessive.

**Parallel-safe sub-agent tasks:**

- [ ] **6.1 Interaction specification**
  - Define keyboard controls, pointer/touch controls, selected state, focus
    state, reduced-motion fallback, and small-screen behaviour.
  - Do not edit files.

- [ ] **6.2 SVG abstraction**
  - Build a self-contained temporary SVG component or asset with replaceable
    geometry and accessible labels.
  - Avoid coupling geometry to Sanity data.

- [ ] **6.3 Content panel design**
  - Design the compact show/release content states using existing loader return
    shapes and CSS Module conventions.
  - Avoid editing the shared layout files.

- [ ] **6.4 Responsive layout design**
  - Define desktop, tablet, and mobile composition.
  - Account for navigation, content density, safe areas, and image loading.
  - Do not edit shared theme files.

**Coordinator implementation tasks:**

- [ ] **6.5 Integrate homepage structure**
  - Replace the current hero structure in `app/page.jsx` without moving query
    ownership back into the route.
  - Compose loaders, Suspense boundaries, navigation, SVG, show, and release.

- [ ] **6.6 Implement interaction and responsive behaviour**
  - Ensure every destination is reachable without pointer input.
  - Provide a useful static layout when JavaScript is unavailable or motion is
    reduced.
  - Do not rely on the final external SVG being available.

- [ ] **6.7 Update metadata and image behaviour**
  - Keep the existing official-site metadata unless content changes are required.
  - Update Open Graph assets only when a suitable asset exists.
  - Optimise Sanity and local images without lowering meaningful quality.

**Validation:**

```bash
yarn lint
yarn build
yarn start
```

Manually check all destinations, no-show state, missing-release state, keyboard
navigation, touch interaction, system themes, reduced motion, and responsive
layouts.

**Group report:**

- Status: not started
- Components/files:
- Interaction model:
- Validation:
- Accessibility issues:
- User questions:

**STOP. Await `ok`.**

---

## Group 7 — Final performance, security, and regression validation

**Depends on:** Group 6.

**Purpose:** compare the completed application with Group 0 and close regressions.

**Parallel-safe sub-agent tasks:**

- [ ] **7.1 Performance comparison**
  - Repeat the Group 0 measurements under the same conditions.
  - Compare server response, Sanity requests, LCP, CLS, bundle size, and build
    output.

- [ ] **7.2 Accessibility and responsive audit**
  - Check keyboard use, focus visibility, contrast, reduced motion, mobile
    layouts, and empty/loading/error states.

- [ ] **7.3 Dependency and repository audit**
  - Confirm Yarn is the documented package manager.
  - Check lockfile consistency, accidental secrets, stale npm references, and
    unresolved vulnerability findings.

**Coordinator tasks:**

- [ ] **7.4 Fix validated regressions only**
- [ ] **7.5 Run the complete validation suite**
- [ ] **7.6 Update `PROGRESS.md` with final decisions and measurements**
- [ ] **7.7 Update this plan with final task states and known follow-ups**

**Validation:**

```bash
yarn install --immutable
yarn lint
yarn build
yarn start
git status --short
```

**Group report:**

- Status: not started
- Before/after measurements:
- Security status:
- Regression status:
- Follow-up work:

**STOP. Await `ok`.**

---

## Decision log

- Yarn Berry uses the `node_modules` linker.
- Dependency upgrades may include major versions and should target latest stable
  releases after compatibility review.
- Public Sanity data may be cached for up to one hour.
- Sanity queries belong in dedicated loader functions, not route files.
- Sanity-backed sections should use skeleton-first rendering.
- Theme source colours are background `#181825`, primary `#BE9971`, and accent
  `#BE9971`.
- Light/dark mode follows the system initially; the toggle uses no cookies or
  local storage.
- The homepage becomes the new interactive landing experience.
- Navigation order is Shows, Music, Streaming, Band.
- The landing uses the nearest upcoming show, with an explicit no-show message,
  and the latest Sanity release.
- The temporary landing SVG should take inspiration from the clean cutout motion;
  the final friend-provided SVG can replace it later.
- Work proceeds in groups, from data/package foundations toward visual work.
- TypeScript migration includes a domain-oriented file restructure before loader
  implementation; see `docs/project-structure.md`.

