# Repository Guidelines

## Project Structure & Module Organization

- `app/` contains the Next.js App Router pages, layouts, metadata routes, and the embedded Sanity Studio.
- `components/` contains reusable React UI, grouped into `layout/`, `shared/`, and `cards/`.
- `components/styles/` contains global and CSS Module styles. Keep page-specific styles near their components.
- `lib/` contains routes, IDs, slug helpers, clipboard utilities, and hooks.
- `sanity/` contains the Sanity client, environment helpers, schema types, and Studio structure.
- `public/` contains static images, fonts, configuration, and manifest files.

## Build, Test, and Development Commands

Install dependencies with `npm install`, then use:

- `npm run dev` — start the local Next.js development server.
- `npm run lint` — run ESLint using the Next.js Core Web Vitals configuration.
- `npm run build` — create a production build and catch build-time errors.
- `npm start` — serve the completed production build locally.

Set `NEXT_PUBLIC_SANITY_PROJECT_ID` and `NEXT_PUBLIC_SANITY_DATASET` in `.env.local` before running
the app or Studio. `NEXT_PUBLIC_SANITY_API_VERSION` is optional.

## Coding Style & Naming Conventions

Use JavaScript or JSX with two-space indentation, semicolons where the surrounding file uses them,
and single quotes in existing Sanity files or the local file convention elsewhere. Use PascalCase for
React components, camelCase for functions and variables, and kebab-case or descriptive lowercase
paths for routes. Prefer CSS Modules for component styles and the `@/*` import alias for root-relative
imports. Run `npm run lint` before submitting changes.

## Testing Guidelines

There is currently no automated test suite or coverage requirement. Validate changes with
`npm run lint`, `npm run build`, and focused manual checks in `npm run dev`; verify responsive behavior
when changing layouts or styles.

## Commit & Pull Request Guidelines

Commits are short, imperative descriptions, often grouped under feature or fix labels (for example,
`Feature/sanity` or `resolved chrome scroll issue`). Keep commits focused and explain user-visible
behavior. Pull requests should include a summary, validation commands run, relevant issue or context,
and screenshots or recordings for visual changes. Do not include secrets or committed `.env` files.
