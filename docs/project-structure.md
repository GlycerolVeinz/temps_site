# Project Structure

This document defines where new code belongs and how the repository should be
reorganised during the TypeScript migration.

The organising principle is feature/domain ownership. Code that changes together
should live together. Shared technical infrastructure remains separate when it
is genuinely shared.

## Target structure

```text
app/
  page.tsx
  band/page.tsx
  music/page.tsx
  music/[slug]/page.tsx
  shows/page.tsx
  streaming/page.tsx
  studio/[[...tool]]/page.tsx
  layout.tsx
  globals.css
  theme.css

components/
  layout/
    Header.tsx
    Footer.tsx
    NavigationMenu.tsx
  features/
    band/
      BandMemberCard.tsx
      BandMembersSection.tsx
    music/
      MusicCard.tsx
      MusicSection.tsx
      TrackList.tsx
    shows/
      ShowCard.tsx
      UpcomingShows.tsx
    platforms/
      PlatformCard.tsx
      PlatformsSection.tsx
  shared/
    Overlay.tsx
    SectionTitle.tsx
  styles/
    globals/
    module/

sanity/
  domains/
    band/
      loaders.ts
      queries.ts
      types.ts
    music/
      loaders.ts
      queries.ts
      types.ts
    shows/
      loaders.ts
      queries.ts
      types.ts
    platforms/
      loaders.ts
      queries.ts
      types.ts
  lib/
    client.ts
    image.ts
  schemaTypes/
    ...
  env.ts
  structure.ts

lib/
  hooks/
    useOrientation.ts
  clipboard.ts
  ids.ts
  routes.ts
  slugify.ts

docs/
  project-structure.md

public/
  ...
```

The exact file names may change during implementation if an existing module
already has a better established name. The ownership rules are more important
than mechanical conformity.

## Directory responsibilities

### `app/`

Owns Next.js route entrypoints and route-level concerns:

- page composition;
- route parameters;
- metadata and viewport exports;
- `loading.tsx`, `error.tsx`, and `not-found.tsx` boundaries;
- route-specific CSS only when it cannot be a component concern.

Pages should compose loaders and components. They should not contain GROQ
strings, Sanity client calls, or complex data transformation logic.

### `components/layout/`

Owns site-wide chrome that appears across multiple routes:

- header;
- footer;
- primary navigation;
- theme toggle when it is a global layout control.

These components must not fetch page-specific Sanity data.

### `components/features/`

Owns UI that belongs to a domain and may be reused across several routes.

Examples:

- music cards, music sections, and track lists belong to `music/`;
- show cards and upcoming-show sections belong to `shows/`;
- band members belong to `band/`;
- streaming platform cards belong to `platforms/`.

Feature components receive typed props. They should not own Sanity queries.

### `components/shared/`

Owns genuinely cross-domain presentation components such as overlays and section
titles. Do not put domain-specific components here merely because they are
reusable.

### `components/styles/`

Owns CSS Modules and shared style modules. Keep a component's style near its
component when doing so matches the existing convention. Do not create a global
style rule for a single feature.

### `sanity/domains/`

Owns Sanity-facing domain logic. Each domain may contain:

- `queries.ts`: GROQ strings and query-specific constants;
- `loaders.ts`: typed functions that execute queries and define cache policy;
- `types.ts`: document and result types used by the loaders and consumers.

Loaders should return consumer-oriented data, not raw documents with every field.
They should expose functions such as `getLatestRelease()` and
`getUpcomingShow()`.

This is the TypeScript equivalent of keeping a repository and its domain model
together. There should not be one global `models/` folder containing unrelated
Sanity documents.

### `sanity/lib/`

Owns shared Sanity infrastructure only:

- configured Sanity client;
- image URL builder;
- shared fetch/cache primitives if still needed.

It must not become a dumping ground for domain queries.

### `sanity/schemaTypes/`

Owns Sanity Studio schema definitions. Schema definitions describe the CMS
editing model; domain result types describe the data the website consumes. They
may be related, but they are not automatically interchangeable.

### `lib/`

Owns framework-independent utilities and hooks that are not specific to one
business domain. A utility belongs here only if it can be understood without a
specific page or feature.

## Import direction

Use this dependency direction:

```text
app routes
  -> feature components
  -> sanity domain loaders
  -> sanity shared infrastructure

feature components
  -> shared components
  -> domain types

sanity domains
  -> sanity/lib

shared utilities
  -> no app route or feature component imports
```

Avoid these dependencies:

- Sanity loaders importing React components.
- Shared components importing a page or route module.
- Feature components importing GROQ queries directly.
- A domain loader importing another domain's page component.
- Global barrel files that hide circular dependencies.

## Type ownership rules

- Define a type beside the module that owns the data contract.
- Export a type when multiple consumers need it.
- Keep component prop types beside the component unless they are shared by a
  whole domain.
- Prefer `unknown` plus validation for untrusted Sanity data over `any`.
- Use nullable fields when the CMS can legitimately omit content.
- Do not duplicate the same document type in multiple feature folders.
- Do not create types for trivial local values that TypeScript can infer.

## Moving an existing file

When relocating a file:

1. Identify all importers with `rg` before moving it.
2. Move the file and its CSS module together when they are component-specific.
3. Update imports in one focused patch.
4. Confirm there are no stale imports or duplicate files.
5. Run lint and build before starting another relocation group.

Example checks:

```bash
rg "components/cards/ShowCard|components/shared/UpcomingShows" .
rg "from ['\"].*queries|from ['\"].*client" app components
yarn lint
yarn build
```

## What not to reorganise

- Do not move `public/` assets into source folders.
- Do not move Next special files out of `app/`.
- Do not rename Sanity schema types only for aesthetic consistency.
- Do not create a `features/` folder for one tiny component.
- Do not split files when the split only creates indirection.

