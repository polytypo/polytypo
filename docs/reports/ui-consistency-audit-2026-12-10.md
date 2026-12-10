# UI consistency audit, polytypo.dev promo site

Date: 2026-12-10. Scope: the generated public site (`promo/`, 92 pages, 8 templates) as served by the already-running dev server on `localhost:8080`. Nothing in the source was changed; the only write is this file. Evidence: Playwright + system Chrome at 1440 and 390 (overflow sweep also at 320), computed styles and bounding boxes, screenshot slices. Raw measurement files and slices live in the session scratchpad (`m_1440_light.json`, `m_390_light.json`, `m_1440_dark.json`, `m_390_dark.json`, `sweep390.json`, `slices/*.png`, all under `/tmp/claude-1000/-home-iuriirogulia-Projects-polytypo/d3a7b0d8-658d-4685-ba41-b0a7adf0b1a3/scratchpad/`).

Source references are to the files that are edited, not to generated output: `brand/tools/promo/style.css` (byte-identical to `promo/assets/style.css`), `brand/tools/build_promo.py`, `brand/tools/gen_locale_pages.py`, `brand/tools/promo/*.body.html`, `brand/tools/docs/**/*.md`. Stack note: there is no Tailwind and no component library. The site is one hand-written CSS file with a token header plus Python string templates, so "components" below means CSS classes plus Python render helpers.

---

## 1. Verdict

1. The token layer is genuinely good: one 2587-line CSS file, closed scales for type (8 steps), space (9 steps), radius (5 steps), a single elevation, zero inline `style=` attributes on all 92 pages, no hard-coded hex outside the theme blocks, cards that agree to the pixel (1px line, 16px radius, 24px padding, no shadow) and dark-mode text contrast that passes everywhere I could sample. The visual language is not the problem.
2. The problem is the markup layer above the tokens. There are no render helpers for page chrome: breadcrumbs are built in three places with three different rules, the page head is hand-copied into 8 templates, the before/after specimen exists in four forms, and several CSS rules duplicate each other instead of sharing a class (17 separate "mono uppercase tracked label" blocks).
3. Three defects are visible to a visitor today and are not drift: the locale sidebar upper-cases locale tags (`EN-GB`, `FR-CA`) and sets nested rows in mono; two locale pages scroll sideways on a phone (`/locales/ro/` 528 px, `/locales/sr/` 434 px on a 390 px viewport); the home H1 wraps as "no-" / "break spaces", splitting the term the product exists to protect.
4. For a typography product the site's own copy is not typeset: 582 straight apostrophes and 70 straight double-quoted spans in visible prose on 66 of 92 pages, next to pages that are typeset correctly (curly `’` on `/docs/rules/dashes/`).
5. The documents that should define the system contradict the code: the CSS header says every size, space, radius and width comes from a token (literals 17/18/22/36/40/88 px exist), `--fs-xl` is documented as "h2 on narrow screens" but used for the badge H2 at every width, `--measure: 66ch` delivers 71 to 87 real characters per line, `brand/README.md` says the site has "four promo pages" (it has 92), and there is no UI design doc at all (the brandbook is a separate identity document with its own 12 px / 34 px tile values).

### Severity by area (0 fine, 5 severe)

| Area | Score | Why |
|---|---|---|
| Token definition (type, space, radius, colour, elevation) | 1 | Closed and mostly obeyed; documented only in CSS comments |
| Page chrome and breadcrumbs | 4 | 3 builders, 2 roots, current page shown on some pages and absent on others, DOM and JSON-LD disagree |
| Navigation (locale sidebar) | 4 | Eyebrow style leaks onto links and locale tags on all 35 locale pages |
| Mobile layout and tap targets | 3 | 2 pages scroll sideways; 11 footer links 32 px tall, doc-nav links 30 to 31, crumbs 19 |
| Buttons and controls | 3 | Control heights 32/36/40/42/44/48 against `--control-h: 44`; secondary button re-implemented |
| Cards and specimens | 3 | Cards agree; the before/after specimen has 4 presentations and one breaks the project's own "never mono" rule |
| Headings and hierarchy | 2 | `/contribute/` and `/docs/` jump h1 to h3 with 20 px section titles; rule page titles mix `spaces` and `Dashes` |
| Vertical rhythm | 2 | Section rhythm 80/80 is clean; footer gap and a few leaked margins are 8 to 35 px off |
| Links | 1 | One underline rule, three honest exceptions |
| Dark theme and contrast | 1 | No failures sampled; the accent token fails 4.5:1 as text in both themes but the text uses were not rendered |
| Component adoption (markup) | 3 | CSS classes are shared; markup helpers are missing or duplicated |
| Docs versus code | 2 | CSS header, role comments, README and brandbook each contradict the live site |
| Copy typography (own text) | 4 | 582 straight apostrophes on a typography site |

---

## 2. Cross-page comparison tables

Dominant value = value on the majority of measured pages. 21 URLs measured at 1440 and 390 (light), 21 at 1440 and 390 (dark), 92 URLs swept at 390 for overflow, tap targets, font families. Templates: **A** home; **B** standalone page with `.page-head` (docs hub, locales index, changelog, contribute, manifesto, playground, showcase); **C** doc article in `.doc-layout` (all `/docs/**`, all 35 `/locales/*`).

### 2.1 Page chrome and headings (1440 / 390)

