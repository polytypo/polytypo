# Changelog

Versions here are **spec versions**, and every runtime publishes the same number: `polytypo@1.33.1`
on npm, PyPI, pkg.go.dev, RubyGems and Packagist all implement spec 1.33.1 and produce byte-identical
output. Only released versions are listed.

Read an entry as "what changes in text I already run through polytypo". Each one is a behaviour
change with a cost, stated: a rule that fires where it did not before also fires somewhere you may
not want, and the fixtures pin both sides.

**Two characters below are not in the output.** ⍽ marks `U+00A0` NO-BREAK SPACE and · marks `U+202F`
NARROW NO-BREAK SPACE — both are otherwise indistinguishable from an ordinary space here, and a
changelog whose entries are about invisible characters has to show them somehow.

## 1.33.1 — 23 December 2026

A second run no longer changes text holding `x` or `+/-` next to numbers.

- Text is now stable on a second run where the multiplication sign or plus-minus sign is written next to a dash. On 1.33.0 (`en-GB`, default rules) `1x2-5` came back as `1×2-5`, and running that again turned the hyphen into a range dash; `+/-5 - 10` and `+/-5--word` also changed again on the second run. The first result is now final. Cost: the same is true of signs you typed yourself, so `2×3-4`, `±5-10` and `±5--word` keep their hyphens. With spaces, as in `2 x 3-4`, ranges convert as before; `± 5-10` still converts except where the range dash is spaced (`bg`, `hr`, `sk`), which leave it as typed. An invisible U+2060 (word joiner) between a number and a closed-up `%` or currency sign, as in `5%--5⁠%--a`, no longer makes a second run change the text either.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `en-GB` | `text` | `1×2-5` | `1×2⁠–⁠5` | `1×2-5` |
| `en-GB` | `text` | `±5 - 10` | `±5⁠–⁠10` | `±5 - 10` |
| `en-GB` | `text` | `±5--word` | `±5 – word` | `±5--word` |
| `en-GB` | `text` | `5%--5⁠%--a` | `5%--5⁠% – a` | `5%--5⁠%--a` |

## 1.33.0 — 26 November 2026

Quotations open after ¿ and ¡, a quoted lone quotation mark stops breaking its neighbours, ranges converts by default, and the quote gate is bounded.

- A quotation directly after `¿` or `¡` now opens, in every locale. Until now the mark’s left neighbour counted as nothing that can precede an opening quotation, so in Spanish `¿"Sí"?` and `¡"Vamos"!` stayed straight, and `¿'Sí'?` came back as `¿'Sí’?`, the opener straight and the closer curled. Measured on 1.32.0 (`es`): all three as quoted.
- A lone quotation mark inside quotes no longer breaks the pairing around it. `'he' '"'` (`en-US`) used to come back as `’he’ '"'`, because the quoted `"` made the rule discard an unrelated pair and curl its marks as two closing apostrophes; `Press '"' for a quote and 'x' for exit.` lost its `'x'` pair the same way. Measured on 1.32.0 (`en-US`): both as quoted. The quoted mark itself now stays straight and the rest of the sentence is converted. Cost: a nested quotation that consists of a single quotation mark (`"'"`) stays as typed; in `en-GB`, `'he' '"'` (1.32.0: `‘he’ ‘"’`) now keeps the quoted `'"'` pair straight and curls only `‘he’`.
- `ranges` is on by default. `1990-2000`, `Figure 5-10` and `$15 - $20` become ranges with the locale’s range dash; locales whose `dash.range` is `none` (fr, es, it, nl, pt, ro, tr, ca, da, el, sq, fr-CA) are unaffected, and `rules: { ranges: false }` restores the earlier behaviour. Measured accepted cost: on ru, uk, de, pl and en Wikipedia text with the hyphens retyped, 9 of 777 conversions (about 1.2%) were not ranges: six ISSNs, one №-number, one level score `1-1` and one `2014-3976`. Every converted range also carries two invisible U+2060 word joiners in the default output, one on each side of the dash, so a copied range contains them. Measured on 1.32.0 (`en-US`, default rules): `in 1990-2000`, `Figure 5-10`, `ISSN 2307-3047` and `$15 - $20` came back unchanged.
- Bounded the quote certification gate. The pass that checks the quote pairing now runs at most eight rounds, so its cost grows in line with the input. Where it has not settled by then, `quotes` leaves that call’s text as typed. No output we have measured changes: over 20,701 paragraphs of six novels and Wikipedia text in six locales, the three that needed more than five rounds came back identically with and without the bound.

## 1.32.0 — 25 November 2026

Icelandic joins as the thirty-fifth locale, cited to Árnastofnun.

- Icelandic ships as `is`. Until now `is` was refused with `POLYTYPO_UNKNOWN_LOCALE`, so the text had to go through another locale. Measured: `Hún sagði: "Hann kallaði það 'búðina á horninu' - rétt hjá skólanum - og fór 3 km." Hann greiddi 100 kr. og beið...` came back from `de-DE` as `Hún sagði: „Hann kallaði það ‚búðina á horninu‘ – rétt hjá skólanum – og fór 3 km.“ Hann greiddi 100 kr. og beið…`, with a single-quote pair inside the quotation and a breaking space before `kr.`. `is` gives `Hún sagði: „Hann kallaði það „búðina á horninu“ – rétt hjá skólanum – og fór 3 km.“ Hann greiddi 100 kr. og beið…`: the same `„…“` pair at both levels, and no-break spaces before `km` and `kr.`.
- The data is cited to Árnastofnun’s `Ritreglur`. A quotation inside a quotation takes the same `„…“` pair, because the rules reserve single marks for glosses. So a nested pair that touches its outer mark, as in `"Þetta er 'orð'"`, is declined: the text is left as typed or converted only in part. The parenthetical dash is a spaced en dash; the source also allows the em dash, and an em dash you wrote is rewritten to the en dash. Ranges such as `13-15` become `13–15` when the `ranges` rule is on. `kr` and `km` stay with the number. `%`, `°C` and `‰` are left alone, because the source does not say how they are spaced. Apostrophes in `átt’` and `’87` are converted; punctuation next to a closing quotation mark is not moved, because the source places it by meaning. Pass `is` or a region form such as `is-IS`.

## 1.31.0 — 23 November 2026

Catalan joins as the thirty-fourth locale, cited to the Institut d’Estudis Catalans.

- Catalan ships as `ca`. Until now `ca` was refused with `POLYTYPO_UNKNOWN_LOCALE`, so the text had to go through another locale. Measured: `Va dir: "Vam caminar - gairebé 3 km - fins a l'escola" i va marxar.` came back from `fr` as `Va dir : « Vam caminar — gairebé 3 km — fins a l’escola » i va marxar.`, with a space before the colon, spaces inside the guillemets and spaced dashes. `ca` gives `Va dir: «Vam caminar —gairebé 3 km— fins a l’escola» i va marxar.`: guillemets hugging the quotation, a closed-up dash around the inserted clause, a no-break space before `km`, and the apostrophe in `l’escola`.
- The data is cited to the Institut d’Estudis Catalans. Quotations take `«…»` with `“…”` inside, the ellipsis is the single character, and no space is added before `: ; ? !`. `%`, `‰`, `°C`, `km` and `kg` stay with the number, and `p. ex.` and compound titles such as `M. I. Sr.` are kept together. `l`, `d`, `m`, `t`, `s` and `n` are treated as elided forms, so an apostrophe that stands against inline markup, as in `l'<em>home</em>`, is not taken for a closing quotation mark. The punt volat in `col·legi` and `AL·LEGORIA` is left alone. The punctuation rules rest on the Institut’s `Manual d'estil`, because the `Ortografia catalana` has no punctuation chapter; the `Ortografia` supplies the apostrophe and the hyphen.
- Ranges such as `153-174` keep their hyphen, as the Manual prescribes. The Manual also allows a spaced hyphen between two multi-word elements. A single spaced hyphen is left alone; two in one sentence are read as a parenthetical dash: `De la plaça de Catalunya - plaça de la Bonanova - i tornem.` becomes `De la plaça de Catalunya —plaça de la Bonanova— i tornem.`. Pass `ca` or a region form such as `ca-ES` or `ca-AD`.

## 1.30.0 — 16 November 2026

The list of HTML elements polytypo leaves alone is now available to your own code.

- In `html` mode polytypo skips ten elements and everything inside them: `code`, `pre`, `kbd`, `samp`, `var`, `script`, `style`, `textarea`, `svg` and `math`. Until now, code that walked a document on its own, with its own parser, in a `.tsx` file or in a template, had to copy those names by hand and could not tell when they changed. All five packages now expose the same list, in the same order, as a value that cannot be modified: `SKIPPED_ELEMENTS` from `polytypo/html` in JavaScript, `polytypo.html.SKIPPED_ELEMENTS` in Python, `Polytypo::SKIPPED_ELEMENTS` in Ruby, `Polytypo::SKIPPED_ELEMENTS` in PHP and `polytypo.SkippedElements()` in Go.
- The list itself is unchanged and stays closed. Text you already run through polytypo comes back exactly as before; nothing in this release changes output.

## 1.29.0 — 16 November 2026

Albanian joins as the thirty-third locale, cited to the Academy of Sciences of Albania.

- Albanian ships as `sq`. Until now `sq` was refused with `POLYTYPO_UNKNOWN_LOCALE`, so the text had to go through another locale. Measured: `Ai tha: "Shkova - gati 3 km - në shtëpi dhe bleva 2 kg" dhe iku.` came back from `en-GB` as `Ai tha: ‘Shkova – gati 3 km – në shtëpi dhe bleva 2 kg’ dhe iku.`, with the quotation in single marks. `sq` gives `Ai tha: “Shkova – gati 3 km – në shtëpi dhe bleva 2 kg” dhe iku.`, with double marks, and single marks for a quotation inside a quotation.
- The data is cited to the Academy of Sciences of Albania: its punctuation rules (2002) call the high marks `“…”` and the low marks `«…»` equal in use and name the high ones as more common on a computer, so `sq` pins `“…”`. The dash around an inserted clause is spaced, and `sq` writes it as an en dash. The Academy’s spelling rules (1973) keep `km`, `kg`, `cm`, `dm`, `ha` and `km²` together with the number, so `sq` turns the space before them into a no-break space. It neither adds nor removes a space, and `%` and `‰` are left as typed. The paragraph sign `§` stays with its number.
- Ranges are not converted for `sq`: the 1973 spelling rules ask for a long dash in time spans and a hyphen in approximate quantities and numbers such as `5-6 ditë`, and the range rule cannot tell the two apart, so `1939-1944` stays as typed. Pass `sq` or a region form such as `sq-AL` or `sq-XK`.

