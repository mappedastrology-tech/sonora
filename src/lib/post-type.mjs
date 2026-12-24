/**
 * Post types and the rules that sort a post's sections.
 *
 * Each Sonora social lane has its own blog page layout. A post says which with
 * `type` in its frontmatter. The weekly roundups are also recognised by their
 * slug, so a roundup written without the field still gets its layout. A post
 * with neither, such as an evergreen article, keeps the standard article page.
 *
 * Plain JavaScript, not TypeScript, because astro.config.mjs imports it for the
 * rehype plugin as well as the pages.
 */

export const POST_TYPES = ['ai-news', 'b2c', 'b2b', 'grow', 'viral', 'guide'];

export const TYPE_LABEL = {
  'ai-news': 'AI news roundup',
  b2c: 'The B2C Edit',
  b2b: 'The B2B Edit',
  grow: 'Grow your business',
  viral: 'What happened',
  guide: 'Guide',
};

/* Guides use the Grow your business page, without step numbers. */
export const lookOf = (type) => (type === 'guide' ? 'grow' : type);

/** The <title> for search results: the post's seoTitle or title, with the
 *  site name only when it still fits in about 60 characters. */
export function searchTitle(data) {
  const base = data.seoTitle ?? data.title;
  const full = `${base} — Sonora`;
  return full.length <= 60 ? full : base;
}

export function inferType(slug, data = {}) {
  if (data.type && POST_TYPES.includes(data.type)) return data.type;
  if (/^marketing-and-ai-news/.test(slug)) return 'ai-news';
  if (/b2c-marketing/.test(slug)) return 'b2c';
  if (/^b2b-(news|marketing)/.test(slug)) return 'b2b';
  return null;
}

/* Section headings that close a roundup rather than carry one of its stories. */
export const CLOSER =
  /(mean for you|connect\??$|ties? (these|them)|watch for next|top \d+ to steal|started by|what('s| is) next)/i;

/* "1. Do statistics..." -> ["1", "Do statistics..."] */
export function splitNumber(text) {
  const m = /^\s*(\d+)\.\s+(.*)$/s.exec(text);
  return m ? [m[1], m[2]] : [null, text];
}

/**
 * Splits markdown into its ## sections and labels each one, the same way the
 * rehype plugin does on the rendered HTML, so the page's lists (story index,
 * plan card, summary table) always match the body.
 */
export function sectionsFromMarkdown(body) {
  const parts = body.split(/^##\s+/m).slice(1);
  const secs = parts.map((part) => {
    const nl = part.indexOf('\n');
    const heading = (nl < 0 ? part : part.slice(0, nl)).trim();
    const text = nl < 0 ? '' : part.slice(nl + 1);
    const dayLines = text.match(/^\*\*[^*\n]+\.\*\*/gm) || [];
    const why = /^\*\*Why it matters:?\*\*:?\s*(.+)$/im.exec(text);
    return { heading, text, days: dayLines.length >= 3, why: why ? why[1] : null };
  });
  return labelSections(secs);
}

export function labelSections(secs) {
  const anyNumbered = secs.some((s) => splitNumber(s.heading)[0]);
  for (const s of secs) {
    const [num] = splitNumber(s.heading);
    s.story = anyNumbered ? Boolean(num) : !s.days && !CLOSER.test(s.heading);
  }
  let n = 0;
  const total = secs.filter((s) => s.story).length;
  for (const s of secs) {
    if (s.story) s.n = ++n;
    s.total = total;
  }
  return secs;
}

/* First sentence of a markdown paragraph, links and emphasis removed. */
export function firstSentence(md) {
  const plain = md
    .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
    .replace(/[*_`]/g, '')
    .trim();
  const s = (/^(.+?[.!?])(\s|$)/.exec(plain) || [null, plain])[1];
  return s.charAt(0).toUpperCase() + s.slice(1);
}

/**
 * Splits a typed post's rendered HTML into one <section> per <h2> so each post
 * type's layout can style its stories, and marks the pieces those layouts use:
 *
 * - the paragraph that holds only an image (.fig), or an image with a line of
 *   *italics* right under it, which becomes its credit (.fig-credit)
 * - "Why it matters" and "What to steal" paragraphs (.callout)
 * - a story's number, and a "Story 2 of 6" / "Step 2 of 6" label
 * - a section written as a day-by-day plan (.sec-days)
 *
 * Works on the HTML the Markdown processor already produced, so posts render
 * exactly as before and only gain wrappers and classes. `sections` is the
 * output of sectionsFromMarkdown for the same post, in the same order.
 */
export function sectionize(html, type, sections) {
  const parts = html.split(/(?=<h2[\s>])/);
  const intro = /^\s*<h2[\s>]/.test(parts[0]) ? '' : parts.shift();
  const word = type === 'grow' ? 'Step' : type === 'guide' ? 'Part' : 'Story';

  const mark = (chunk) =>
    chunk
      .replace(/<p>\s*(<img\b[^>]*>)\s*<\/p>/g, '<p class="fig">$1</p>')
      .replace(
        /<p>\s*(<img\b[^>]*>)\s*<em>([\s\S]*?)<\/em>\s*<\/p>/g,
        '<p class="fig fig-credited">$1<span class="fig-credit">$2</span></p>'
      )
      .replace(/<p>(\s*<strong>\s*Why it matters)/gi, '<p class="callout callout-why">$1')
      .replace(
        /<p>(\s*<strong>\s*(What to steal|Steal this|The idea to steal))/gi,
        '<p class="callout callout-steal">$1'
      );

  const out = [];
  if (intro && intro.trim()) out.push(`<div class="sec-intro">${mark(intro)}</div>`);
  parts.forEach((part, i) => {
    const s = sections[i] || { story: false };
    let chunk = mark(part).replace(
      /^(<h2[^>]*>)\s*(\d+)\.\s+/,
      '$1<span class="h2-num">$2. </span>'
    );
    const cls = ['sec', s.story ? 'sec-story' : 'sec-close'];
    if (s.days) cls.push('sec-days');
    if (/class="fig[" ]/.test(chunk)) cls.push('sec-has-fig');
    const head = s.story
      ? `<p class="sec-n" aria-hidden="true">${String(s.n).padStart(2, '0')}</p>` +
        `<p class="sec-label">${word} ${s.n} of ${s.total}</p>`
      : '';
    out.push(`<section class="${cls.join(' ')}">${head}${chunk}</section>`);
  });
  return out.join('\n');
}
