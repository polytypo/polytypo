// Structural guardrails over the generated site: the shared page shapes (breadcrumbs, heading
// outline, no inline styles) must hold on every page, not just the ones a reviewer opened.
// Runs on the output of `npm run generate:all`, like the other promo tests.
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { parse } from "parse5";
import type { DefaultTreeAdapterMap } from "parse5";
import { describe, expect, it } from "vitest";

type Node = DefaultTreeAdapterMap["node"];
type Element = DefaultTreeAdapterMap["element"];

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const PROMO_DIR = path.join(ROOT, "promo");
const SKIP_DIRS = new Set(["pagefind", "vendor", "assets", "images"]);

function collectPages(dir: string, out: string[] = []): string[] {
  for (const name of readdirSync(dir)) {
    const full = path.join(dir, name);
    if (statSync(full).isDirectory()) {
      if (!SKIP_DIRS.has(name)) collectPages(full, out);
    } else if (name === "index.html") {
      out.push(full);
    }
  }
  return out;
}

const pages = collectPages(PROMO_DIR).map((file) => ({
  rel: path.relative(PROMO_DIR, file),
  html: readFileSync(file, "utf8"),
}));

function isElement(n: Node): n is Element {
  return "tagName" in n;
}

function walk(node: Node, visit: (el: Element) => void): void {
  if (isElement(node)) visit(node);
  const children =
    "content" in node ? node.content.childNodes : "childNodes" in node ? node.childNodes : [];
  for (const child of children) walk(child, visit);
}

function attr(el: Element, name: string): string | undefined {
  return el.attrs.find((a) => a.name === name)?.value;
}

function classes(el: Element): string[] {
  return (attr(el, "class") ?? "").split(/\s+/).filter(Boolean);
}

function textOf(node: Node): string {
  if (node.nodeName === "#text") return (node as DefaultTreeAdapterMap["textNode"]).value;
  const children =
    "content" in node ? node.content.childNodes : "childNodes" in node ? node.childNodes : [];
  return children.map(textOf).join("");
}

function elements(html: string): Element[] {
  const all: Element[] = [];
  walk(parse(html), (el) => all.push(el));
  return all;
}

type BreadcrumbList = { itemListElement: { name: string }[] };

/** The BreadcrumbList may be the block itself, in an @graph, or nested as a page's `breadcrumb`. */
function findBreadcrumbList(node: unknown): BreadcrumbList | undefined {
  if (Array.isArray(node)) return node.map(findBreadcrumbList).find(Boolean);
  if (typeof node !== "object" || node === null) return undefined;
  if ((node as { "@type"?: string })["@type"] === "BreadcrumbList") return node as BreadcrumbList;
  return Object.values(node).map(findBreadcrumbList).find(Boolean);
}

