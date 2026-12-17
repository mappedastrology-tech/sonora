/**
 * Blog content collection.
 *
 * Posts are markdown files in src/content/blog/. The filename becomes the URL
 * slug: `the-sonora-method.md` is served at /blog/the-sonora-method.
 *
 * `description` is required because it is the page's meta description. A post
 * without one fails the build rather than shipping an empty tag.
 */
import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ base: './src/content/blog', pattern: '**/*.md' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.coerce.date(),
    /* Set this when a post is revised. It becomes the sitemap's lastmod, so a
       correction is visible to a crawler without faking the original date. */
    updated: z.coerce.date().optional(),
    author: z.string().default('Taylor Corbett'),
    draft: z.boolean().default(false),
    image: z.string().optional(),
    imageAlt: z.string().optional(),
    /* Drives the topic filters on /blog and the post's arch icon. A closed set
       rather than free text, so a typo cannot invent a filter nobody can
       clear. */
    topic: z.enum(['Search', 'Positioning', 'AI answers', 'Measurement']),
    /* One line lifted from the post, shown on the featured card. */
    pullQuote: z.string().optional(),
    /* Which social lane the post belongs to. Picks the page layout; a post
       without one keeps the standard article page. Weekly roundups are also
       recognised by slug (src/lib/post-type.mjs). */
    type: z.enum(['ai-news', 'b2c', 'b2b', 'grow', 'viral', 'guide']).optional(),
    /** Shorter title and description for search results only; the page keeps its own. */
    seoTitle: z.string().max(60).optional(),
    seoDescription: z.string().max(155).optional(),
    /* A short line under the headline. Falls back to a shortened description. */
    dek: z.string().optional(),
    /* Grow your business: the headline numbers and who measured them. */
    stats: z.array(z.object({ value: z.string(), label: z.string() })).optional(),
    statsSource: z.string().optional(),
    /* Viral or Signal: the numbers strip and the dated timeline. */
    numbers: z.array(z.object({ value: z.string(), label: z.string() })).optional(),
    numbersSource: z.string().optional(),
    timeline: z.array(z.object({ date: z.string(), text: z.string() })).optional(),
  }),
});

export const collections = { blog };