| Attribute | Dominant | Deviations (page: value) |
|---|---|---|
| H1 family / weight / line-height / tracking | Inter Brand 600, 1.12, -0.02em, left | none |
| H1 size | 46 / 34 px (21 pages minus home) | home: 64 / 40 px (`--fs-display`, role "home only", named, fine) |
| H1 margin-bottom | 16 px | home: 0 (hero stack resets all margins, `style.css:2412`); showcase: 0 and no lead |
| H1 to first content | lead at 16 px gap | locale pages: 60 px (extra native-name line between H1 and lead, `gen_locale_pages.py:655`) |
| Kicker above H1 | eyebrow on B pages (13 px mono, 12 px below) | C pages: breadcrumbs instead; A: neither |
| H1 top below sticky header | B: 96 px, C: 89 px, A: 86 px | 390: C pages 159 px (collapsed docs drawer sits above the crumbs), B 96 px |
| Lead | 20 / 18 px, muted, 700 px max | release first paragraph 20 px weight 500 (`style.css:1606`); showcase none |
| H2 | 34 / 28 px, 600, margin-top 64 inside articles, 0 on B pages | badge band H2 26 / 22 px (`--fs-xl`, `.badge-band h2`) on every page |
| H3 | 20 / 18 px, 600, mt 32 (0 first child) | `/contribute/`, `/docs/` use H3 as the section title (h1 to h3, no h2) |
| H4 | 17 px, mt 2 | only `/contribute/` (6, inside `.steps`) |
| H1:H2 ratio | 1.35 (46:34) | 390: 1.21 (34:28), H2 reads almost as heavy as H1 on `rule-dashes_390_light_m0` |
| Hero alignment | left, all templates | none (consistent) |
| Heading skips (all 92 pages) | none | `/contribute/` h1 to h3, `/docs/` h1 to h3 |
| Question-style headings | 6 H3 home, 3 playground | 35 locale pages: 11 to 12 H2 each, ending in `?`, 34 px, wrapping to two lines in a 672 px column |

### 2.2 Body text and measure

| Page | Body size / line-height | Box width | Real chars per line | Colour |
|---|---|---|---|---|
| home, B pages | 17 px / 28.05 (1.65) | 705 px (`--measure: 66ch`) | 83 to 87 | ink |
| doc articles | 17 / 28.05 | 672 px | 71 to 76 | ink |
| `/contribute/` steps | 17 / 28.05 | 657 px | 84 to 87 | ink |
| `/showcase/` | 17 / 28 | 656 px | n/a | ink |
| `/docs/rules/` index list | 15 px muted | 487 px | 65 | muted |
| docs hub page-list descriptions | 17 px muted | 432 px | n/a | muted |

Four different text-box widths (705, 672, 657, 656) come out of one token because the container, not the token, decides. `ch` is the width of "0" (10.7 px at 17 px Inter), so 66ch is 705 px, about 85 real characters. This is a missing rule, not drift.

### 2.3 Vertical rhythm and edges

| Attribute | Dominant | Deviations |
|---|---|---|
| Page head padding | 64 top, 48 bottom (`.page-head`) | home: 80 bottom (`.page-head--home`, `style.css:2408`) |
| Section padding / divider | 80 / 80, 1px line (56 / 56 at 390) | first section after head: 0 top, no divider (by rule) |
| Space between sections (content to content) | 161 px (160 + divider) at 1440, 113 at 390 | docs hub 177 (+16), contribute 169 (+8): last-child margin of a wrapper leaks |
| Last content to footer | 176 px at 1440, 152 at 390 | 15 px (1440) and 39 px (390) more than the section rhythm; `main.wrap` bottom padding is `--space-9` 96 px and does not scale down (`style.css:237`) |
| Container edges | nav, main, footer all x 120 to 1320 at 1440, 16 to 374 at 390 | none; in articles the text column starts at x 400 under a 3-column grid while the badge band below returns to x 120 (two left edges on one page, slice `rule-dashes_1440_light_s9`) |
| Home hero stack | 24 px step box to box | hand-corrected margins 22 / 17 / 18 px (`style.css:2420-2430`), off the 4 px grid |

### 2.4 Cards and surfaces

| Component | Radius | Padding | Border | Shadow | Grid gap |
|---|---|---|---|---|---|
| `.card` (home proof, locales, docs hub, playground) | 16 | 24 | 1px solid line | none | `.card-grid` 24 |
| `.site-card` (showcase) | 16 | 24 | same | none | `.showcase-list` 16 |
| `.doc-pager .pg` | 16 | 16 / 24 | same | none | 16 |
| `.example` (docs specimen) | 16 | 0 (inner cells 16 / 24) | same | none | n/a |
| `.workbench`, `pre` | 16 | 0 / 24 | line / code-line | none | n/a |
| `.agent-hint` | 12 | 16 / 24 | same | none | n/a |
| `.proof-shared-input` | 12 | 16 / 24 | 1px **dashed** | none | n/a |
| search dialog | 12 | 0 | same | `--shadow-overlay` | n/a |
| badge widget (`badge.js`, inline) | **6** | 6 / 12 | 1px | none | n/a, `system-ui` 13 px |

Same shape, three gaps: 24 (`.card-grid`), 16 (`.showcase-list`), 32 / 48 (`.faq`). Radius 6 appears only in the embeddable badge (21 rendered instances on the home page), outside the 4 / 8 / 12 / 16 / pill scale; it must stay self-contained for third-party sites, but no document says so.

### 2.5 Buttons and controls (1440; at 640 and below `.pg-copy` is lifted to 44)

| Class | Height | Padding | Radius | Font | Weight |
|---|---|---|---|---|---|
| `.btn`, `.btn.secondary` | 44 | 0 / 24 | pill | Inter 15 | 600 |
| `.wb-tab`, `.tabs button` | 44 | 0 / 24 to 32 | 0 | Inter 15 | 600 |
| `.btn-group .seg` | **42** | 0 / 24 | 0 in pill | JB Mono 15 | 400 |
| `.icon-btn`, `.search-open`, `.wb-go` | **40** | 0 / 12 | 8 / 12 / pill | mixed | 400 / 600 |
| `.pg-copy` (Reset sample, Expand) | **40** | 0 / 16 | pill | Inter 13 | 500 |
| `.pg-copy-icon` | **36** | 0 | pill | n/a | n/a |
| `.pg-copy` on code blocks | **32** | 0 / 16 | pill | Inter 13 | 500 |
| mobile menu links | **48** | n/a | n/a | Inter 17 | 400 |

Six heights (32, 36, 40, 42, 44, 48) against a `--control-h: 44px` token. 40 vs 44 and 42 vs 44 are drift. `.pg-copy` is a secondary button redrawn at four sizes and a different type step (13 / 500 against `.btn.secondary` 15 / 600). Labels: home "Open the playground" / "Read the docs", manifesto "Open the Playground →" / "Read the Docs" (`manifesto.body.html:48-49`); two arrow glyphs in CTAs (`→` there, `⇨` in the locale sidebar CTA, `gen_locale_pages.py:483`). No button wraps to a second line at 390 (an early sampler reading of "3 lines" was `line-height: 1` arithmetic; the slices show single lines).