## 1.28.0 — 15 November 2026

Norwegian Nynorsk joins as the thirty-second locale, cited to the Language Council of Norway.

- Norwegian Nynorsk ships as `nn`. Until now `nn` and `nn-NO` were refused with `POLYTYPO_UNKNOWN_LOCALE`, so the text had to go through another locale. Measured: `Ho sa: "Eg gjekk - nesten 3 km - heim og kjøpte 2 kg for 15 kr"` came back from `en-GB` with the quotation in single marks, `Ho sa: ‘Eg gjekk – nesten 3 km – heim og kjøpte 2 kg for 15 kr’`, and an ordinary space before `kr`. `nn` gives `Ho sa: «Eg gjekk – nesten 3 km – heim og kjøpte 2 kg for 15 kr»`, with guillemets and a no-break space before `kr`.
- `nn` carries exactly the rules of `nb`. The Language Council of Norway (Språkrådet) publishes one set of rules for quotation marks, dashes, ellipses and spaces and states no separate rule for either written standard; its Nynorsk pages give the same `«…»` with `‘…’` inside, the spaced en dash for an insertion, the unspaced en dash for a range and a space before `%`, `kr`, `km`, `kg`, `cm` and `°C`. It also shares `nb`'s one gap: the Council recommends a thin space where a double and a single quotation mark touch, and `nn` does not insert it.
- Pass `nn` or a region form such as `nn-NO`. `no` still resolves to `nb`, so pass Nynorsk text as `nn`.

## 1.27.0 — 15 November 2026

Norwegian Bokmål joins as the thirty-first locale, cited to the Language Council of Norway.

- Norwegian Bokmål ships as `nb`. Until now Norwegian text had to be skipped or run through a foreign locale, and the second has a cost. Measured: `Han sa: "Hun sa 'ja' til meg" - tydeligvis - og gikk.` came back from `en-GB` as `Han sa: ‘Hun sa “ja” til meg’ – tydeligvis – og gikk.`, with English marks and the nesting inverted. `nb` gives `Han sa: «Hun sa ‘ja’ til meg» – tydeligvis – og gikk.`: the guillemets `«…»` at the first level, single quotes `‘…’` inside, no space inside the marks, and an en dash with spaces.
- The Language Council of Norway (Språkrådet) calls the guillemets and the doubled-comma form equally correct, so `nb` pins `«…»`: the Council lists it first and reports it as the computer standard. The quote forms `“…”`, `„…“` and `»…«` typed by the author are converted to `«…»`. The Council also allows `’…’` and `‹…›` for a quotation inside a quotation and recommends a thin space where a double and a single mark touch; `nb` uses `‘…’` and does not insert that space.
- Ranges take the en dash without spaces, as in the Council’s `kapitlene 2–10` and `opningstid: 9–19`. With the opt-in `ranges` rule, `2-10` becomes `2–10`; the rule joins the dash to its numbers so the range cannot break across lines. A year range with an abbreviated end such as `1349-54` is left as typed.
- An ellipsis before `?` or `!` becomes the ellipsis character with the terminal mark after it, `Er det nå…?`, because the Council writes the dots first.
- A no-break space is put between a number and `%`, `kr`, `km`, `kg`, `cm` and `°C`. Measured: `15kr og 50%` comes back from `en-GB` unchanged and from `nb` as `15 kr og 50 %`, with no-break spaces. The Council states the space for all of them and a fixed space for `%`; `nb` follows it and inserts the space where it is missing. Single-letter units such as `m` and `g`, and `min`, are left alone, because they are also common words. `§`, `$` and abbreviations such as `f.eks.` and `m.a.o.` are left as typed: the sources do not say their spaces are non-breaking, and the abbreviations carry no inner space.
- Pass `nb`, `no` or a region form such as `nb-NO` or `no-NO`; `no` resolves to `nb`. Nynorsk (`nn`) is not supported and is refused with `POLYTYPO_UNKNOWN_LOCALE`, as before.

## 1.26.0 — 14 November 2026

Danish joins as the thirtieth locale, cited to the Danish Language Council.

- Danish ships as `da`. Until now Danish text had to be skipped or run through a foreign locale, and the second has a cost. Measured: `Han sagde: "Hun sagde 'ja' til mig" - tydeligvis - og gik.` came back from `en-GB` as `Han sagde: ‘Hun sagde “ja” til mig’ – tydeligvis – og gik.`, with English marks and the nesting inverted. `da` gives `Han sagde: »Hun sagde ›ja‹ til mig« – tydeligvis – og gik.`: the guillemets `»…«` at the first level, `›…‹` inside, no space inside the marks, and an en dash with spaces.
- The Danish Language Council’s spelling rules name two principal forms, `»…«` and the double-quote form, and rank neither. `da` pins `»…«`: the rules list it first, every direct-speech example in them uses it, and the Folketingstidende guide uses it throughout its chapter on quotation marks. The quote forms `”…”`, `„…“` and `«…»` typed by the author are converted to `»…«`; `«…»`, the reversed pair, is not attested as Danish in the sources read.
- An ellipsis before `?` or `!` becomes the ellipsis character with the terminal mark after it, `Er det nu…?`, because the Council writes the dots first. A run of four dots is collapsed to the ellipsis character, although the Council allows it as a longer pause.
- Ranges keep the hyphen. The Council writes `mandag-fredag 9-16` and `200-300 deltagere` with a plain hyphen and no spaces, so `da` has no range dash and the `ranges` rule leaves `9-16` and `1986-1989` as typed.
- A no-break space is put between a number and `%`, `kr`, `€`, `km`, `kg`, `cm` and `ha`. Measured: `15kr og 50%` comes back from `en-GB` unchanged and from `da` as `15 kr og 50 %`, with no-break spaces. The Council recommends the space before `%`; `da` follows it and inserts it where it is missing. `15 kr.` is bound as well. Single-letter units such as `m` and `g` are left alone, because they are also common words. `°C` is left as typed: the Council entry that was read covers only angles.
- Danish abbreviations such as `f.eks.`, `bl.a.` and `dvs.` carry no inner space, so there is nothing to bind inside them. `nr.`, `s.`, `kl.` and `§` are followed by a space in the sources, but none of them says the space is non-breaking, so they are left as typed.
- Pass `da` (or a region form such as `da-DK`). Script-tagged identifiers are refused with `POLYTYPO_UNKNOWN_LOCALE`, as before.

## 1.25.0 — 14 November 2026

Estonian joins as the twenty-ninth locale, cited to the Institute of the Estonian Language.

- Estonian ships as `et`. Until now Estonian text had to be skipped or run through a foreign locale, and the second has a cost. Measured: `Ta ütles: "Mul on 'tõsi' siin" - nähtavasti - ja läks.` came back from `en-GB` as `Ta ütles: ‘Mul on “tõsi” siin’ – nähtavasti – ja läks.`, with English marks and the nesting inverted. `et` gives `Ta ütles: „Mul on „tõsi“ siin“ – nähtavasti – ja läks.`: the low-opening pair `„…“` at both levels, no space inside, and an en dash with spaces.
- The closing mark is the 66-shaped `“`, not `”`. The Institute of the Estonian Language records that the 2013 spelling dictionary dropped the `„…”` form of 2006, so `„…”` typed by the author is converted to `„…“`, as is `«…»`, which the Institute ranks second.
- Both quotation levels use the same pair, so when the inner mark touches the outer one, as in `"Ta ütles 'jah'"`, the engine declines the pair: the text is left as typed or converted only in part.
- An ellipsis after `?` or `!` keeps its three dots and becomes the ellipsis character, `midagi?…`, because the Institute’s own examples keep the dots there. Estonian philological omission marks of two or four dots are a different mark; a run of four dots is still collapsed to the ellipsis character.
- With the `ranges` rule on, a numeric range is closed up with an en dash and no-break joiners either side, `30–35`. Ranges of dotted ordinals are not recognised.
- A no-break space is put between a number and `€`, `km`, `kg`, `cm`, `ha` and `°C`. Measured: `15€` comes back from `en-GB` unchanged and from `et` as `15 €` with a no-break space. `%` and `‰` are written closed up to the number, so a space before them is removed; the Institute’s guide tolerates the space in specialised texts, and `et` removes it there too. Single-letter units such as `m`, `g` and `a` are left alone, because they are also common words, so `4 m` and `2005. a` stay unbound.
- Estonian abbreviations such as `k.a`, `v.a` and `e.m.a` carry no inner space, so there is nothing to bind inside them. `nr`, `lk`, `§` and initials are separated by a space in the sources, but none of them says the space is non-breaking, so they are left as typed.
- Pass `et` (or a region form such as `et-EE`). Script-tagged identifiers are refused with `POLYTYPO_UNKNOWN_LOCALE`, as before.

## 1.24.0 — 14 November 2026

Latvian joins as the twenty-eighth locale, cited to the Latvian State Language Centre.

- Latvian ships as `lv`. Until now Latvian text had to be skipped or run through a foreign locale, and the second has a cost. Measured: `Viņš teica: "Tā ir 'citāta' no grāmatas" - protams - un aizgāja.` came back from `en-GB` as `Viņš teica: ‘Tā ir “citāta” no grāmatas’ – protams – un aizgāja.`, the English marks and the nesting inverted. `lv` gives `Viņš teica: “Tā ir “citāta” no grāmatas” – protams – un aizgāja.`: the round pair `“…”` for both levels, no space inside, and an en dash with spaces.
- The Latvian Language Expert Commission accepts a low or a high opening mark and names no closing mark for the low one. The only complete pair attested is the round pair of the State Language Centre’s handbook, so that pair is the one `lv` writes; `„…”` and `«…»` typed by the author are converted to it.
- Both quotation levels use the same pair, so when the inner mark touches the outer one, as in `"Tā ir 'citāta'"`, the engine declines the pair: the text is left as typed or converted only in part.
- An ellipsis after `?` or `!` keeps its three dots and becomes the ellipsis character, `Ko gan viņš pateiks?…`, because the handbook writes `?...` and states no two-dot rule.
- With the `ranges` rule on, a numeric range is closed up with an en dash and no-break joiners either side, `30–35`. Ranges of dotted ordinals such as `2005.–2007.` are not recognised.
- No-break spaces are put between a number and `%`, `€`, `EUR`, `km` and `°C`, inside `u. c.`, `u. tml.` and `š. g.`, and between `Nr.` and a number. Measured: `Maksā 10 % jeb 21 €, u. c.` comes back from `en-GB` as `Maksā 10% jeb 21 €, u. c.`, the percent sign closed up and the other spaces ordinary, and from `lv` with a no-break space in all three places. Single-letter units such as `t`, `m` and `g` are left alone, because they are also common words. Initials are bound to the surname, as the Commission states, so `J. Kalniņš` gets a no-break space after the initial. The accepted cost: a lone capital before a full stop is read as an initial even at a sentence boundary, so `plānu B. Tad aizgāju.` also gets one. One-letter prepositions, `§` and hyphenated forms are not bound, since no source gives a rule for them.
- Pass `lv` (or a region form such as `lv-LV`). Script-tagged identifiers are refused with `POLYTYPO_UNKNOWN_LOCALE`, as before.

