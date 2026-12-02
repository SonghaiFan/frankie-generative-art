# Current narrative use

The editorial revision uses **only** `site/assets/selection-2026-12-02.png` as its opening genuine App visual. No content images, GIFs, controls or screenshot galleries appear below it. Earlier captures and the original-source high-density exporter are retained as provenance material, not forced into the essay. See `RESEARCH.md` and `DESIGN.md` for the current role.

# Landing asset inventory

Audited 2026-12-02 before redesign. Existing real screenshots were inspected visually. Original capture dates and states remain in `GUIDE.md`.

## Design read

Independent exhibition workbench. Actual Constructivism leads an interactive three-study hero, followed by an asymmetric anchor bench, source/code study and actual archive capture. Native CSS keeps the standalone build. DESIGN_VARIANCE 8, MOTION_INTENSITY 4, VISUAL_DENSITY 3.

Visual hammer: Constructivism, Color Field and Sublime sketch stills.

Source of truth: `components/ArtArchive.tsx; visual_styles/*.ts; App.tsx`. Existing icons, approved Frankie signature and lockups retained. No invented metrics, testimonials or UI.

## Collected captures

| Source | Dimensions | Provenance |
| --- | --- | --- |
| `site/assets/archive-current.png` | 1468 × 1247 | Actual app capture; see GUIDE.md for capture state. |
| `site/assets/archive.png` | 1708 × 1245 | Actual app capture; see GUIDE.md for capture state. |
| `site/assets/selection-current.png` | 1468 × 1247 | Actual app capture; see GUIDE.md for capture state. |
| `site/assets/selection.png` | 1708 × 1245 | Actual app capture; see GUIDE.md for capture state. |

## Demonstration

A short safe real-browser interaction recording will be collected. No model call or device access is required.

## Composition

One hero claim, one app CTA, large actual sketch visual, three visual value chapters. The genuine source-backed anchor selection remains functional. Workflow, technical and operational notes remain in a disclosure below the value chapters.

## New recording, 2026-12-02

`site/assets/demo.gif`: 18 actual browser screenshots at 1440×1000, encoded at 3 fps to 900px wide. Real Constructivism, Color Field and Sublime selections and animated built-in previews. Compressed and retimed demonstration, not a performance measurement. No AI action or private data. Recorded from the configured public app destination.

## Brand asset sources

- `public/frankie-generative-art-app-icon.svg`
- `public/frankie-generative-art-lockup-dark.svg`
- `public/frankie-generative-art-lockup.svg`
- `public/frankie-generative-art-symbol-white.svg`
- `public/frankie-generative-art-symbol.svg`
- Approved family signature: `docs/readme/assets/frankie.svg`.
- Hero triptych: `docs/readme/assets/{constructivism,color-field,sublime}.png`.
- Additional newly captured source: `site/assets/selection-2026-12-02.png` (1440 × 1000).

## Verified locally

- Standalone Python build and JavaScript syntax checks pass.
- Three independently composed visual chapters in both languages; original functional explainer preserved.
- Desktop (1440px), mobile (390px), and Chinese dark/reduced-motion mobile reviewed in browser: no horizontal document overflow.
- Demo control changes the real source-backed state; GIF loads only after explicit Play and is removed on Stop.
- Both languages have no missing local image/script/stylesheet paths or duplicate IDs.
- No app behavior, credentials, paid API calls, commit, push or deployment changes.

## Dedicated design verification

- EN light at 1440 and 390; ZH dark/reduced-motion at 1440 and 390: no overflow or broken images.
- Main CTA is visible in the first viewport (mobile bottom 415px EN / 387px ZH).
- Hero study switch updates the actual still and live caption.
- Anchor selection reflects source-extracted names/tags; clear resets selection.
- Real 900px GIF decodes only after explicit Play, then Stop removes the image.
- Source/asset/ID checks pass; Lighthouse CLI is not installed, so no performance score is claimed.

## High-density original-source study, 2026-12-02

`site/assets/constructivism-hires.png` is 1352×1352, rendered at 4× pixel density from the existing Constructivism sketch at its original 338×338 logical size. It replaces the low-resolution shared still only in this landing's generated `media/constructivism.png`; the approved README/banner source is untouched.

This is an original-source render, not a screenshot of a model result and not bitmap enlargement. The maintenance exporter executes the audited `constructivism` arrow function from `visual_styles/abstract.ts` unchanged after TypeScript transpilation, captures its p5 primitive calls, and replays those commands through macOS CoreGraphics. Capture: random seed 42, frame 1. The operation log records the sketch-function SHA256. App builds do not depend on this maintenance tool.

Files: `site/capture/render-constructivism.mjs`, `site/capture/replay-drawing.swift`, `site/capture/constructivism-commands.json`. No browser, model, device or network access is required for this render.

A preceding attempt to inspect the live app at a larger viewport immediately triggered camera permission from its randomly loaded saved-artwork background. No camera permission was granted and no further action was taken in that handed-off browser task. No such artwork/device code is embedded in the landing.