### 2.6 Links

| Context | Colour | Underline | Weight | Size |
|---|---|---|---|---|
| prose, footer, table, card, crumbs, lead | ink (muted in lead and crumbs) | underline, grey-500 colour, 3px offset | 400 | context |
| page-list, docs hub H3 | ink | underline | 600 | 17 / 20 |
| header nav, doc-nav, TOC, chips, pager | muted or ink | none | 400 (600 current) | 15 / 13 mono |
| showcase `.site-name` | ink | underline | 500 mono | 17 |

One rule with a short, legible exception list. Not a finding.

### 2.7 Breadcrumbs

| Page type | DOM | Root | Current page | JSON-LD BreadcrumbList |
|---|---|---|---|---|
| doc article (`build_promo.py:1640`) | `Docs / <Section>` | Docs | missing | Docs, Section, Page (page added) |
| docs section index (`:1605`) | `Docs / Rules` | Docs | shown as plain text | **Home**, Docs, Rules |
| locale page (`gen_locale_pages.py:651`) | `Home / Locales / en-GB` | Home | shown as plain text (tag only) | Home, Locales, "English (United Kingdom) (en-GB)" |
| `/docs/modes/markdown/mdx/` | `Docs / Modes` | Docs | missing | Docs, **Modes**, MDX dialect (the `trail` key exists in data but the DOM builder ignores it) |
| A and B pages (8 URLs) | none | n/a | n/a | WebPage only |

Style is uniform where present (15 px, 400, muted, `/` as literal text, 16 px to H1, links 19 px tall at 390); the content rules are not.

### 2.8 Contrast (token math from the stylesheet; sampler found no failing rendered text in either theme)

| Pair | Ratio |
|---|---|
| muted `#5a6068` on bg / surface / surface-strong (light) | 6.08 / 5.57 / 5.09 |
| muted `#9aa0a8` on bg / surface / surface-strong (dark) | 7.23 / 6.55 / 5.77 |
| code-fg on code-bg | 14.4 |
| link underline grey-500 `#8b9098` on light bg | 3.08 (passes the 3:1 UI-element bar by 0.08) |
| accent `#d64027` as text, light bg / light surface | **4.35 / 3.99** |
| accent as text, dark bg / dark surface | **4.19 / 3.80** |

The accent token has no dark variant and fails 4.5:1 as normal text in both themes. Text uses in the stylesheet: `.wb-output .error` (14 px mono, `style.css:2232`), the active item in the open mobile menu (`:663`), `.nb` (`:795`). I did not trigger the error state or open the menu, so these are computed from tokens, not rendered. Decorative uses (focus ring, tab underline, nav underline, icon stroke) need 3:1 and pass. Sampler caveats: the header uses `color-mix(...)` and was mis-read by my script (reported 1.01 and 2.88); the screenshots and token math show it is fine; gradients and images were not sampled; `.wb-mirror` text is transparent by design.

### 2.9 Mobile (390) and sweep of all 92 URLs

| Check | Result |
|---|---|
| Viewport meta | `width=device-width,initial-scale=1` on 92 of 92 |
| One H1 per page | 92 of 92 |
| Sideways scroll | **`/locales/ro/` scrollWidth 528, `/locales/sr/` 434**, the other 90 pages 390 (also 320: same two) |
| Cause | `ul.sources p.small.muted` contains a bare URL with no break opportunity: `https://www.secarica.ro/std/ordin_codare_caractere_2006.09.25.pdf;` (ro) and `(https://www.bipm.org/documents/20126/41483022/SI-Brochure-9.pdf).` (sr); `.sources` has no `overflow-wrap` (`style.css:1671`), only inline `code` has `anywhere` |
| Tap targets under 44 (not inline in prose) | footer links 42 to 143 x 32 (11 per page), doc-nav links 31 / 30 (up to 516 on the sweep), doc-nav summaries 36, crumbs links 19, `.brand` 30, icon buttons 40, segmented buttons 42, one 27 px link in the badge band |
| Tabs | the code-language tab strip scrolls horizontally and clips "Ruby" to "Rul" at 390 with no cue (`home_390_light_m0`) |

All of these clear the WCAG 2.2 minimum of 24 px; they miss the project's playbook target of 44 for primary actions, and the overflow is a hard-rule failure (WCAG 1.4.10).

### 2.10 Rendered census (home to showcase, 21 pages, 1440, light)

| Attribute | Distinct values | Notes |
|---|---|---|
| Font size | 13 | 13, 15, 17, 20, 26, 34, 46, 64 are the scale; 14 (`--fs-code`) plus **14.96, 13.2, 17.6, 11.44** come from inline `code { font-size: .88em }` (`style.css:317`), about 1 800 text elements |
| Radius | 6 | 4, 8, 12, 16, 999 plus 6 (badge widget) |
| Shadow | 1 | `--shadow-overlay` only (search dialog) |
| Weight | 4 | 400 (8076 nodes), 500, 600, 700 (21, from `<b>`/`<strong>` in the badge) |
| Font family | 3 | Inter Brand, JB Mono Brand, `system-ui` (42 nodes, all inside the badge widget) |
| Line-height | 24 | scale tokens 1.12 / 1.3 / 1.5 / 1.65 plus literals below |

### 2.11 Code census (source)