## 1.23.1 — 13 November 2026

In HTML, a closing tag with nothing to close no longer changes how the text around it is typeset in the JavaScript package.

- A stray end tag such as the `</span>` in `<p>The dogs'</span> bones.</p>` is ignored by every HTML parser, but it is still markup. The Python, Ruby, Go and PHP packages already read the text on each side of it as two pieces with a boundary between them. The JavaScript package read it as one piece with the tag inside it, so the apostrophe in `dogs'` was not seen as ending a word and stayed straight. The spec now says so in words (`modes.md` §3.6), pins it with fixtures, and the JavaScript package follows it: a tag the parser ignores, whether an end tag with no open element, a repeated `<body>` or `<html>`, or `</>`, is outside every piece of text. Text between well-formed tags, and every attribute, comes out as before.
- Only text that sat next to such a tag can change, and only in the JavaScript package. The other four packages, and every document with no ignored tag, give the same output as 1.23.0.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `en-US` | `html` | `<p>The dogs'</span> bones.</p>` | `<p>The dogs'</span> bones.</p>` | `<p>The dogs’</span> bones.</p>` |

## 1.23.0 — 12 November 2026

In HTML, the line break between two blocks is now read as a line break, so the `quote-punctuation` rule works across pretty-printed paragraphs.

- In `html` mode a text node holding only whitespace and a line break, such as the newline between `</p>` and `<p>`, used to be read as a piece of text with a boundary on each side. It is now read as what it is, a line break between two blocks, the way `text` mode reads the same lines. Nothing changes for markup with no line break between the blocks (`</p><p>`) or with only spaces between them. The visible effect is on rules that look across the gap: with `quote-punctuation` on in `en-US`, `<p>She said "hello".</p>` followed by a line break and `<p>Next.</p>` now gives `“hello.”`, where it used to leave the full stop outside. The same holds for an HTML block inside Markdown and for a line break at the very end of a document: `<p>She said "hello".</p>` followed by a line feed now moves the full stop too. Every other `html` and `markdown` fixture of 1.22 gives the same output.
- The accepted cost: a line of its own that holds only a spaced hyphen between two line breaks is now left as typed, as `text` mode leaves it, where it used to become a dash.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `en-US` | `html` | `<p>Done.</p>
<p> - </p>
<p>Next.</p>` | `<p>Done.</p>
<p>—</p>
<p>Next.</p>` | `<p>Done.</p>
<p> - </p>
<p>Next.</p>` |

## 1.22.0 — 11 November 2026

Numbers and units are now spaced the way each locale writes them, so `50%` and `50 %` give the same result.

- The `nbsp` rule used to bind a number to a unit only when you had already typed a space. It now decides the form itself, per locale. In `en-US`, `5kg` becomes `5 kg` with a no-break space and `50 %` becomes `50%`; in `de-DE`, `20km` becomes `20 km` and `50%` becomes `50 %`; in `ru` the percent sign is written closed and `20°C` gets its space. Where a locale’s sources allow both forms, the locale picks the closed one, so one author’s text no longer comes out half spaced and half closed. The locale data gained two lists beside `beforeUnits`: `spacedUnits`, where a no-break space is inserted or kept, and `closedUnits`, where the space is removed.
- The accepted cost: the rule now inserts and deletes a space, not only converts one. It acts on a unit only when it directly follows a number and is not a letter-led word, and it leaves alone a range dash (`15–20%`), a product (`2 x 3kg`) and a modulo (`7 % 3`). A bare `°` stays closed, and single-letter units such as `m` are only converted, never inserted, because `5m` is not reliably a unit. Text that wrote a closed `50 %` on purpose in a locale that closes the percent sign is now closed.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `en-US` | `text` | `It weighs 5kg.` | `It weighs 5kg.` | `It weighs 5⍽kg.` |
| `en-US` | `text` | `The battery is at 50 %.` | `The battery is at 50⍽%.` | `The battery is at 50%.` |
| `de-DE` | `text` | `Es sind 20km und 50%.` | `Es sind 20km und 50%.` | `Es sind 20⍽km und 50⍽%.` |
| `ru` | `text` | `Скидка 50 %, температура 20°C.` | `Скидка 50⍽%, температура 20°C.` | `Скидка 50%, температура 20⍽°C.` |
| `en-GB` | `text` | `It is 21 °C.` | `It is 21⍽°C.` | `It is 21°C.` |

## 1.21.0 — 11 November 2026

A new rule, off by default, moves a comma or full stop inside the closing quotation mark in American English.

- The `quote-punctuation` rule follows the American convention: a comma or full stop that comes right after a closing quotation mark goes inside it. With the rule on in `en-US`, `She said "hello", then left.` becomes `She said “hello,” then left.`, and `He called it "done". Then he left.` becomes `He called it “done.” Then he left.` The rule is off by default, so your output does not change until you turn it on with `rules: { "quote-punctuation": true }`. It works in `text`, `html`, `markdown` and `yaml` modes. Every other locale, `en-GB` included, is left exactly as typed; the locale data gained a `quotes.punctuationPlacement` field, `inside` for `en-US` and `none` elsewhere.
- The accepted cost: the rule moves the mark whenever a letter, then the closing quote, then the comma or full stop is followed by a space or the end of the text, and it cannot tell a quotation from a name or a literal value. `Set it to "strict".` becomes `Set it to “strict.”` even where the full stop ends the sentence rather than the quoted word. It leaves the mark alone after a digit (`"Route 66".` stays as typed), before a letter, and for the other punctuation marks.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `en-US` | `text` | `She said "hello", then left.` | `She said “hello”, then left.` | `She said “hello,” then left.` |
| `en-US` | `text` | `He called it "done". Then he left.` | `He called it “done”. Then he left.` | `He called it “done.” Then he left.` |
| `en-US` | `text` | `Set it to "strict".` | `Set it to “strict”.` | `Set it to “strict.”` |

## 1.20.1 — 7 November 2026

No change to output: the Serbian locale’s citation now states what it does with the percent sign.

- The `sr` data note for 1.20.0 said that neither a closed nor a spaced percent sign was pinned. It now says what happens: Serbian print closes it up, so `96%` stays `96%`, and a space typed before `%` is left as typed. Output of every locale is byte-identical to 1.20.0. The release exists only because a spec version cannot be edited after it is tagged.

## 1.20.0 — 6 November 2026

Serbian text keeps a number and its unit on one line.

- Until now `sr` left every space alone, so `Тежи 3 kg, 20 cm и 5 mm.` could break between `3` and `kg`. A space between a number and `kg`, `cm`, `mm` or `°C` is now a no-break space, and `Било је 25 °C у хладу.` keeps `25 °C` together. The source is the national metrology authority’s rules for writing units (DMDM), which put a space between the number and the symbol and forbid carrying the symbol alone to a new line.
- The authority is not a language body, so this is the same kind of evidence as for Croatian and Bulgarian. Single-letter units are left out, as there. `km` and `min` are not in the source’s examples and are not changed; `%` is not changed either, because the international SI brochure puts a space before it while Serbian print closes it up, and no Serbian norm was read. A space is only made non-breaking, never added: `5km` stays `5km`.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `sr` | `text` | `Тежи 3 kg, 20 cm и 5 mm.` | `Тежи 3 kg, 20 cm и 5 mm.` | `Тежи 3⍽kg, 20⍽cm и 5⍽mm.` |
| `sr` | `text` | `Било је 25 °C у хладу.` | `Било је 25 °C у хладу.` | `Било је 25⍽°C у хладу.` |
| `sr` | `text` | `Прешао је 5 km за 40 min.` | `Прешао је 5 km за 40 min.` | `Прешао је 5 km за 40 min.` |
| `sr` | `text` | `Остало је 50 % и 99,90 €.` | `Остало је 50 % и 99,90 €.` | `Остало је 50 % и 99,90 €.` |

## 1.19.0 — 3 November 2026

Greek parenthetical dashes are converted: an em dash with a space outside the pair, none inside.

- Until now `el` left a spaced hyphen or a double hyphen alone, so `Περπατήσαμε -- σχεδόν 3 χλμ -- και το βρήκαμε κλειστό.` came back unchanged. It now comes back as `Περπατήσαμε —σχεδόν 3 χλμ— και το βρήκαμε κλειστό.`, and `Το σχέδιο - αν υπάρχει - αποτυγχάνει.` as `Το σχέδιο —αν υπάρχει— αποτυγχάνει.`. This is the form the Greek edition of the EU Interinstitutional Style Guide describes: an em dash, a space before the first and after the second, none inside. A pair typed closed up or with spaces inside is brought to the same form, and a pair already written that way is left as typed.
- The em dash follows that guide. The state school grammar appears to use an en dash in the same role; the two sources disagree and none of them ranks the other, so the cited one was chosen.
- The rule works as it does for Spanish since 1.18.0: it converts a sentence only when that sentence holds exactly two dashes, and leaves the rest as typed. A lone spaced hyphen such as `Αθήνα - η πρωτεύουσα της Ελλάδας.` is not touched. The accepted cost, not measured on a Greek corpus: a list of exactly three items joined by spaced hyphens is read as a pair, so `Αθήνα - Θεσσαλονίκη - Πάτρα` becomes `Αθήνα —Θεσσαλονίκη— Πάτρα`. Numeric ranges are still not touched in Greek.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `el` | `text` | `Το σχέδιο - αν υπάρχει - αποτυγχάνει.` | `Το σχέδιο - αν υπάρχει - αποτυγχάνει.` | `Το σχέδιο —αν υπάρχει— αποτυγχάνει.` |
| `el` | `text` | `Περπατήσαμε -- σχεδόν 3 χλμ -- και το βρήκαμε κλειστό.` | `Περπατήσαμε -- σχεδόν 3 χλμ -- και το βρήκαμε κλειστό.` | `Περπατήσαμε —σχεδόν 3 χλμ— και το βρήκαμε κλειστό.` |
| `el` | `text` | `Αθήνα - η πρωτεύουσα της Ελλάδας.` | `Αθήνα - η πρωτεύουσα της Ελλάδας.` | `Αθήνα - η πρωτεύουσα της Ελλάδας.` |
| `el` | `text` | `Αθήνα - Θεσσαλονίκη - Πάτρα` | `Αθήνα - Θεσσαλονίκη - Πάτρα` | `Αθήνα —Θεσσαλονίκη— Πάτρα` |

