# Behind Art Archive: research and editorial boundaries

Researched 2026-12-02 against the current local source and primary museum/p5.js sources. This research is by the dedicated Art agent; no additional research agent was created, respecting the user's one-agent-per-App rule.

## Editorial thesis

The application explains its own controls. A separate introduction earns its place by explaining the relationship between visual culture, creative coding and this particular pipeline: a vocabulary of visual references becomes metadata, a creative prompt, then executable p5.js and a portable HTML document. It must not duplicate the app's selection UI or claim that algorithmic approximations are historical artworks.

Recommendation: keep Pages as a bilingual cultural/technical companion. This is a design recommendation (inference), not a verified founder intention. If the page cannot add this context, link to the App directly rather than maintaining another UI tour.

## Confirmed source inventory

`visual_styles/index.ts:12-25` combines eight modules and maps each ID to its programmed sketch. Current catalogue:60 entries, counted from unique `id` fields in those modules:

| Module | Entries | Examples |
| --- | ---: | --- |
| `abstract.ts` | 7 | Constructivism, Color Field, Mono-ha |
| `atmosphere.ts` | 6 | Sfumato, Sublime, Dreamcore |
| `digital.ts` | 7 | Glitch, Vaporwave, Pixelation |
| `geometry.ts` | 13 | Bauhaus, Cubism, Isometric |
| `minimalism.ts` | 5 | Ma, Swiss Style, Negative Space |
| `painterly.ts` | 8 | Impressionism, Automatism, Mosaic |
| `pop.ts` | 8 | Pop Art, Camp, Memphis |
| `traditional.ts` | 6 | Ukiyo-e, Ink Wash, Batik |

`constants.ts:5-12` turns names, eras, descriptions, prompts and styleTags into catalogue cards. File groupings and era labels are project metadata, not authoritative art-history classification.

## Claim-to-source map

| Claim suitable for the page | Status | Owning evidence / primary source |
| --- | --- | --- |
| Catalogue includes movements, techniques/traditions, formal concepts and digital idioms; not every item is a historical movement. | Confirmed entries; proposed grouping is editorial inference | `visual_styles/{abstract,atmosphere,digital,geometry,minimalism,painterly,pop,traditional}.ts`; museum references below clarify selected examples. |
| Constructivism has historical/social context beyond the red/black geometric shorthand used by this code sketch. | Confirmed for history; app shorthand confirmed in code | [MoMA: Constructivism](https://www.moma.org/collection/terms/constructivism), [MoMA art terms, C](https://production-gcp.moma.org/collection/terms/?filter=C&flag_sanity_art_terms_index=true); `visual_styles/abstract.ts:209-315`. Museum source connects the Russian avant-garde with1917 and a social/utilitarian role; do not reduce that history to a palette. |
| Color Field painting uses expansive areas of colour; the App's Color Field study is a programmed interpretation. | Confirmed | [MoMA glossary: Color Field paintings](https://www.moma.org/momaorg/shared/flattened_pages/moma_learning/glossary/); [MoMA collection: Color Field painting](https://www.moma.org/collection/terms/color-field-painting); `visual_styles/abstract.ts:507` onward. |
| Chiaroscuro concerns light/shadow; it is not itself simply a movement name. | Confirmed | [The Met: Charcoal](https://www.metmuseum.org/perspectives/materials-and-techniques-drawing-charcoal), May1 2020, materials/techniques article; `visual_styles/abstract.ts:165` onward. |
| Generative art can involve autonomous systems/code and chance; it does not intrinsically mean an AI image generator. | Confirmed definition; last clause inference from definition | [MoMA: Generative art](https://mobile-api.moma.org/collection/terms/generative-art). Use a short paraphrase, not a copied definition. |
| p5.js was created by Lauren Lee McCarthy in2013, reinterpreting Processing for the web. | Confirmed | [Official p5.js People](https://p5js.org/people/), introductory paragraph. No need to attribute unrelated founder intentions to this App. |
| setup runs once; draw repeats after setup; createCanvas creates the drawing canvas. | Confirmed | Official references: [setup](https://p5js.org/reference/p5/setup/), [draw](https://p5js.org/reference/p5/draw/), [createCanvas](https://p5js.org/reference/p5/createCanvas/). Avoid newer-version-specific API claims; the project uses older pinned runtimes. |
| Built-in previews are project-authored p5 sketches, not new model outputs. | Confirmed | `components/GenerativeArt.tsx`, `visual_styles/index.ts:23-25`; `components/ArtArchive.tsx` renders active/selected previews. |
| Selecting1–3 entries supplies term/styleTags metadata to creative analysis. | Confirmed | `components/ArtArchive.tsx:40-46`; `App.tsx:31-55`; `services/openaiService.ts`. |
| Analysis returns a creative archetype, short philosophy and question; next stage requests static/camera/audio p5 variants. | Confirmed requested behavior, successful quality unverified | `api/art.js:3-8`; `App.tsx:67-85`; `server/art-prompts.js`. Do not claim psychological diagnosis or guaranteed good artwork. |
| Current-result HTML includes code/title/explanation and external library URLs, not a self-contained offline bundle. | Confirmed | `App.tsx:98-175`: CDN p5.js, p5.sound, ml5 and imported font; browser runtime in `components/P5Renderer.tsx:40-44`. Preview/export versions differ; no compatibility guarantee. |
| Selection/results are session state; generated programs may fail; device variants may need permissions. | Confirmed source behavior, no live acceptance run | React state/reset in `App.tsx`; failure branches at52-64 and74-85; device permissions in P5Renderer iframe and mode instructions. |

## Unknown or deliberately not claimed

- Founder motivation or a personal origin story: no author-provided evidence.
- Historical fidelity/authenticity of all60 styles; catalogue dates and categories have not all received art-historical verification.
- A single agreed history of internet labels such as Dreamcore/Vaporwave: avoid dates or universal definitions based only on project metadata.
- Clinical validity or stable personality inference: no evidence, not a product claim.
- AI output quality, uptime, originality or safety guarantees: not established by code inspection.
- Fully offline exported works: contradicted by external libraries/fonts.
- Complete camera/audio acceptance: not performed. A prior attempt to open the live App triggered a saved-artwork camera prompt; no permission was granted. Research and implementation use source/static assets only.

## Planned page

One opening genuine App capture and a clear App link. After it: generous whitespace; a short essay on the catalogue's mixed visual vocabulary; a brief history and mental model of p5.js; a typeset source-confirmed pipeline; an honest HTML-dependency note; primary reading links. No selection toys, screenshot gallery, animated replay or rebuilt App UI below the opening. All earlier assets and the high-density source exporter remain in the repository for provenance, outside the story.