| Measure | Count |
|---|---|
| CSS | 2587 lines, 140 classes, 7 with no use in templates, generators, JS or built HTML (`.pane-l`, `.pane-r`, `.pg-bar`, `.section-intro`, `.tagline`, `.wb-badge`, `.wb-go`; static grep, dynamically composed class names could hide a use); `.hero`, `.hero h1` (`style.css:380-401`) have no `class="hero"` in any template |
| Inline `style=` in built pages | 0 of 92 |
| Hex colours outside `:root` / theme blocks | 1 (the select arrow data-URI uses `#8b9098`, `style.css:1789`) |
| Literal px outside tokens | 32 (x9), 40 (x7), 36 (x5), 44 (x3), 48 (x2), 28, 22, 20, 18, 17, 16, 88, plus breakpoints 640 / 720 / 860 / 1100 (x19) |
| Line-height literals | 1.7 (x2, `pre` `:818`, `.card .in` `:723`) against `--lh-body` 1.65; 1.05 (`.page-head h1.display` `:1691`) against `--lh-tight` 1.12; 28px (`.steps`), 1 (`.btn`) |
| Mono / uppercase / tracked label rule blocks | 17 (14 at `0.12em`, 2 at `0.08em`, 1 at `0.04em`): `.eyebrow`, `.card .lang`, `.specimen-label`, `.pg-bar label`, `.who`, `.wb-controls label`, `.wb-label`, `.wb-split`, `.footer-grid h2`, `.nav-sec > summary`, `.nav-group`, `.doc-nav .nav-group > span`, `.doc-nav-head`, `.doc-pager .pg span`, `th`, `table.kv--cards td::before`, `.search-results small` |
| Breadcrumb markup generators | 3 (`build_promo.py:1605`, `:1640`, `gen_locale_pages.py:651`) plus a separate JSON-LD builder (`build_promo.py:1674`) |
| Pager generators | 2 (`pager_link` `build_promo.py:1559`, `_pager_link` `gen_locale_pages.py:511`) |
| Doc sidebar generators | 2 (`doc_nav_html`, `_sidebar` `gen_locale_pages.py:462`) |
| Page head (`<header class="page-head">` + eyebrow + H1 + lead) | hand-copied in 8 `*.body.html`; articles build theirs in 3 places |
| Raw headings in templates | 8 `<h1>`, 16 `<h2>`, 26 `<h3>`, 6 `<h4>` (no heading helper exists) |
| Cards in templates | 13 `class="card"` hand-written, plus `.site-card`, plus `locale_card` (`build_promo.py:953`) and 8 in `gen_locale_pages.py` |
| FAQ | `.faq` / `.faq-item` hand-written in `home.body.html` and `playground.body.html`, built again in `playground_faq_html` (`build_promo.py:1715`), read back from HTML by regex in `home_faq` (`:767`) for JSON-LD; locale pages use question-shaped H2s instead |
| Specimens | 4 presentations (section 3, finding 6) |
| Shared component adoption | CSS classes: shared (`.btn` 5 uses vs 0 hand-built buttons outside `.pg-copy`, `.card` family consistent). Markup: helpers exist for nav, footer, badge section, code block, example block, pager; none for page head, breadcrumbs, heading, FAQ, card, CTA, callout |

---

## 3. Findings

Classification: **Drift** (too close to be intentional), **Visual language** (different roles, fine if named), **System violation** (system defines it, page ignores it), **Missing rule**, **Intentional exception** (only if project docs say so; none do). Effort S / M / L.

### Critical

**1. Two locale pages scroll sideways on a phone. System violation (mobile playbook hard rule; WCAG 1.4.10).**
Where: `/locales/ro/`, `/locales/sr/`; `brand/tools/promo/style.css:1671` (`.sources`), content from `gen_locale_pages.py` `_sources_section` (`:418`). Measured: `documentElement.scrollWidth` 528 (ro) and 434 (sr) on a 390 viewport, the same 434 at 320; 90 other pages are exactly 390. The overflowing node is a `p.small.muted` inside `ul.sources` holding an unbreakable URL (62 and 66 characters). Why it looks wrong: the whole page can be dragged 44 to 138 px sideways; the badge and footer clip. Rule: any run of prose inside a component gets `overflow-wrap: anywhere` (or `break-word` plus `min-width: 0`) at the component level; add `.sources p`, and put the rule on `.doc` article text so a new locale cannot reintroduce it. Effort S. Slice: `ro390.png` (top of page is clean; the overflow is at the sources section near the bottom, measured by script), `locale-sr_390_light_m*` (page is 434 px wide).

### High

**2. Locale sidebar styles links and locale tags as eyebrows. System violation.**
Where: `style.css:1350` (`.nav-group` sets mono, 13 px, uppercase, 0.12em on the `li` that also contains the nested `ul` and links), `:1724` repeats the same block for the span. Measured on `/locales/en-GB/`: top-level link "Albanian" is Inter 15 px, no transform; nested link "United Kingdom" is JB Mono 13 px, `uppercase`, letter-spacing 1.56 px, weight 600 when current; its `code` child reads `EN-GB`, `EN-US`, `FR-CA`, `DE-CH`, `PT-BR` while the same tag for a top-level locale reads `sq`, `bg`. Groups affected on every one of the 35 locale pages: English, French, German, Portuguese (10 rows). Why: a BCP-47 tag is case-significant by convention (`en-GB`); a typography product prints it in the wrong case, and siblings in one list use two typefaces. Rule: the eyebrow style is applied to the label element only, never to a container that holds links; a locale tag is always set in its canonical case. Effort S. Slice: `locale-en-GB_1440_light_s0`, `locale-en-GB_1440_dark_s0`.

**3. Breadcrumbs: three builders, two roots, inconsistent current page, DOM and JSON-LD disagree. System violation plus missing rule.**
Where: `build_promo.py:1605`, `:1640`, `:1674`; `gen_locale_pages.py:651`. Measured: see 2.7. Examples: `/docs/rules/dashes/` shows `Docs / Rules` (no current page) while `/docs/rules/` shows `Docs / Rules` too (as the current page); `/locales/en-GB/` shows `Home / Locales / en-GB`; the section-index JSON-LD starts at Home while its DOM starts at Docs; `/docs/modes/markdown/mdx/` has a `trail` in data and JSON-LD Docs / Modes / MDX dialect, but the DOM drops the "Markdown mode" parent. Eight A and B URLs have none. Why: the user sees two different ancestry models; structured data tells search engines a different path than the page shows. Rule: one `crumbs(trail)` helper emits both the DOM and the JSON-LD from the same list; root is always Home; the final item is the current page, plain text with `aria-current="page"`; pages with no ancestor above the root (A, B) carry no crumbs by an explicit rule. Effort M. Slices: `rule-dashes_1440_light_s0`, `rules-index_1440_light_s0`, `locale-en-GB_1440_light_s0`.

**4. The home H1 splits "no-break" across lines. Missing rule.**
Where: `home.body.html:2`, `style.css:1688-1692` (`.page-head h1.display`, `max-width: 14ch`, `text-wrap: balance`). Measured: 4 lines at 1440 (64 px) and 4 lines at 390 (40 px); the break falls after the hyphen: "ellipses and no-" / "break spaces". Why: the hero is the single most-seen element and it breaks the very term (no-break spaces) the product's `hyphen` rule exists to bind; a competitor screenshot of this H1 writes itself. Rule: terms containing a hyphen that must stay whole use U+2011 or a `white-space: nowrap` span, and the display H1 gets a mechanical check (no line ends in a hyphen). Effort S. Slices: `home_1440_light_s0`, `home_390_light_m0`.