## 1.18.0 — 2 November 2026

Spanish parenthetical dashes are written the way the DPD describes them: a space outside the pair, none inside.

- Since 1.17.1 `es` gave a spaced hyphen or double hyphen an em dash with a space on each side of every dash, which left spaces inside the pair that the DPD of the RAE and ASALE does not allow. Measured on 1.17.5: `El plan - si existe - fracasa.` came back as `El plan — si existe — fracasa.`. It now comes back as `El plan —si existe— fracasa.`, and `Caminamos -- casi 3 km -- y estaba cerrada.` as `Caminamos —casi 3 km— y estaba cerrada.`. A pair typed closed up, `El plan—si existe—fracasa.`, or with spaces inside, `Llegó — por fin — a casa.`, is brought to the same form, and a pair already written `Llegó —por fin— a casa.` is left as typed.
- The rule can only tell which dash opens and which closes by counting, so it converts a sentence only when that sentence holds exactly two dashes. Anything else is left as typed: a lone spaced hyphen such as `Madrid - la capital de España.` (1.17.5 turned it into `Madrid — la capital de España.`, which the DPD does not describe), a sentence with two or more pairs, a pair split by a full stop followed by a space such as `p. ej.`, a pair split by a line break, and any sentence that also holds a dialogue dash such as `—Hola —dijo—.`. A sentence ends at `.`, `?`, `!` or `…` followed by a space.
- The accepted cost, measured on 24,945 sentences from 50 long articles of the Spanish Wikipedia. The 202 sentences that carried a typed pair were not changed in their dashes. With the pair retyped as spaced hyphens, the form it was written in was restored in 94 of the 95 sentences the sample could settle. Against that, 18 of the 194 sentences with a spaced hyphen and no em dash were converted, and most of those are lists, not asides: `vía Echternach - Larochelle - Mersch` became `vía Echternach —Larochelle— Mersch`, and 12 of the 18 came from the itineraries of one article. A list of exactly three items joined by spaced hyphens is read as a pair.
- Greek is unchanged. Its source asks for the same spacing, but the sources disagree on whether the dash is an em or an en dash, and that is not settled. Numeric ranges and compounds are not touched, as before.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `es` | `text` | `El plan - si existe - fracasa.` | `El plan — si existe — fracasa.` | `El plan —si existe— fracasa.` |
| `es` | `text` | `Caminamos -- casi 3 km -- y estaba cerrada.` | `Caminamos — casi 3⍽km — y estaba cerrada.` | `Caminamos —casi 3⍽km— y estaba cerrada.` |
| `es` | `text` | `Madrid - la capital de España.` | `Madrid — la capital de España.` | `Madrid - la capital de España.` |
| `es` | `text` | `Madrid - Barcelona - Sevilla` | `Madrid — Barcelona — Sevilla` | `Madrid —Barcelona— Sevilla` |
| `es` | `text` | `Juan - mi primo - llegó y - según dicen - durmió.` | `Juan — mi primo — llegó y — según dicen — durmió.` | `Juan - mi primo - llegó y - según dicen - durmió.` |

## 1.17.5 — 2 November 2026

Deleting a space no longer creates a task-list marker or a footnote reference in `markdown` mode.

- A space inside square brackets is deleted, and when what was left read as `[x]` or `[^label]`, a Markdown parser with the GFM extensions read it as structure. Measured on 1.17.4 (`en-GB`, `markdown`): `- [ x] item` came back as `- [x] item`, a checked task-list item; `- [x ] item` did the same from the other side; `- [  ] item` came back as `- [ ] item`, an unchecked one; `a [ ^1] b` came back as `a [^1] b`, a footnote reference when a definition `[^1]: …` exists. These deletions are now left unmade. The same deletion in `[ word ]` or `( x )` still happens. `text`, `html` and `yaml` modes are unchanged.
- `polytypo-python` read an unmatched `[…]` as two boundaries instead of text, so spaces inside brackets that match no definition were never tightened. Measured on 1.17.4 (`en-GB`, `markdown`): `a [ word ] b` came back as `a [ word ] b`. It now comes back as `a [word] b`, as it already did in the other packages.
- The accepted cost: the check looks at the shape, not at the document, so `a [ x] b` in the middle of a sentence keeps its space although no list item is there, and so do `[ x ]`, `[ ^1]` and `[  ]` in prose. A footnote label that holds an inline element, such as `[^*a*b ]`, is not recognised and is still tightened.

## 1.17.4 — 30 October 2026

Deleting a space no longer creates a backslash escape or a character reference in `markdown` and `html` modes.

- A space before punctuation is deleted, and when the character before it was a backslash or the start of a character reference, the text that came back read differently. Measured on 1.17.3 (`en-GB`, `markdown`): `foo\ , bar` came back as `foo\, bar`, where the backslash now escapes the comma and the text renders without it; `AT&amp ;T` came back as `AT&amp;T`, which renders as `AT&T`. In `html`, `<p>a &hellip ;b</p>` came back as `<p>a &hellip;b</p>`, which renders as `a …b`. These deletions are now left unmade; the same deletion beside ordinary text still happens. `text` and `yaml` modes are unchanged.
- The Go and Ruby packages also read a backslash escape as ordinary text, so a rule could act on the escaped character. Measured on 1.17.3: in Ruby `it\'s fine` came back as `it\’s fine` and `"x \" y"` (`en-GB`) as `‘x \’ y"`; in Go `x\--y` came back as `x\ – y`. An escaped character, and a character reference the parser recognises, is now left as typed in `markdown` mode in both.
- The accepted costs: the check looks at the shape of a reference (`&`, letters or digits, `;`), not at the list of names, so `AT&T ;x` keeps its space in `en-US` although `&T;` is no reference; a space after a literal backslash and before punctuation is kept, also inside an HTML block in a Markdown document, where the backslash is not an escape.

## 1.17.3 — 29 October 2026

No change in output: the test files for `en-US`, `de-DE` and `fr` were tidied.

- Housekeeping release. The conformance fixtures for `en-US`, `de-DE` and `fr` were reformatted with the project’s code formatter: short lists now sit on one line and long ones are wrapped. Every case, every input and every expected output is the same, and so is each rule and each mode. Text you run through polytypo comes out exactly as it did on 1.17.2.

## 1.17.2 — 28 October 2026

Markdown mode no longer changes how a document parses: unpaired `*`, `_` and `~`, bare web addresses and reference links are left alone where a fix would alter them.

- In `markdown` mode three kinds of edit could make the output parse differently from the input. Measured on 1.17.1: `see booking._ , emails.booking_ here` (`en-GB`) came back as `see booking._, emails.booking_ here`, and the two underscores now formed emphasis that the text never had. `x _ -- y_` in `en-US` and a double asterisk before `!` in `fr` did the same. These edits are now left unmade when they would change whether a space stands beside an unpaired `*`, `_` or `~`. The same edit beside ordinary text is still made.
- A quotation mark, an apostrophe or `...` directly after a bare web address (`http://`, `https://`, `www.`) was converted to a character that the parser then read as part of the link. Measured on 1.17.1: `Visit "https://example.com/a" now` became `Visit ‘https://example.com/a’ now`, and the link address ended in ’. The address and everything attached to it, up to the next space, is now left as typed, and so is a pair of quotation marks around it. A spaced hyphen after the address still becomes the locale’s dash; a dash that would remove the space after the address, and the no-break space before `:`, `;`, `!` or `?` in `fr`, are left as typed.
- The text of a shortcut or collapsed reference link, `[Smith's book]` or `[Smith's book][]` with its definition `[Smith's book]: …`, is the label that is matched against the definition. Converting its apostrophe made it match nothing, and the link disappeared. The text, the alt text of such an image, and the labels of footnote references and definitions are now left as typed. Brackets that match no definition, and the text of a full reference `[text][ref]`, are processed as before.
- The accepted costs: the check looks at whether a space is beside the character, not at the full rules for emphasis, so it also leaves alone an edit that would have been harmless (`«~25` in `fr` keeps its tight form); text that matched no definition and matches one after conversion (`[it's]` with `[it’s]: …` elsewhere) becomes a link. `text` and `html` modes are unchanged.

## 1.17.1 — 27 October 2026

Spanish text gets its parenthetical dashes: a hyphen or double hyphen between spaces becomes an em dash.

- Until now `es` left a typed `-` or `--` between spaces exactly as it was. Measured on 1.16.0: `El plan - si existe - fracasa.` and `Caminamos -- casi 3 km -- y estaba cerrada.` came back unchanged. `es` now gives `El plan — si existe — fracasa.` and `Caminamos — casi 3 km — y estaba cerrada.`, with an em dash (U+2014) as the DPD of the RAE and ASALE describes the raya.
- The spacing is an approximation, and this is the accepted cost. The DPD writes the pair closed up on the inside and spaced on the outside, `Llegó —por fin— a casa`. Locale data can only say “a space on both sides of every dash” or “on neither”, so the output carries spaces inside the pair that the DPD does not allow. Text already written in the DPD form, `Llegó —por fin— a casa.`, and dialogue lines such as `—Hola —dijo—. ¿Qué tal?` are left as typed.
- Two more inputs change that the norm would write differently. A tight pair, `El plan—si existe—fracasa.`, becomes `El plan — si existe — fracasa.`. A single spaced hyphen, `Madrid - la capital de España.`, becomes `Madrid — la capital de España.`, although the DPD does not use the raya between subject and predicate.
- Numeric ranges and compounds are not touched: `las páginas 23-45` and `hispano-árabe` stay as typed, because the DPD writes both with the hyphen. Greek is the other locale the spacing limit affects, and its dashes are unchanged.

## 1.16.0 — 25 October 2026

Lithuanian joins as the twenty-seventh locale, cited to the Lithuanian punctuation rules published with the approval of the State Commission of the Lithuanian Language.

