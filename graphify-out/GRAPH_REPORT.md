# Graph Report - temps_site  (2026-12-06)

## Corpus Check
- Corpus is ~11,933 words - fits in a single context window. You may not need a graph.

## Summary
- 210 nodes · 385 edges · 26 communities (11 shown, 15 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- ESLint Config
- Band & Music Pages
- App Layout & Fonts
- Shows Page & Components
- Sanity Studio Tool
- UI Components & Hooks
- Web Manifest
- Sanity Schema & Config
- Streaming Page & Cards
- JS/TS Config
- Ideas & Concepts
- Next.js Config
- PostCSS Config
- Agents Config
- Sanity Agents
- Landscape Background
- Portrait Background
- Logo SVG
- Apple Touch Icon
- Favicon 16x16
- Favicon 32x32
- Icon 192
- Icon 512
- OG Image

## God Nodes (most connected - your core abstractions)
1. `react` - 18 edges
2. `fetchSanityData()` - 18 edges
3. `urlFor()` - 13 edges
4. `next` - 11 edges
5. `sanity` - 9 edges
6. `ShowCard()` - 6 edges
7. `BandMembersSection()` - 6 edges
8. `PlatformsSection()` - 6 edges
9. `lucide-react` - 6 edges
10. `NextShow()` - 5 edges

## Surprising Connections (you probably didn't know these)
- `BandPage()` --calls--> `PlatformsSection()`  [EXTRACTED]
  app/band/page.jsx → components/shared/PlatformsSection.jsx
- `generateMetadata()` --calls--> `fetchSanityData()`  [EXTRACTED]
  app/music/[slug]/page.jsx → sanity/lib/fetchData.js
- `generateStaticParams()` --calls--> `fetchSanityData()`  [EXTRACTED]
  app/music/[slug]/page.jsx → sanity/lib/fetchData.js
- `LatestRelease()` --calls--> `fetchSanityData()`  [EXTRACTED]
  app/page.jsx → sanity/lib/fetchData.js
- `LatestRelease()` --calls--> `urlFor()`  [EXTRACTED]
  app/page.jsx → sanity/lib/image.js

## Import Cycles
- None detected.

## Communities (26 total, 15 thin omitted)

### Community 0 - "ESLint Config"
Cohesion: 0.07
Nodes (33): compat, __dirname, eslintConfig, __filename, dependencies, lucide-react@0.503.0, next@16.5.0, react@19.1.0 (+25 more)

### Community 1 - "Band & Music Pages"
Cohesion: 0.13
Nodes (20): BandPage(), metadata, revalidate, metadata, MusicPage(), revalidate, DiscPage(), generateMetadata() (+12 more)

### Community 2 - "App Layout & Fonts"
Cohesion: 0.13
Nodes (16): metadata, RootLayout(), tempsFont, tempsFontRegular, viewport, dynamic, Home(), LatestRelease() (+8 more)

### Community 3 - "Shows Page & Components"
Cohesion: 0.17
Nodes (6): dynamic, metadata, ShowsPage(), ShowCard(), UpcomingShowsSection(), react

### Community 4 - "Sanity Studio Tool"
Cohesion: 0.21
Nodes (8): dynamic, next-sanity@11.6.12, next-sanity, apiVersion, dataset, projectId, schema, structure()

### Community 5 - "UI Components & Hooks"
Cohesion: 0.21
Nodes (6): BandMemberCard(), useOrientation(), getEpId(), getMemberId(), CHAR_MAP, slugify()

### Community 6 - "Web Manifest"
Cohesion: 0.14
Nodes (13): background_color, categories, description, dir, display, icons, lang, name (+5 more)

### Community 7 - "Sanity Schema & Config"
Cohesion: 0.29
Nodes (6): sanity, bandMember, disc, platform, show, social

### Community 8 - "Streaming Page & Cards"
Cohesion: 0.31
Nodes (6): metadata, revalidate, StreamingPage(), PlatformCard(), PlatformsSection(), copyToClipboard()

### Community 9 - "JS/TS Config"
Cohesion: 0.50
Nodes (3): compilerOptions, jsx, paths

### Community 10 - "Ideas & Concepts"
Cohesion: 0.67
Nodes (3): Ashtray, Fighting the Windmills, Temporary Friends

## Knowledge Gaps
- **13 isolated node(s):** `Next.js`, `Sanity Studio`, `Fighting the Windmills`, `Ashtray`, `Background Landscape Image` (+8 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 81 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **15 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `react` connect `Shows Page & Components` to `ESLint Config`, `Band & Music Pages`, `App Layout & Fonts`, `UI Components & Hooks`, `Streaming Page & Cards`?**
  _High betweenness centrality (0.173) - this node is a cross-community bridge._
- **What connects `Next.js`, `Sanity Studio`, `Fighting the Windmills` to the rest of the system?**
  _13 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ESLint Config` be split into smaller, more focused modules?**
  _Cohesion score 0.06606606606606606 - nodes in this community are weakly interconnected._
- **Why does `next` connect `App Layout & Fonts` to `ESLint Config`, `Band & Music Pages`, `Shows Page & Components`, `UI Components & Hooks`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Should `Band & Music Pages` be split into smaller, more focused modules?**
  _Cohesion score 0.1253968253968254 - nodes in this community are weakly interconnected._
- **Why does `sanity` connect `Sanity Schema & Config` to `ESLint Config`, `Sanity Studio Tool`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Should `App Layout & Fonts` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._