**5. The site's own prose is not typeset. Missing rule (copy, outside the visual tokens).**
Where: all `*.body.html`, `brand/tools/docs/**/*.md`, `brand/tools/changelog.json`, the locale generators. Measured by text-node scan of `main` excluding `code`, `pre`, specimens, cards, tables: 582 straight apostrophes (letter-apostrophe-letter) on 66 of 92 pages (changelog 58, locale pages 450 in total, docs 58, home 4, contribute 8, manifesto 3) and 70 straight double-quoted spans on 25 pages (the manifesto H2 reads `isn't an "AI style."`). Counterexample on the same site: `/docs/rules/dashes/` uses `’` throughout, `/playground/` has 0. Why: a typography library whose homepage says "locale's" with a straight apostrophe undermines the claim; mixed practice inside one site reads as carelessness rather than intent. I do not know whether the straight marks are deliberate for some pages; the repository docs I read do not say so. Rule: either the generator runs polytypo's `html` mode over built pages (the project's own build-step guide), or a vitest fails on straight apostrophes in prose; whichever the operator chooses, it is one rule for all pages. Effort M. Slices: `home_1440_light_s0` ("locale's"), `manifesto_1440_light_s0` (H2).

**6. Before/after is shown four ways, and one violates the stated rule. System violation plus drift.**
Where: (a) `.card .pair` with `INPUT` / `OUTPUT` mono uppercase labels (home, locales index, manifesto; `build_promo.py:953`, `gen_locale_pages.py`), (b) `.example` figure with caption plus `.example-pair` and `Input` / `Output` eyebrows (all docs), (c) playground cards "In:" / "Out:" with the specimen inside `<code>` in monospace (`build_promo.py:1703`, `playground-examples.json`), (d) workbench "Your text / Result". `style.css:27-34` states that a prose specimen is never drawn from the code surface because a fixed-width face makes `“ ” „ « »` lose their shapes and `—` / `–` stop differing; (c) does exactly that (slices show the `en-US` card with `place”—and left…` in JB Mono). Locale-page card labels also print raw fixture ids in tracked upper case (`EN-GB-APOSTROPHE-CONTRACTION`, `EN-GB-QUOTES-NESTED-INVERTED-INPUT`, `locale-en-GB_390_light_m0`). Rule: one `specimen_pair(label, input, output)` helper; the specimen text is always set in `--font-sans` on the page ground; labels are human words, not fixture ids. Effort M. Slices: `playground_1440_light_s1`, `home_1440_light_s2`, `rule-dashes_1440_light_s0`, `playground_390_dark_m0`.

### Medium

**7. Control heights: 32 / 36 / 40 / 42 / 44 / 48 against `--control-h: 44`. Drift.** `style.css` `.icon-btn` `:570` (40), `.search-open` `:588` (40), `.wb-go` `:1878` / `:2169` (40), `.btn-group .seg` (`calc(var(--control-h) - 2px)` = 42), `.pg-copy` `:462` (32), `.pg-copy-icon` `:2089` (36), mobile menu links `:658` (48), `.wb-label` `:2069` (48), `.who` (36). 40 and 42 against 44 and 32 against 36 are too close to be intentional. Rule: two steps, `--control-h` 44 and `--control-h-sm` 36; 40, 42, 48 go to 44, 32 goes to 36; compact controls lift to 44 under 640 as `.pg-copy` already does. Effort S. Slice: `home_1440_light_s0` (toolbar), `home_390_light_m0`.

**8. A secondary button is drawn twice. Drift plus system violation.** `.btn.secondary` (44 px, 15 / 600) and `.pg-copy` (40 / 36 / 32 px, 13 / 500) share border, colour and pill radius but not size, type step or weight (`style.css:428-462`, `:1846`). Rule: `.btn--sm` modifier of `.btn`; delete the separate `.pg-copy` look. Effort S.

**9. Standalone-page sections use three heading models. System violation.** B pages: eyebrow + 34 px H2 (`locales`, `playground`, `manifesto`, `showcase`, `changelog`). `/contribute/`: no eyebrow, 20 px H3 for "Discuss before you change" and "Adding a locale", H4 for steps, so h1 (46) to h3 (20) with no level between (`contribute.body.html:11,19`). `/docs/`: first section is a run of underlined 20 px H3 links with no H2 (`docs.body.html`; `build_promo.py:1655`). Measured skips on all 92 pages: exactly these two. Why: the two pages that matter most for onboarding have the weakest hierarchy and break the outline for screen readers. Rule: a section on a standalone page is `section > eyebrow? + h2`; H3 is only for items inside a section. Effort S. Slices: `contribute_1440_light_s0`, `docs-hub_1440_light_s0`.

**10. The same list is styled differently on the hub and on section indexes. System violation.** `.doc ul.page-list` (`style.css:1497`) is scoped to `.doc`; the hub renders `ul.page-list` outside `.doc` (`build_promo.py:1655`), so it gets browser defaults: padding-left 24 px, no top border, `max-width` 705 px, against 0 / 1px line / none inside `.doc` (measured on `/docs/`, `/docs/rules/`, `/docs/api/`). Rule: `.page-list` is a component, scoped by its own class. Effort S. Slices: `docs-hub_1440_light_s1`, `rules-index_1440_light_s0`.

**11. Eyebrow / label style copy-pasted 17 times. Missing component.** List in 2.11. Effects already visible: finding 2 is a direct consequence (the `li` got the label style); `th` uses 0.08em, search results 0.04em, everything else 0.12em with no stated reason. Rule: one `.label` class (mono, `--fs-xs`, 0.12em, uppercase, muted); the 17 selectors extend it. Effort M.