- Lithuanian ships as `lt`. Until now Lithuanian text had to be skipped or run through a foreign locale, and the second has a cost. Measured: `Jis pasakė: "Tai 'citata' iš knygos" - žinoma - ir išėjo.` came back from `en-GB` as `Jis pasakė: ‘Tai “citata” iš knygos’ – žinoma – ir išėjo.`, the English marks and the nesting inverted. `lt` gives `Jis pasakė: „Tai „citata“ iš knygos“ – žinoma – ir išėjo.`: the low-high pair `„…“` for both levels, as Lithuanian prints it, no space inside, and an en dash with spaces.
- Both quotation levels use the same pair, so when the inner mark touches the outer one, as in `"Tai 'citata'"`, the engine declines the pair: the text is left as typed or converted only in part. Lithuanian writes the colliding closing marks once, which locale data cannot express.
- After `?` or `!` an ellipsis is written with two dots, as in `Ką pasakysiu?..`. Two inputs the norm treats differently come out the same way: `?!...` becomes `?!..` where the norm gives `?!.`, and `!!!...` becomes `!!!..` where the norm keeps three dots.
- With the `ranges` rule on, a numeric range is closed up with an en dash and no-break joiners either side, `1999–2000 m.`. A range whose members are already joined by a dash, `2010–2011 – 2012–2013`, is left as it is.
- No-break spaces are put between a number and `%`, `proc.`, `°C`, `kg`, `km`, `cm`, `mm`, `EUR`, `Eur`, `€`, `mln.`, `val.`, `min.`, `m.` and `d.`, inside `t. y.`, `t. t.` and `š. m.`, and after `§`. These come from the style guides of the European Commission and of Vilnius University, which state the intent; the rules consulted give no no-break rule. Single-letter units such as `m` are left alone, because they are also common words. Initials, which the same guides bind, are left alone as a house-style rule only; one-letter prepositions and hyphenated forms are not bound, since no source gives a rule for them.
- Pass `lt` (or a region form such as `lt-LT`). Script-tagged identifiers are refused with `POLYTYPO_UNKNOWN_LOCALE`, as before.

## 1.15.0 — 24 October 2026

Slovenian joins as the twenty-sixth language, cited to the Slovenski pravopis of the Slovenian Academy of Sciences and Arts.

- Slovenian ships as `sl`. Until now Slovenian text had to be skipped or run through a foreign locale, and the second has a cost. Measured: `Rekel je: "To je 'citat' iz knjige" - seveda - in odšel.` came back from `en-GB` as `Rekel je: ‘To je “citat” iz knjige’ – seveda – in odšel.`, the English marks and the nesting inverted. `sl` gives `Rekel je: »To je ›citat‹ iz knjige« – seveda – in odšel.`: `»…«` for the first level, the single mark `›…‹` for the second, no space inside, and an en dash with spaces. Text that already carries `»…«`, or the guillemets the other way round, or the low-high pair `„…“`, comes out in the same form.
- With the `ranges` rule on, a numeric range is closed up with an en dash and no-break joiners either side, `vojna 1941–1945`, as the Pravopis writes it.
- No-break spaces are put between a number and `%`, `‰`, `€`, `°C`, `kg` or `km`, inside `t. i.`, and after `§`. The `‰`, `€` and `§` bindings come from the draft of the next Pravopis, not from the edition in force, which shows only the spaced form. Single-letter units such as `m` are left alone, because they are also common words and initials. One-letter prepositions are not bound, and no hyphenated form is protected: the Pravopis gives no rule for either.
- The Pravopis prescribes `»…«` for print and assigns the low-high pair `„…“` to handwriting; the choice of `›…‹` for the second level is a pick among forms the Pravopis lists, since its own example nests other marks. An ellipsis stays breakable after an author’s space; the draft’s advice to bind it is not adopted, because it would break an ellipsis inside a word.
- Pass `sl` (or a region form such as `sl-SI`). Script-tagged identifiers are refused with `POLYTYPO_UNKNOWN_LOCALE`, as before.

## 1.14.0 — 24 October 2026

Serbian joins as the twenty-fifth language, cited to the Pravopis of Matica srpska as analysed in a University of Belgrade monograph.

- Serbian ships as `sr`. Until now Serbian text had to be skipped or run through a foreign locale, and the second has a cost. Measured: `Рекао је: "Ово је 'цитат' из књиге" - наравно - и отишао.` came back from `en-GB` as `Рекао је: ‘Ово је “цитат” из књиге’ – наравно – и отишао.`, the nesting inverted and the native marks gone. `sr` gives `Рекао је: „Ово је ’цитат’ из књиге” – наравно – и отишао.`: `„…”` for the first level, the single mark `’…’` for the second, no space inside, and an en dash with spaces. The Latin spelling gets the same marks, because no rule found depends on the script.
- With the `ranges` rule on, a numeric range is closed up with an en dash and no-break joiners either side, `рат 1941–1945`. The accepted cost: a range whose members have several words is spaced in the Pravopis (`рат 6. IV 1941 – 9. V 1945`), and locale data cannot tell the two apart.
- What Serbian does not do, because no source consulted says it: no no-break space is put between a number and a unit or percent sign, after one-letter words, or inside initials, and no hyphenated form is protected. The Pravopis itself is a paid text and was read through a University of Belgrade monograph on Serbian punctuation, so the quotation marks and dashes rest on that analysis. The Pravopis prescribes `„…”`; the dictionaries of Matica srpska and of the Serbian Academy use `„…“`, and `sr` follows the Pravopis.
- Pass `sr` (or a region form such as `sr-RS`). `sr-Latn` and `sr-Cyrl` are refused with `POLYTYPO_UNKNOWN_LOCALE`, as every script-tagged identifier already is.

## 1.13.0 — 22 October 2026

`protect` names the parts of a string polytypo must not touch, so template literals and ICU messages keep their context.

- `transform` and `analyze` in `text` mode take a `protect` option: a list of `{ start, end }` ranges of the input, in code points, `[start, end)`, that are never edited and that the rules read as content. Until now a string with interpolation had to be split at every hole and each fragment run alone, which loses the neighbour on the far side. Measured: the fragment ` - Rules` after `${x}` came back unchanged in `en-US` and `en-GB`; the whole literal `${x} - Rules` with `protect: [{ start: 0, end: 4 }]` comes back `${x}—Rules` in `en-US` and `${x} – Rules` in `en-GB`, as the unsplit string does.
- It covers ICU MessageFormat, where an apostrophe next to a brace is an escape. `a '{b}' c` in `en-GB` came back `a ‘{b}’ c`, which is a placeholder between curly quotes and not the literal text `{b}`. With `protect: [{ start: 2, end: 7 }]` over `'{b}'` it comes back unchanged, and the text around it is still typeset. There is no `icu` mode; you mark the ranges and polytypo reads no host syntax.
- Offsets are Unicode code points, not UTF-16 units and not bytes, so an emoji before a hole does not shift them. The list must be ascending and non-overlapping, an empty range or one past the end of the input is refused, and so is a non-empty `protect` in `html`, `markdown` or `yaml` mode, all with `POLYTYPO_INVALID_OPTION`. An empty list is the same as no option. The protected text is returned exactly as written.
- The accepted cost: text next to a hole converts less than the same text would unsplit, never more. A character polytypo would insert beside the hole is not written, so `Bonjour ${name}!` in `fr` stays as typed where the unprotected string gets a narrow no-break space before the `!`, and `${a}--${b}` in `de-DE` stays `--` where the unprotected string becomes `${a} – ${b}`. A hole that contains a line break counts as a line break to the rules, so a dash after `x ${\n y\n}` is left alone.
- Running the output through again is a fixed point only if you move the ranges to where the edits left them: `...` becoming `…` shortens the text before a hole. `transform` does not return the moved ranges.
- `analyze` reported the end of a change beside a skipped element too far on. In `html` mode `<p>x--<code>cc</code>y</p>` in `en-US` reported the `--` as offsets 4 to 21, running across the `<code>` element; it now reports 4 to 6. The same applies in `markdown` and `yaml` mode, and to a change beside a protected range. `transform` output is unchanged.

## 1.12.0 — 21 October 2026

Romanian, Hungarian, Bulgarian and Croatian join, taking polytypo to twenty-four languages, each cited to its national orthography.

- Romanian ships as `ro`, cited to the Academia Română’s Îndreptar (ÎOOP6) and DOOM3. Until now Romanian text had to be skipped or run through a foreign locale, and the second has a cost. Measured: `Ea a spus: "Citește 'Luceafărul' acum" - sigur - și a plecat.` came back from `en-GB` as `Ea a spus: ‘Citește “Luceafărul” acum’ – sigur – și a plecat.`, the nesting inverted and the native marks gone. `ro` gives `Ea a spus: „Citește «Luceafărul» acum” – sigur – și a plecat.`: `„…”` for the first level, the guillemets `«…»` for the second, no space inside, and an en dash with spaces. `km`, `kg`, `cm`, `mm`, `km/h` and `°C` after a number, `art.` and `nr.` before one, and a single initial before a surname get a no-break space.
- Hungarian ships as `hu`, cited to A magyar helyesírás szabályai (AkH12). Measured: `Azt mondta: "olvasd az 'Egri csillagok'-at" - biztosan - és elment.` came back from `en-GB` as `Azt mondta: ‘olvasd az “Egri csillagok”-at’ – biztosan – és elment.`; `hu` gives `Azt mondta: „olvasd az »Egri csillagok«-at” – biztosan – és elment.`, the Hungarian marks `„…”` and `»…«`.
- Bulgarian ships as `bg`, cited to the Institute for Bulgarian Language (BAS) and the Официален правописен речник (ОПР 2012). Measured: `Той каза: "не" - сигурно - и си тръгна.` came back from `en-GB` as `Той каза: ‘не’ – сигурно – и си тръгна.`; `bg` gives `Той каза: „не“ – сигурно – и си тръгна.`. The closing mark is U+201C, not U+201D as in Romanian and Hungarian, and a quotation inside a quotation takes the same `„…“` pair, as in ОПР. A numeric range, when the `ranges` rule is on, is spaced: `2000 – 2010 г.`.
- The accepted cost of Bulgarian’s identical pair: a nested quotation whose inner mark touches the outer one, such as `"това е 'Славия'"` with the inner quotation at the very end, is not converted as a nest, and the outer pair stays straight. Measured: `Той каза: "това е 'Славия'".` comes back with only the inner opening mark changed, to U+2019: `Той каза: "това е ’Славия'".`, because the apostrophe rule still reads it; `"Кафене "Славия""` stays entirely straight. The same text typed with the typographic marks is left alone.
- Croatian ships as `hr`, cited to the Hrvatski pravopis of the Institut za hrvatski jezik i jezikoslovlje. Measured: `Rekao je: "pjesma 'Lijepa naša' je himna" - sigurno - i otišao.` came back from `en-GB` as `Rekao je: ‘pjesma “Lijepa naša” je himna’ – sigurno – i otišao.`; `hr` gives `Rekao je: „pjesma ‘Lijepa naša’ je himna” – sigurno – i otišao.`: `„…”` for the first level and `‘…’` for the second, no space inside, and an en dash with spaces. `%`, `‰`, `€`, `°C` and `kg` after a number, the section sign before one, and the abbreviations `dipl. ing.` and `d. o. o.` get a no-break space.
- The accepted cost of Croatian: the pravopis writes page ranges in bibliographies closed up, `str. 145–162`, and prints other ranges spaced. Locale data cannot tell the two apart, so with the `ranges` rule on, `str. 145-162` becomes `str. 145 – 162`. The rule is off by default. A year range typed `2010.-2012.` is left as typed, because the period after the year is not a digit.
- What the four do not do, because the sources say nothing: short words such as `u`, `s`, `k` and `i` are not bound to the word after them, and no hyphenated-word list ships. Where a source gives two unranked forms, the choice is recorded in the locale file and is not presented as a citation.