describe("generated pages — composition", () => {
  it("finds the pages", () => {
    expect(pages.length).toBeGreaterThan(40);
  });

  it("has exactly one h1 per page", () => {
    const bad = pages
      .map((p) => [p.rel, elements(p.html).filter((e) => e.tagName === "h1").length] as const)
      .filter(([, n]) => n !== 1);
    expect(bad).toEqual([]);
  });

  it("never skips a heading level going down", () => {
    const bad: string[] = [];
    for (const p of pages) {
      let prev = 0;
      for (const el of elements(p.html)) {
        const m = /^h([1-6])$/.exec(el.tagName);
        if (!m) continue;
        const level = Number(m[1]);
        if (prev && level > prev + 1) bad.push(`${p.rel}: h${prev} -> h${level}`);
        prev = level;
      }
    }
    expect(bad).toEqual([]);
  });

  it("carries no inline style attributes", () => {
    const bad = pages
      .filter((p) => elements(p.html).some((e) => attr(e, "style") !== undefined))
      .map((p) => p.rel);
    expect(bad).toEqual([]);
  });

  it("has one .crumbs per page whose last item is the current page and matches the JSON-LD", () => {
    const bad: string[] = [];
    let withCrumbs = 0;
    for (const p of pages) {
      const els = elements(p.html);
      const crumbs = els.filter((e) => classes(e).includes("crumbs"));
      if (crumbs.length === 0) continue;
      withCrumbs += 1;
      const [crumb] = crumbs;
      if (crumbs.length !== 1 || !crumb) {
        bad.push(`${p.rel}: ${crumbs.length} .crumbs`);
        continue;
      }
      const current: Element[] = [];
      walk(crumb, (e) => {
        if (attr(e, "aria-current") === "page") current.push(e);
      });
      const [currentItem] = current;
      if (current.length !== 1 || !currentItem) {
        bad.push(`${p.rel}: ${current.length} aria-current items`);
        continue;
      }
      const label = textOf(currentItem).trim();
      const blocks = els
        .filter((e) => e.tagName === "script" && attr(e, "type") === "application/ld+json")
        .map((e) => JSON.parse(textOf(e)) as unknown);
      const ld = blocks.map(findBreadcrumbList).find(Boolean);
      if (!ld) {
        bad.push(`${p.rel}: no BreadcrumbList JSON-LD`);
        continue;
      }
      const last = ld.itemListElement.at(-1)?.name;
      if (last !== label) bad.push(`${p.rel}: crumb "${label}" vs JSON-LD "${last}"`);
    }
    expect(withCrumbs).toBeGreaterThan(40);
    expect(bad).toEqual([]);
  });
});

describe("generated pages — typography of site prose", () => {
  const SKIP_TAGS = new Set(["code", "pre", "textarea", "script", "style", "table"]);
  const SKIP_CLASSES = ["specimen", "card", "pg-output", "sources"];

  function straightApostrophes(html: string): string[] {
    const found: string[] = [];
    const visit = (node: Node, inMain: boolean, skipped: boolean): void => {
      if (isElement(node)) {
        inMain = inMain || node.tagName === "main";
        skipped =
          skipped ||
          SKIP_TAGS.has(node.tagName) ||
          classes(node).some((c) => SKIP_CLASSES.some((s) => c === s || c.includes(s)));
      } else if (node.nodeName === "#text" && inMain && !skipped) {
        const text = (node as DefaultTreeAdapterMap["textNode"]).value;
        for (const m of text.matchAll(/.{0,25}\p{L}'\p{L}.{0,15}/gu)) found.push(m[0]);
      }
      const children =
        "content" in node ? node.content.childNodes : "childNodes" in node ? node.childNodes : [];
      for (const child of children) visit(child, inMain, skipped);
    };
    visit(parse(html), false, false);
    return found;
  }

  // Known residual, measured 2026-12-10: "locale's" / "polytypo's" in generated docs and locale
  // intro prose (42 occurrences on 40 pages). The ceiling only goes down; any other straight
  // apostrophe fails outright.
  const KNOWN_RESIDUAL = /(locale|polytypo)'s\b/;
  const RESIDUAL_CEILING = 42;

  it("has no straight apostrophe between letters in prose beyond the known residual", () => {
    const hits = pages.flatMap((p) => straightApostrophes(p.html).map((h) => `${p.rel}: ${h}`));
    expect(hits.filter((h) => !KNOWN_RESIDUAL.test(h))).toEqual([]);
    expect(hits.filter((h) => KNOWN_RESIDUAL.test(h)).length).toBeLessThanOrEqual(RESIDUAL_CEILING);
  });
});

describe("brand/tools/promo/style.css — locale sources wrap", () => {
  it("sets overflow-wrap on .sources", () => {
    const file = path.join(ROOT, "brand/tools/promo/style.css");
    expect(existsSync(file)).toBe(true);
    const css = readFileSync(file, "utf8");
    const rule = /(?:^|[\s,}])\.sources\b[^{]*\{([^}]*)\}/g;
    const bodies = [...css.matchAll(rule)].map((m) => m[1]);
    expect(
      bodies.some((b) => b !== undefined && /overflow-wrap:\s*(anywhere|break-word)/.test(b)),
    ).toBe(true);
  });
});