**12. Rule pages mix two title styles inside one series. Drift.** The ten rule pages' H1 / nav / hub entries: `spaces`, `ellipsis`, `ranges`, `quote-punctuation`, `symbols` (lowercase rule id) against `Dashes`, `Hyphen`, `Quotes`, `Apostrophe`, `No-break spaces` (capitalised title); runtime pages use a different pattern again (`Typography library for Go`). Source: `brand/tools/docs/rules/*.md` front matter. Slices: `docs-hub_1440_light_s2`, `rule-dashes_1440_light_s0` (sidebar). Rule: title = capitalised human name; the id appears in a code chip under it. Effort S.

**13. Accent is used as text but fails 4.5:1 in both themes, and has no dark variant. System violation (a11y), latent.** 4.35 on light bg, 3.99 on light surface, 4.19 on dark bg, 3.80 on dark surface (token math; states not rendered, see 2.8). Uses: `.wb-output .error` `style.css:2232`, mobile menu current item `:663`, `.nb` `:795`. Rule: a `--color-accent-text` semantic token with a theme variant at 4.5:1 or darker / lighter for text; accent stays for non-text 3:1 uses. Effort S.

**14. Tap targets below the playbook's 44 px. Drift (against the mobile playbook, above the WCAG 2.2 AA 24 px floor).** Footer links 32 px (11 per page), doc-nav links 30 to 31 and summaries 36, crumbs 19, `.brand` 30, icon buttons 40, `seg` 42. Rule: under 640 px every standalone link target is 44 px high (padding, not font size); crumbs get block padding. Effort S to M.

**15. Home hero stack is hand-tuned in pixels. Visual language (named in a comment), but the values are orphans.** `style.css:2420-2430`: margins 22, 17, 18 px against the 4 px grid, plus the hero H1 `line-height: 1.05` (`:1691`) against `--lh-tight` 1.12 and `margin: 0` on every child. The comment documents intent ("visible gap uniform 32"), so this is an exception, but it breaks the closed-scale promise, and it stacks 7 distinct elements (lead, body paragraph, version line, 2 buttons, 6 badges, downloads line, agent hint) where a B page stacks 3. Rule: introduce `--space-hero-*` tokens for the compensated steps, or accept 16 / 24 / 32 and drop the corrections. Effort S.

**16. Docs and code contradict. Missing rule / drift.** (a) `style.css:2-3` claims every size, space, radius and width comes from a token; literals in 2.11. (b) Role comment for `--fs-xl` says "h2 on narrow screens, large numerals" (`:51`); the only use is `.badge-band h2` at every width (`:1107`), while the real narrow-screen H2 step is `--fs-2xl` 34 to 28. (c) `--measure: 66ch` gives 71 to 87 characters (2.2). (d) `brand/README.md:51` says "the other four promo pages"; the site has 92 pages and 8 templates. (e) `BRANDBOOK.html` tiles use radius 12 and padding 34 (`brandbook.template.html:57`) while site cards use 16 and 24; the brandbook is a brand-identity document but is the only design document in the repo, and nothing says it does not govern the site. (f) No UI spec exists outside CSS comments (`CLAUDE.md` has none). Rule: one "UI system" section in an existing canonical doc (operator to choose where), derived from section 4 below. Effort S.

### Low

**17. Inline code is rendered at four non-scale sizes. Drift.** `code { font-size: .88em }` (`style.css:317`) yields 14.96 px in 17 px body, 13.2 px in 15 px notes, 17.6 px in leads, 11.44 px in 13 px labels; `pre`, `.rule-in` use `--fs-code` 14 px; `--fs-sm` is 15. 14 / 14.96 / 15 are one size in three spellings. Rule: inline code is `--fs-code` (14) at body size and one step down elsewhere, by token, not by em. Effort S.

**18. Footer gap and leaked margins. Drift.** Last content to footer 176 px at 1440 and 152 at 390 against 161 / 113 between sections; docs hub +16, contribute +8 from last-child margins of wrapper divs (`.docs-index`, `.steps`). Rule: `main.wrap` bottom padding equals `--section-y`; `section > :last-child` becomes `section > :last-child, section > :last-child > :last-child` or a `.stack` primitive. Effort S.

**19. Label casing and glyphs in CTAs. Drift.** Manifesto: "Open the Playground →" / "Read the Docs"; home: "Open the playground" / "Read the docs". Locale sidebar CTA ends in `⇨`, the manifesto button in `→`. Rule: sentence-case labels, one arrow glyph (or none). Effort S.

**20. Showcase and card variants. Drift.** `.site-card` duplicates `.card` (same radius, padding, border) in a grid with a 16 px gap instead of 24; showcase has no lead and zero H1 margin; `.doc-pager .pg` uses 16 / 24 padding where cards use 24. Rule: `.card--link` modifier; one grid gap. Effort S.

**21. Doc pages on mobile put the docs drawer above the breadcrumbs.** H1 starts at y 159 on C pages against 96 on B pages (`rule-dashes_390_light_m0`). Rule: crumbs first, drawer second. Effort S.

**22. Locale page head carries a duplicate line for 2 of 35 locales.** `en-GB` and `en-US`: the native name "English (United Kingdom)" repeats the headline right below it and pushes the lead to a 60 px gap (`gen_locale_pages.py:655`). Rule: omit the native-name line when it equals the headline name. Effort S. Slice: `locale-en-GB_1440_light_s0`.