## 1.11.0 — 19 October 2026

Slovak joins as the twentieth language, cited to the Jazykovedný ústav Ľudovíta Štúra; in YAML, a blank line after a value no longer stops polytypo from typesetting it, and text inside a block or quoted scalar is no longer mistaken for a listed key.

- Slovak ships as `sk`. Until now Slovak content had to be skipped or run through a foreign locale, and the second has a cost. Measured: `Povedal: "Toto je 'citát' z knihy" - prirodzene - a odišiel.` came back from `en-GB` as `Povedal: ‘Toto je “citát” z knihy’ – prirodzene – a odišiel.`, the nesting inverted and the native marks gone, and an already-correct `„ahoj“` became `‘ahoj’`. `sk` gives `Povedal: „Toto je ‚citát‘ z knihy“ – prirodzene – a odišiel.`, the marks the Pravidlá slovenského pravopisu prescribe: `„…“` for the first level and `‚…‘` for the second, with no space inside. Dashes are en dashes with spaces, and, when the `ranges` rule is on, a numeric range is spaced as well, `1980 – 1990`, where Czech closes it up. Beside a spaced dash a range is left as typed: `a - 5-10` gives `a – 5-10`. The spaced range is where the Czech data would have been wrong for Slovak, so it was read from the source, not borrowed.
- What Slovak does not do, because the source does not say it: short words such as `v`, `s`, `k` and `u` are not bound to the word after them, and initials are not bound to the surname. The Pravidlá have no such rule and the paid norm behind them could not be consulted, so nothing is added where nothing is cited. Abbreviations `t. j.`, `a pod.` and `a. s.`, the references `č.`, `ods.` and `s.` before a number, the paragraph sign, and `%`, `‰`, `kg`, `km`, `m/s`, `km/s` and `min` after a number do get a no-break space. The unit list rests on a university’s published reading of the norm plus the SI brochure rather than on the Pravidlá themselves, and says so in the locale file.
- In `yaml` mode, a value followed by a blank line was left exactly as it was. `summary: the one -- here` converted, and the same file with a blank line after it came back untouched; a file that ends in a blank line, or one that separates its entries with blank lines, was silently skipped value by value. Both now convert: `title: "a -- b"` followed by a blank line comes back as `title: "a—b"`, in `en-US`, for plain, single-quoted and double-quoted values. A blank line followed by a more-indented line is still a continuation of the value above it and is still left alone.
- The same applies to the YAML block at the top of a Markdown file when `frontmatterKeys` is given: blank lines between entries and before the closing `---` no longer stop a listed key.
- Also in `yaml` mode: a carriage return that is not part of a normal line ending, inside a block scalar of a key you did not list, no longer lets polytypo rewrite the lines after it. `run: |` followed by `  echo a`, a line starting with a bare carriage return, and `  title: c -- d` came back with `title: c—d` even though `run` is not a listed key and that text is a script. A line with a stray carriage return now leaves every line after it alone, down to the next unindented line, in `yaml` mode and in the frontmatter block of a Markdown file with `frontmatterKeys`. Ordinary `\r\n` files are unaffected.
- Also in `yaml` mode: a block scalar or a quoted scalar that starts on a line with no key — a list entry, or a header on a line of its own — no longer exposes its content lines. `- |` followed by `  title: c -- d` is a block scalar whose content is the text `title: c -- d`, yet polytypo read the second line as a `title` key and came back with `title: c—d`; the same happened for `- "x` continued on a second line, for a quoted key, for a flow collection, an anchored or tagged block and an explicit `? ` key, and `- 'x` continued on a second line even had its closing quote turned into a typographic apostrophe. These lines now stay exactly as written, in `yaml` mode and in the frontmatter block of a Markdown file with `frontmatterKeys`. A line containing a tab, or a document marker followed by a node (`--- |`), is treated the same way. A key in quotes followed by its own nested keys, a list entry with nothing after the dash, and OpenAPI paths such as `/users/{id}:` are unaffected and still convert.
- The accepted costs: a frontmatter block whose last line is a lone carriage return on a line of its own now converts the key above it, where before that key was left alone as a side effect of the same bug. In a nested YAML document with a stray carriage return, everything up to the next unindented line is left alone, including real listed keys. A quoted value followed by an indented line of any kind, including a comment, is still left alone, and so is the second key of a list item that holds a mapping (`- title: "x"` then `  slug: y`). Measured on the author’s own 367-file content directory, no file contains a stray carriage return. A line that holds only an anchor or a tag over a nested mapping now absorbs that mapping (`- &x` then `  title: a -- b`), a line that starts with an anchor, a tag or a flow collection and holds a key absorbs the key after it, an explicit `? ` key inside a list entry does the same, and a flow collection, a quote or a block header on a line of its own leaves everything up to the next unindented line alone, including real listed keys in a nested document; at the top level of a document that is the rest of the document, and so is a `---` line followed by a tag or a node. Nothing in a document is changed that was not already a listed value.

## 1.10.0 — 18 October 2026

A stray carriage return no longer ends up inside a YAML value polytypo rewrites.

- In `yaml` mode, a line holding a carriage return that is not part of a normal line ending is now left exactly as it was. Until now polytypo converted the text on that line and carried the carriage return along inside the part it rewrote: `title: a<CR>b -- c` came back as `title: a<CR>b—c`, and `title: a<CR>#c -- d` rewrote text that YAML reads as a comment. Both now come back unchanged. The rule polytypo states for itself — line endings stay outside everything it rewrites — was not true of this case.
- The same applies to a block scalar (`|` or `>`): a carriage return inside one of its lines leaves the whole block alone, the way a tab already did. Ordinary line endings are unaffected — `\r\n` files, and a file whose last line ends in a bare `\r`, convert as before. Two carriage returns in a row at the end of a line count as one line ending plus a stray one, so that line is left alone.
- The accepted cost: a value on a line with a lone carriage return, which is how old Mac files ended every line, is no longer typeset. Measured on the author’s own 367-file content directory, no file contains one. In `markdown` mode with `frontmatterKeys` the same decline already applied, so the two agree on a stray carriage return inside a line.

## 1.9.0 — 17 October 2026

Single-quoted YAML now gets typeset — the apostrophe is the one thing it leaves straight.

- In `yaml` mode, and in the frontmatter block of `markdown` mode when you pass `frontmatterKeys`, a single-quoted value containing an apostrophe used to come back untouched, whole. YAML writes an apostrophe inside single quotes as two, `''`, and polytypo declined any value that held one. Nothing told you: the value looked like one that needed no changes.
- It now converts everything around the `''` and leaves the `''` itself alone. `description: 'It''s a "quiet" year -- really...'` in `en-GB` used to return unchanged and now returns `description: 'It''s a ‘quiet’ year – really…'`. In `fr`, `description: 'l''idee -- et ... fin'` becomes `description: 'l''idee — et … fin'`. Double-quoted, plain and block scalars are unaffected.
- The accepted cost: the apostrophe that `''` spells stays straight, so a single-quoted value whose only convertible character was that apostrophe still comes back unchanged. Measured on 1913 values from a real 207-file site, de-typeset and re-written as single-quoted scalars in eight languages: 1104 came back unchanged before this version and 672 do now, 602 of them because the apostrophe was all there was to convert. The other 70 that remain include phrases written in single quotation marks, which are the same `''` seen from the other side.
- Converting the apostrophe as well would mean polytypo decoding the YAML string and mapping positions back to your source, which five language builds would each have to do their own way. It is left straight, deliberately.

## 1.8.1 — 17 October 2026

No change to what polytypo does to your text — the French locale now says which French it is.

- Nothing in this version changes your output. Run the same text through 1.8.0 and 1.8.1 and you get the same bytes, in every language and every mode.
- The one change is a name. The `fr` locale was labelled “French” while `fr-CA` was “French (Canada)”, which read as if `fr` were the neutral base of both. Its rules are those of France, cited from the French style guides in the locale file, and its label is now “French (France)”, the way `de-DE` is “German (Germany)”. The locale code is unchanged, so `locale: "fr"` keeps working.
- The accepted cost is on the reading side only: anything that displays the locale’s `name` field, such as a locale picker built from the spec data, now shows the longer label.

## 1.8.0 — 26 September 2026

Your frontmatter is metadata again — polytypo now decides where the block is, instead of asking four different parsers.

- Until now each language’s build of polytypo found your frontmatter block by asking whatever Markdown parser it already had. Those parsers disagree, so the same file could come back with its metadata typeset in one language and untouched in another. Measured across twenty documents and four languages before this release: eleven disagreed somewhere.
- The most ordinary case is a trailing space. `--- ` with one space after the dashes — which any editor that does not trim whitespace produces — used to be “not a frontmatter block” for the Go and Ruby builds, so `title: "Une note"` came back as `title: “Une note”` and `date: "2026-09-26"` grew quotation marks with it. It is a block now, in all of them, and its contents are left alone.
- Same for a file that starts with a byte-order mark, which Windows editors add without asking: the Go and Ruby builds typeset the metadata behind it. And for the JavaScript build, a file with a mark and no frontmatter at all came back completely unconverted — `Wait for it...` stayed as it was written. Both are fixed.
- A fenced code block inside a metadata value no longer reaches the rest of your document. If a value contained three backticks, the Go build paired them with your body’s own fence, typeset the contents of your code block, and skipped the prose after it. The block is now blanked out before the parser sees the file, so nothing inside it can open or close anything outside it.
- Files with old Mac line endings — a lone carriage return, no line feed — are handled rather than mishandled. The Ruby build used to raise a parse error on them; the Go build typeset the metadata. One accepted cost, stated: inside such a block `frontmatterKeys` converts nothing, because the part of polytypo that reads the block’s contents still splits lines on line feeds alone. Your metadata is safe either way; it is the conversion you lose. A stray carriage return inside a single value costs that value and not the rest of the block.
- Nothing here changes a document that has no frontmatter, and nothing changes what `frontmatterKeys` does to the values you name — only which files it recognises as having a block at all.

## 1.7.0 — 25 September 2026

Frontmatter you can opt into, key by key — the one string on a page that polytypo used to refuse.

- `markdown` mode takes an optional `frontmatterKeys` list: the frontmatter keys whose values are prose. `transform(src, { locale: "en-GB", mode: "markdown", dialect: "mdx", frontmatterKeys: ["title", "description"] })`. Without it nothing changes — the block is skipped whole, exactly as before — and there is no default list, because only you know which of your fields a reader sees and which a machine reads.
- Why it was worth adding: on a site whose frontmatter carries the headline, the single most visible string on the page was the one string that came back untouched. `title: He said "hello" once` now becomes `title: He said “hello” once` when you name `title`, while `slug`, `date` and everything else in the block keep every byte.
- The block is processed separately from the body, which is not a detail you can see until it matters: an unbalanced quotation mark in `title` cannot reach into your first paragraph and pair with a mark there. Measured — `---\ntitle: He said "hello\n---\n\nworld" she said` comes back with both marks straight, where one pass over the whole document would have curled them into a quotation spanning the metadata and the prose.
- It reads your frontmatter with the same scanner `yaml` mode uses, so it inherits that mode’s refusals rather than inventing new ones. The one worth knowing: a single-quoted scalar containing `''` is left alone, and an apostrophe inside single quotes is written exactly that way — so `title: 'It''s a test'` gets nothing. Double-quoted and plain scalars are unaffected. On a real 187-file site, 130 of the 247 convertible values would be skipped if they were written with single quotes and none are as written.
- A TOML block (`+++`) is still skipped whole whether you pass the option or not, and a key listed at any depth matches — `title` is processed wherever it appears in the block, including nested under `seo`.

## 1.6.3 — 24 September 2026

No change to what polytypo does to your text — the explanation corrected yesterday’s correction was itself blaming the wrong mechanism.

- Nothing in this version changes your output. Run the same text through 1.6.2 and 1.6.3 and you get the same bytes. One paragraph of `quotes.md` changed, and it is the third pass over the same paragraph today; this one is the mechanism rather than the measurement.
- 1.6.2 established that a possessive apostrophe written flush against an inline element keeps its typewriter form when polytypo declines to pair it. That is measured and still true. What it got wrong was why. It said the apostrophe rule cannot see past an element boundary. It can, and it is documented doing so: `The <code>xs</code>'s printer works.` comes back as `The <code>xs</code>’s printer works.` The rule reaches that mark and curls it. What it does not reach is the plural, `The <code>xs</code>' printer works.`, and the reason is what sits on the other side: the case that accepts an element boundary on its left needs a letter or digit on its right, and a plural possessive has a space there. The original explanation blamed a character class that plays no part in it, and in doing so contradicted a note in the apostrophe rule’s own document, shipped in the same packages.
- That is the failure this whole day was about, in miniature: prose that nothing checks, drifting from behaviour nobody re-measured, in documents four of the five packages ship. The documents are now verified against this repository on every push and again before every publish, which is how two of today’s three corrections were found at all.

## 1.6.2 — 24 September 2026

No change to what polytypo does to your text — the rule that explains one decision was measuring it wrong in its own favour.

- Nothing in this version changes your output. Run the same text through 1.6.1 and 1.6.2 and you get the same bytes. What changed is one passage of normative prose in `quotes.md`, and both things it got wrong made a decision look cheaper than it is.
- The decision is what polytypo does with a possessive apostrophe written flush against an inline element, as in `The <code>xs</code>' printer works.` Nothing can tell that mark apart from a quotation closing in the same place, so it is read as one. The passage said the character a reader sees there is right either way, and that only the pairing is spent. Measured on the published package: it is not. Declining to pair the mark leaves it a typewriter apostrophe, because the rule that would curl it needs a letter on the far side and finds a space. So both options leave one straight mark in that sentence, in different places — the choice moves it rather than removing it.
- The same passage priced the alternative at “7 of 2801 conformance cases”. 2801 is the test count of one implementation’s conformance runner, which no other implementation can reproduce. The real figure is six of the suite’s 1366 cases. Five are Turkish, where an apostrophe carrying a case suffix is grammar rather than style, and the sixth is the case that pins this behaviour: the alternative closes the pair at the author’s own mark, which is what you want, and leaves the typewriter apostrophe on the possessive instead, which is not. A count in a rule document is a count of conformance cases from now on, never one implementation’s tests.

## 1.6.1 — 24 September 2026

No change to what polytypo does to your text — an apostrophe rule that rested a decision on an authority which had not made it.

- Nothing in this version changes your output. Run the same text through 1.6.0 and 1.6.1 and you get the same bytes; every rule, locale, mode and option behaves identically. What changed is normative prose — the documents that say why the engine does what it does — in two of the nine rules.
- `apostrophe.md` explains why nothing is inserted between a closing quotation mark and a possessive apostrophe immediately after it, as in `the “Times”’s editor`. It rested that on The Chicago Manual of Style, under a heading saying the authority named both the remedy and the character. It had not. The separator and its code points come from a post on the manual’s own CMOS Shop Talk blog describing how CMOS Online typesets its own website, and the section that post cross-references is about nested quotation marks and calls a space there not strictly required — that section’s text is quoted verbatim in `en-US`'s citations, and has been since the locale landed. Nothing found addresses this ordering at all. The two marks are set side by side, in every locale, exactly as before; the rule now says so as its own choice rather than someone else’s.
- `quotes.md` covers a possessive apostrophe that lands directly after an inline element. Character for character, `The <code>xs</code>' printer works.` is indistinguishable from a quotation closing in that position, so polytypo reads it as one. On its own the sentence comes back untouched; inside a real quotation the same mark closes it early, and `It is 'the <code>quotes</code>' locale data' here.` becomes `It is ‘the <code>quotes</code>’ locale data’ here.` — the pair ends two words short and the author’s own closing mark is left over. The rule now states what the alternative costs instead of leaving it implied: no test over the neighbouring characters separates the two readings, and the narrowest test that tries makes Turkish worse, where an apostrophe carrying a case suffix is grammar rather than style.

## 1.6.0 — 23 September 2026

Turkish, cited to the Türk Dil Kurumu — the nineteenth language, and the first whose apostrophe is grammar rather than punctuation.

- Turkish ships as `tr`. Until now a caller with Turkish content had two options: skip the language, or run it through a foreign locale. The second is not free, and this is what it cost, measured: `Sordu: "Bu, 'köşedeki' dedikleri dükkân mı?"` came back from `en-GB` as `Sordu: ‘Bu, “köşedeki” dedikleri dükkân mı?’` — the nesting inverted, singles outside and doubles inside. `tr` gives `Sordu: “Bu, ‘köşedeki’ dedikleri dükkân mı?”`, which is what the TDK rule prescribes.
- The quotation marks are U+201C and U+201D at the first level and U+2018 and U+2019 at the second. That sounds unremarkable and was the hardest fact in the file: tdk.gov.tr serves its examples with plain ASCII marks, so the website cannot say which code points it means. They were read out of the text layer of TDK’s own journal, in the passage whose footnote is the Yazım Kılavuzu itself, and independently confirmed against the Unicode Consortium’s CLDR data for `tr`. A production report had described Turkish quotes as the `«…»` family; the same journal article shows that form as the preference of some writers rather than the institute’s norm, so it is re-typeset like any other foreign pair.
- An ellipsis after `?` or `!` may be written with two dots, and TDK puts it as sufficient rather than as required. `Nasıl da akşam oldu?...` becomes `Nasıl da akşam oldu?..`, where every other locale but Russian and Ukrainian completes it to `?…`. This is the field’s other direction, and it matters: had Turkish shipped with the default, TDK’s own printed form would have been rewritten into one the guide never shows.
- Turkish attaches case suffixes to names, abbreviations and numbers with an apostrophe — `TBMM'nin`, `1985'te`, `Ankara'da` — so the mark is grammar, not punctuation, and it is everywhere. In `html` and `markdown` that ran into the defect 1.4.0 fixed for English: written against a span, `'<b>TBMM</b>'nin kararı doğru.'` had the suffix open the quotation and the author’s own marks come out inverted. Ten suffix fragments are now cited from TDK’s own printed examples, each one evidenced as a whole word fragment rather than inferred from the paradigm, and the sentence comes out as `“<b>TBMM</b>’nin kararı doğru.”`
- The accepted cost of those ten, and the two things they do not reach, are all pinned as conformance cases rather than left to be discovered. A quotation whose entire content is one of the fragments, written against a span, is read as a suffix: `<em>'de'</em>` gives `<em>’de’</em>`, and the risk is higher than English’s because `de` is also a separate conjunction. An uppercase suffix does not match, because the fold is ASCII-only and Turkish `İ` is U+0130 — widening it is the one thing the portability rules forbid outright. And a suffix TDK’s read pages never print whole, such as the `ta` of `Irak'ta`, is simply not in the list.
- Three things Turkish deliberately does not get, each for a stated reason. No dash convention: TDK sets a parenthetical with the short hyphen, closed up, which is neither an en nor an em dash, so writing either would produce a transformation the guide contradicts — `tr` is the third locale, after Greek and Spanish, for which the dash rule is a provable no-op. No range dash, for the same reason. And the percent sign is not bound to its number, because Turkish writes it before the number and closed up: `%25` stays exactly as typed.

## 1.5.0 — 23 September 2026

A possessive written straight after a closing bracket or a closing quotation mark is no longer left as a typewriter apostrophe.

- A possessive or a suffix written directly after a closing bracket or a closing quotation mark kept its straight mark. `The pipeline (order 90)'s own output`, `“Hamlet”'s first line`, `{user}'s account`, `the footnote [3]'s author` — every one of them came out with the typewriter apostrophe that `don't` and `the dogs' bowls` have not had since 1.0.0. This repository’s own documentation contained four of them.
- The cause was an asymmetry inside the rule, not a language nobody had got round to. The apostrophe decision reads exactly one character on each side of the mark. Its right-hand side has accepted a closing bracket or quotation mark since 1.0.0 — `dogs')` and `dogs'”` convert — while its left-hand side accepted a letter, a digit, a space or an opening delimiter, and no closing one. Which side of the word the delimiter happened to sit on decided the answer.
- It also depended on the glyph, which is the half worth knowing if you write a language other than English. `»Wort«'s` converted and `«Wort»'s` did not, because the guillemet that opens a quotation was in one internal set and the one that closes it was in another. That put every locale whose quotation marks close with `»`, `›`, `”` or `’` on the losing side of a coin flip — which is most of them, English included. The three forms now give one answer.
- The accepted cost, measured rather than assumed: a straight mark after a closing bracket that was meant to open a quotation now closes instead of opening. `(aside)'quoted' here` gives `(aside)’quoted’ here`, where 1.4.0 gave `(aside)'quoted’ here` and left the pair mismatched. Nothing local tells a possessive apart from an unmatched opening quotation mark in that position, and it is the same trade the rule already makes before a space and before a quotation glyph.
- Two things this release was asked for and deliberately does not do. An apostrophe after a symbol stays straight — `10%'u`, `24 m²'ye`, `50°'lik` — because nothing attests it: Turkish, the language the request came from, writes the percent sign before the number, so `%50'si` was already converting, and its own authority attests the apostrophe after abbreviations and numerals, which were converting too. An apostrophe after a comma or a full stop stays straight as well: in `He said,'yes'` the first mark is as likely to be an opening quotation mark, and Chicago spells the abbreviations `US` and `PhD`, so `the U.S.'s economy` is not a shape that orthography produces.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `en-US` | `text` | `The pipeline (order 90)'s own output is stable.` | `The pipeline (order 90)'s own output is stable.` | `The pipeline (order 90)’s own output is stable.` |
| `en-US` | `text` | `“Hamlet”'s first line is the question.` | `“Hamlet”'s first line is the question.` | `“Hamlet”’s first line is the question.` |
| `en-GB` | `text` | `(aside)'quoted' here` | `(aside)'quoted’ here` | `(aside)’quoted’ here` |