**23. No 404 template.** `promo/` has no `404.html`; `curl /no-such-page/` on the dev server returns the stock "Error response" page (the production host's behaviour was not checked). Rule: a generated `404.html` from the same shell. Effort S.

**24. Dead CSS.** `.hero` block, `.tagline`, `.lede`, `.section-intro` and the pre-workbench playground block (`.pg-bar`, `.pane-l`, `.pane-r`) have no template use (2.11). Effort S.

**25. Mobile H1:H2 ratio 1.21 and unhinted clipped tab strip.** See 2.1 and 2.9. Rule: mobile H2 steps down to 24 or H1 up to 36; tab strip gets a fade or a scroll-snap hint. Effort S.

**26. Badge widget exempt from the system with no note.** Inline styles, `system-ui` 13 px, radius 6, hex colours (`build_promo.py:2161`). It must be self-contained on third-party sites, so this is an Intentional exception in practice, but no document records it, so it reads as a violation in a grep. Rule: one line in the UI system section. Effort S.

---

## 4. Proposed minimal canonical spec

Derived from the dominant values. Everything below is what the live site already does most of the time; new items are marked (new).

### Type roles (tokens already exist; this fixes the roles)

| Role | Token | Size (desktop / 390) | Weight | Line-height | Use |
|---|---|---|---|---|---|
| Display | `--fs-display` | 64 / 40 | 600 | 1.12 (new, was 1.05) | home H1 only |
| Page title | `--fs-3xl` | 46 / 34 | 600 | 1.12 | every H1 |
| Section title | `--fs-2xl` | 34 / 28 | 600 | 1.12 | every H2, including question headings on locale pages |
| Band title | `--fs-xl` | 26 / 22 | 600 | 1.12 | badge band and similar closing bands (rename from "h2 on narrow screens") |
| Item title | `--fs-lg` | 20 / 18 | 600 | 1.3 | H3, card names, FAQ questions |
| Lead | `--fs-lg` | 20 / 18 | 400 (release lead 500 is a named variant) | 1.3 | one per page head |
| Body | `--fs-md` | 17 / 16 | 400 | 1.65 | all prose |
| Secondary | `--fs-sm` | 15 | 400 | 1.5 | table cells, card notes, nav, buttons |
| Label | `--fs-xs` | 13 | 400 mono | 1.5, 0.12em, uppercase | eyebrow, card labels, nav groups, table heads |
| Code | `--fs-code` | 14 | 400 mono | 1.65 (new, was 1.7) | `pre`, inline code, rule tables |

### Page chrome (new: a rule saying which page type uses which)

| Variant | Used by | Structure |
|---|---|---|
| A, home | `/` | display H1, lead, body, CTA row, badges, agent hint; padding 64 / 80 |
| B, page | docs hub, locales index, changelog, contribute, manifesto, playground, showcase | eyebrow, H1, lead (optional), no crumbs; padding 64 / 48; sections are `eyebrow? + h2` |
| C, article | all `/docs/**`, all `/locales/*` | crumbs (Home / ... / current), H1, doc-lead, updated line; grid sidebar / article / TOC |

Breadcrumbs: `Home / Section / [Parent /] Current`, 15 px muted, `/` separator, current page plain with `aria-current`, built from one `trail`; the JSON-LD BreadcrumbList is generated by the same function.

### Section spacing (steps already exist)

Page head 64 / 48; section 80 / 80 with a 1px divider (56 / 56 under 640); content to footer equals one section step (new, replaces 96); stack steps inside a section: eyebrow 12, heading 16, intro 32, content 24 (as documented in `style.css:370-374`). The only hand-tuned exception is the home hero (finding 15).

### Controls, cards, links

- Controls: `--control-h` 44 (buttons, tabs, fields, selects, icon buttons, segmented); `--control-h-sm` 36 (in-panel copy / reset, one step only); under 640 the compact step lifts to 44. One secondary button style: `.btn.secondary`, size via `.btn--sm`.
- Labels: sentence case, no trailing arrow except one chosen glyph.
- Card: radius lg 16, padding 24 (pager and hint use `--space-4 / --space-5` as a named "slim card" variant if kept), 1px line, no shadow, grid gap 24 everywhere; callout (`.agent-hint`): radius md 12, surface fill, one use per page.
- Links: underline in grey-500 for prose and footer; none in nav, TOC, chips, pager; page-list titles 600 underlined. Unchanged.
- Specimen: one component, sans, page ground, `Input` / `Output` labels as human words.
- FAQ: question 20 px 600 (H3) + answer 17 px, two-column `.faq` grid; on locale pages the 11 to 12 question headings stay H2 at 34 px only if the page has a section wrapper; otherwise H3 inside an "FAQ" H2.
- Related: `Related` H2 plus a plain list at the end of doc articles; pager below it (already the dominant pattern).
- CTA: `.cta-row` of one primary and at most one secondary `.btn`; label sentence case.

---

## 5. Component-first plan

There is no component library, so the plan is CSS classes plus Python render helpers in one new module (`brand/tools/ui_components.py`) that `build_promo.py` and `gen_locale_pages.py` both import.

| Component | Replaces | Home |
|---|---|---|
| `crumbs(trail)` + `breadcrumb_jsonld(trail)` | 3 generators, JSON-LD builder, `trail` key in data | helper |
| `page_head(variant, eyebrow, h1, lead)` | 8 hand-copied `<header>` blocks, 3 article heads | helper + templates call it via a `{{page_head ...}}` placeholder |
| `heading(level, text, id)` with anchor | raw `<h2>` / `<h3>` in 8 templates and generators | helper |
| `section(id, eyebrow, title, body)` | 16 hand-written `<h2>` plus 26 `<h3>` section starts | helper |
| `.label` (CSS) | 17 duplicate label blocks | `style.css` |
| `.btn`, `.btn--sm`, `.btn.secondary` | `.pg-copy`, `.wb-go`, ad hoc heights | `style.css` |
| `.card`, `.card--link` | `.site-card`, `.doc-pager .pg`, 13 hand-written cards | `style.css` + `card()` helper |
| `callout()` | `.agent-hint` (one use), `.proof-shared-input` | helper |
| `faq(items)` + FAQ JSON-LD | `home.body.html` / `playground.body.html` / `playground_faq_html` / `home_faq` regex | helper (items come from JSON, HTML and JSON-LD from the same list) |
| `specimen_pair(label, before, after)` | 4 presentations | helper |
| `cta_row(primary, secondary)` | 3 hand-written rows | helper |
| `eyebrow`, `badge`, `table`, `language switcher` | eyebrow exists; badge band already a helper; the language switcher is the locale sidebar, not a shared helper with `doc_nav_html` | merge `doc_nav_html` and `_sidebar` behind one `side_nav()` |

### Migration batches (no file belongs to two batches)

| Batch | Owns (files) | Does | Depends on |
|---|---|---|---|
| A. CSS | `brand/tools/promo/style.css` only | findings 1 (`.sources`), 2 (nav-group scope), 7, 8, 10, 11, 13, 14, 15, 17, 18, 20, 24, 25; new `.label`, `.btn--sm`, `.card--link`, tokens (`--control-h-sm`, `--color-accent-text`, hero steps, line-height tokens); stale comments fixed (finding 16a, 16b) | none |
| B. Render helpers and article builders | new `brand/tools/ui_components.py`, `brand/tools/build_promo.py`, `brand/tools/docs_md.py` | `crumbs`, `page_head`, `heading`, `section`, `faq`, `specimen_pair`, `cta_row`, `side_nav`; docs section index and doc page use them (findings 3, 6, 19 in code); add the 404 page (finding 23); badge widget exemption comment (26) | none |
| C. Locale pages | `brand/tools/gen_locale_pages.py` | uses B's helpers; sidebar markup, native-name line (22), `_sources_section` markup, fixture-id labels (6) | B |
| D. Templates and content | `brand/tools/promo/*.body.html`, `brand/tools/promo/playground-examples.json`, `brand/tools/promo/playground-faq.json`, `brand/tools/docs/**/*.md`, `brand/tools/changelog.json` | switch to helpers, h2 for `/contribute/` and `/docs/` (9), rule titles (12), CTA labels (19), home H1 non-breaking hyphen (4), straight to curly in sources (5, or only the build-time pass if the operator picks that) | B |
| E. Guardrails and docs | `package.json`, new `.stylelintrc.json`, new `tests/promo/ui-composition.test.ts`, `eslint.config.mjs` untouched, `CLAUDE.md`, `brand/README.md`, one existing canonical doc for the UI system section | stylelint, composition test, the rule below, README fix (16d), spec section (16f) | A to D merged |

Order: A and B in parallel, then C and D in parallel, then E. Operator decisions that need an answer before D: (1) finding 5, whether straight marks are acceptable anywhere and whether the fix is a source edit or a build-time `html` pass; (2) where the UI system section lives (new file vs section of `docs/ARCHITECTURE.md`, which the repository rules do not let me create unprompted).

### Guardrails

UI composition rule for the project `CLAUDE.md` (proposal):

> Public pages are composed, not written. Page head, breadcrumbs, sections, headings, cards, FAQ, CTA, specimens and navigation come from the render helpers in `brand/tools/ui_components.py` and the classes in `brand/tools/promo/style.css`; a body template does not contain a raw `<h1>`-`<h4>` outside a helper call. Every size, space, radius, height and colour is a token from the `:root` block; a new value is added to the scale with a stated role or not at all. One breadcrumb helper produces both the DOM and the JSON-LD. Prose on the site is typeset with the locale rules it demonstrates.

Lint and tests (stack-appropriate, no Tailwind):

1. **stylelint** (`declaration-property-value-disallowed-list`, `color-no-hex`, a regex rule on `px`): forbid literal `px` (outside `1px`, breakpoints, `@media`) and hex colours outside the `:root` theme blocks; forbid `border-radius`, `font-size`, `min-height`, `line-height` literals in selectors.
2. **vitest over the generated HTML** (`tests/promo/ui-composition.test.ts`, same pattern as the existing promo tests): every C page has exactly one `.crumbs` whose last item is `aria-current="page"` and equals the JSON-LD last item; no `style=` attributes; no heading-level skip (`h1` to `h3`); every `<h1>` is inside the `page_head` shape; no `scrollWidth > clientWidth` on a sample of locale pages in a headless run (or a static check that `overflow-wrap` is set on `.sources`); no straight apostrophe between letters in prose text nodes (or the agreed exception list); no `class="card"` outside helpers; no `text-transform: uppercase` element whose class is not `.label`.
3. **Python**: `build_promo.py` fails if a `*.body.html` contains `<h1`, `<h2` or `<header class="page-head"` outside a placeholder.

---

## 6. Limits

- **Slices opened.** About 36 of 158 generated slices were looked at: desktop light `home` s0 to s3, `rule-dashes` s0 s1 s9, `locale-en-GB` s0 s1, `locales` s0, `docs-hub` s0 to s2, `contribute` s0 s1, `showcase` s0, `playground` s0 s1, `manifesto` s0, `changelog` s0, `runtime-python` s0, `rules-index` s0; desktop dark `home` s0 s3, `locale-en-GB` s0, `playground` s1, `rule-dashes` s0, `showcase` s1; mobile light `home` m0, `rule-dashes` m0, `locale-en-GB` m0, `contribute` m0, `showcase` m0 plus the `ro` first screen; mobile dark `playground` m0. Not opened: the remaining slices of every long page (docs articles beyond the first screen, locale pages s2 to s12, changelog s1 to s3, docs hub s3 to s10), mobile slices for `docs-hub`, `locales`, `changelog`, `manifesto`, `api-transform`, `api-errors`, `runtime-python`, dark mobile `home` and `rule-dashes`. Everything outside the opened slices rests on measurement, not on sight.
- **Locales.** Measured at 1440 / 390: `en-GB`, `sr`; swept at 390 for overflow, tap targets and fonts: all 35. The other 33 locale pages are assumed to share the template (confirmed by identical heading structure in the sweep: 11 or 12 question headings each).
- **Dark theme.** Contrast sampled on all 21 measured URLs in dark at 1440 and 390 (no failing text found); screenshots on 5 pages at 1440 and 3 at 390. Gradients, images, the badge widget, the search dialog and pseudo-element content were not sampled; the sticky header is `color-mix` and my sampler mis-reads it (reported 1.01 and 2.88, false), so header contrast is token math only.
- **States not rendered.** Mobile menu open, playground error state, hover, focus ring appearance, `prefers-reduced-motion`, the Pagefind dialog, the `data-theme` manual toggle. Findings 13 and parts of 14 rely on stylesheet values for those.
- **Browsers.** Chrome only (system Chrome via Playwright). No Safari or Firefox, no real phones; the playbook requires both.
- **Widths.** 1440 and 390 for measurements, 320 for the overflow sweep only. No 768, 1024 or landscape.
- **Copy-typography count (finding 5).** Text-node scan of `main` that excludes `code`, `pre`, specimens, cards, tables, `.pg-output`, textareas; it is a lower bound and counts citation notes on locale pages (450 of 582). I could not tell from the repository docs whether straight marks are intentional anywhere.
- **404 and hosting.** I only know the dev server's 404. The production host (and whether it would serve a `404.html`) was not checked.
- **Dead-class list.** Static grep; class names composed in JS or Python at runtime can hide a use.
- **Playbooks.** Read `~/.claude/playbooks/visual-consistency-playbook.md` and `mobile-layout-playbook.md` (the first in full, the second its first sections and the rules cited above).