## 1.4.0 — 22 September 2026

An apostrophe written against inline code, emphasis or a link no longer turns the sentence’s quotation marks inside out.

- In `html` and `markdown`, a possessive or an elision written directly against a span — `` `x`'s ``, `<code>x</code>'s`, `l'<em>idée</em>` — was read as a quotation mark opening a quotation. If the sentence around it was already quoted, the apostrophe took the pair and your own opening mark was demoted to a closing one. The sentence came out with its quotation marks inverted, and running polytypo again did not fix it: the wrong version was a stable result, so a second pass reproduced it.
- This is the shape technical writing hits constantly, because possessivising a name set in code is ordinary English: `` `useEffect`'s dependency array ``. French and Italian hit the mirror of it, where an elided article sits against an emphasised word: `l'<em>idée</em>` produced guillemets around the single letter `l` and abandoned the real closing mark.
- The fix reads a new piece of locale data — the short word fragments that attach across an apostrophe in that language, each one cited to the language’s own authority. English carries the possessive `s`; French carries `l`, `d`, `qu`, `jusqu` and nine more; Italian, Portuguese and Dutch carry their own. A language with no citable list of them behaves exactly as it did in 1.3.1, so nothing changes where nothing was evidenced.
- The accepted cost, measured rather than assumed: inside a span, a quotation whose entire content is one of those fragments is now read as an apostrophe. `He said <em>'s'</em> loudly.` gives `<em>’s’</em>`. Quoting a real word — `<em>'no'</em>`, `<em>'fine'</em>` — is unaffected, and both exposures are pinned as conformance cases.
- One related shape is still wrong and is tracked separately: a plural possessive after a span, `` `xs`' printer ``, is written with exactly the same characters as a closing quotation mark after a span, so nothing local can tell them apart. It can still close a quotation opened paragraphs earlier.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `en-GB` | `html` | `He says 'avoid <code>x</code>'s printer.' Done.` | `He says ’avoid <code>x</code>‘s printer.’ Done.` | `He says ‘avoid <code>x</code>’s printer.’ Done.` |
| `fr` | `html` | `Il dit 'l'<em>idée</em> est bonne.' Fin.` | `Il dit « l »<em>idée</em> est bonne.' Fin.` | `Il dit «⍽l’<em>idée</em> est bonne.⍽» Fin.` |

## 1.3.1 — 21 September 2026

No change to what polytypo does to your text — two conformance cases that pin behaviour 1.3.0 already specified but never proved.

- Nothing in this version changes your output. Run the same text through 1.3.0 and 1.3.1 and you get the same bytes; every rule, locale, mode and option behaves identically. What changed is the conformance suite, which is the executable half of the spec: it gained two `yaml` cases, so a runtime claiming 1.3.1 has proved something a runtime claiming 1.3.0 only promised.
- In `yaml` mode, a value written without quotes or a `|` cannot contain a colon followed by a space — `description: She asked: one...two` comes back untouched even though `description` is named in `keys`. That is not a limitation polytypo invented: YAML reads the second colon as a nested mapping, and a real parser rejects such a document outright. The engine declines the line rather than rewrite text it could not read back. The prose said so in 1.3.0; now a fixture proves it, next to its opposite — the same sentence in a block scalar, which is processed.

## 1.3.0 — 20 September 2026

A fourth mode for YAML, eight more languages, and a dash fix that had been quietly putting spaces inside your markup.

- `yaml` is a fourth mode. It takes a required `keys` list naming which mapping keys hold prose — there is no default and no guess, because nothing in YAML’s syntax separates a `description:` from a `run:`. Quoting, indentation, anchors and a block scalar’s chomping indicator are never decoded and rewritten, so everything you did not name comes back byte for byte. The accepted cost is that a document quoting its keys gets nothing, and a scalar spread over several lines is left alone.
- **`dashes`** — In `html` and `markdown`, three dashes at the edge of an element no longer put spaces inside it. `a<em>---</em>b` in a locale that spaces its dashes used to come back as `a<em> – </em>b` — an element beginning and ending with a space it never contained, invisible until it carried a border or a background. Two dashes were already left alone there; three now are too. The accepted cost is that such a dash is not converted at all in those positions, which is the same trade the two-dash case already made.
- **`nbsp`** — A character reference survives `text` mode. In French, `&nbsp;` and `&laquo;` used to come back with a narrow no-break space wedged before their semicolon, which destroyed the reference. They are now left alone. Separately, `Nr.` in German and `n°` in French bind to the number that follows them.
- `narrowNbsp: "nbsp"` makes the engine emit U+00A0 everywhere it would emit U+202F, for faces that do not carry the narrow no-break space. It moves the rule’s target rather than cleaning up afterwards, so the result is still a fixed point.
- **`ranges`** — A range may repeat a symbol closed up on both members: `$15-$20` is a range, `$15 - $20` is not. `ranges` still defaults to off.
- `analyze()` reports what `transform()` would do without doing it — one record per edit, with the rule that made it and code-point offsets into the input you passed. It is a report, not a patch.
- Eight more languages: Spanish, Italian, European and Brazilian Portuguese, Dutch, Polish, Ukrainian and Czech. Portuguese ships as `pt-PT` and `pt-BR` rather than one neutral `pt`, because they do not agree; `pt` resolves to `pt-PT`.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `de-DE` | `html` | `a<em>---</em>b` | `a<em> – </em>b` | `a<em>---</em>b` |
| `fr` | `text` | `oui&nbsp;!` | `oui&nbsp·;!` | `oui&nbsp;!` |
| `de-DE` | `text` | `Nr. 5` | `Nr. 5` | `Nr.⍽5` |
| `de-DE` | `markdown` | `x *---* y` | `x * – * y` | `x *---* y` |

## 1.2.0 — 17 September 2026

Three fixes from production reports: file extensions keep their space, French spacing survives an inline element, and an elision before a quotation mark is set.

- **`spaces`** — A space before a token that begins with a dot is kept. Before 1.2.0 it was deleted, so `Requires .NET 8` came back as `Requires.NET 8` and `a .gitignore file` lost its space too. The rule now looks at the code point after the dot: a letter or a digit means the dot starts a token, not ends a sentence. The accepted cost is that a stray space before a real sentence stop followed by a capitalised word, `end .Next`, is now kept rather than removed.
- **`nbsp`** — In `html` and `markdown` modes, French spacing survives an inline element boundary. `<strong>Label :</strong>` kept its space before 1.2.0 only if the colon sat in the middle of a text run; at the end of a span the space was dropped entirely. The accepted cost is that a colon immediately followed by an opening tag, `12:<b>30</b>`, now gains a no-break space before it.
- **`apostrophe`** — An elision apostrophe directly before an opening quotation mark becomes U+2019. `d'«idée»` and `l'“idée”` kept a straight mark before 1.2.0, in French and Italian the commonest shape there is. Brackets stay excluded, so a prime in `f'(x)` is still left alone.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `en-US` | `text` | `Requires .NET 8 and a .gitignore file.` | `Requires.NET 8 and a.gitignore file.` | `Requires .NET 8 and a .gitignore file.` |
| `fr` | `html` | `<strong>Label :</strong> oui` | `<strong>Label:</strong> oui` | `<strong>Label⍽:</strong> oui` |
| `fr` | `text` | `d'«idée»` | `d'«⍽idée⍽»` | `d’«⍽idée⍽»` |

## 1.1.0 — 9 September 2026

Short quotations convert again, and rock 'n' roll is elided in every locale.

- **`apostrophe`** — Up to 1.0.0 the rule refused to convert any one-to-three-letter run between straight single quotes, because it could not tell the `'n'` idiom from an ordinary short quotation. That declined both: `He said 'no' to me.` kept straight marks, and so did `«это 'моё' дело»`. The test is now exactly one code point, `n` or `N`, and the outcome inverts: that one shape becomes U+2019 on both sides in every locale, and every other short quotation converts like any other quotation.
- **`apostrophe`** — The accepted cost, pinned by fixtures: a genuine quotation of the letter n, `The letter 'n' is common.`, is elided. The class it replaces — every short quotation in every locale — was larger.

| Locale | Mode | In | Before | After |
| --- | --- | --- | --- | --- |
| `en-US` | `text` | `He said 'no' to me.` | `He said 'no' to me.` | `He said “no” to me.` |
| `fi` | `text` | `rock 'n' roll` | `rock 'n' roll` | `rock ’n’ roll` |

## 1.0.0 — 7 September 2026

The first frozen spec, and the first published runtime.

- Nine rules in a fixed order, ten locales, three modes, seven error codes, and idempotency as a contract rather than a hope: running `transform` over its own output returns the same bytes. Everything after this entry is a change against that baseline.

## Patch releases

Patch releases carry no behaviour change and no spec change. polytypo-js 1.0.1 moved npm publishing to trusted publishing (OIDC) and rewrote its README; 1.0.2, along with polytypo-python 1.0.1, polytypo-go 1.0.1 and polytypo-ruby 1.0.1, dropped the word “microtypography” from the published package description. The spec stayed at 1.0.0 throughout, and output was byte-identical. All five runtimes' 1.4.1 stopped shipping the locale citations: they are mandatory in the spec and unchanged there, but no rule reads them and they were 94% of the embedded locale data by size, so every install carried a quarter-megabyte of bibliography. The browser bundle’s smallest entry dropped from 88.7 KB to 19.7 KB gzipped. Read the citations where they belong — on the Locales page, generated from the spec files that hold them. polytypo-python 1.6.4 is spec 1.6.3 with one metadata fix: `polytypo.__version__` reported `0.0.0` in every release up to and including 1.6.3, while `pip show polytypo` reported the real number. It now comes from the installed distribution, so the two agree.
