/**
 * The newsroom: marketing stories Sonora reads and files, sorted by category.
 *
 * Every story lives in src/data/newsroom.json. A scheduled task adds new ones
 * from Sonora HQ after Hazel and Wren have checked them, so nothing in that
 * file is written by hand. A story shows on the site only when `checked` is
 * true, which is the same rule as every Sonora post: nothing public without a
 * proofread and a fact check.
 *
 * `photo` is optional. A story without one gets a drawn category tile, so the
 * page never shows a broken or borrowed image.
 */
import data from '../data/newsroom.json';

export type CategorySlug = 'ai' | 'b2b' | 'brands' | 'grow';

export interface Story {
  id: string;
  date: string;
  category: CategorySlug;
  viral?: boolean;
  title: string;
  summary: string;
  url: string;
  outlet: string;
  photo?: string;
  photoAlt?: string;
  checked: boolean;
  /** Path of the Sonora post that covered the story, when there is one. */
  coveredIn?: string;
}

export const CATEGORIES: {
  slug: CategorySlug;
  name: string;
  blurb: string;
}[] = [
  {
    slug: 'ai',
    name: 'AI in marketing',
    blurb: 'How AI answers, AI ads and AI tools are changing the way buyers find companies.',
  },
  {
    slug: 'b2b',
    name: 'B2B',
    blurb: 'Launches, campaigns and research from companies that sell to other businesses.',
  },
  {
    slug: 'brands',
    name: 'Brands',
    blurb: 'Consumer campaigns, packaging moves and creator partnerships worth knowing about.',
  },
  {
    slug: 'grow',
    name: 'Small business',
    blurb: 'Worked examples and data for local and owner-run businesses.',
  },
];

export const categoryBySlug = (slug: string) =>
  CATEGORIES.find((category) => category.slug === slug);

/**
 * Preview builds (Netlify deploy previews and local runs) show every story so
 * the layout can be reviewed with real data. Production shows checked stories
 * only.
 */
export const SHOW_UNCHECKED = process.env.CONTEXT !== 'production';

export const ALL_STORIES: Story[] = (data.stories as Story[])
  .filter((story) => story.checked || SHOW_UNCHECKED)
  .filter((story) => CATEGORIES.some((c) => c.slug === story.category))
  .sort((a, b) => (a.date === b.date ? a.id.localeCompare(b.id) : b.date.localeCompare(a.date)));

export const UPDATED = data.updated;

export const storiesIn = (slug: CategorySlug) =>
  ALL_STORIES.filter((story) => story.category === slug);

/** Monday of the week a date falls in, as YYYY-MM-DD. */
export const weekOf = (date: string) => {
  const day = new Date(`${date}T12:00:00Z`);
  day.setUTCDate(day.getUTCDate() - ((day.getUTCDay() + 6) % 7));
  return day.toISOString().slice(0, 10);
};

export const formatDay = (date: string, options: Intl.DateTimeFormatOptions = { month: 'short', day: 'numeric' }) =>
  new Date(`${date}T12:00:00Z`).toLocaleDateString('en-US', { ...options, timeZone: 'UTC' });

/** Companies the dashboard counts in story headlines. */
const WATCHED = ['Google', 'ChatGPT', 'OpenAI', 'YouTube', 'LinkedIn', 'TikTok', 'Meta', 'Instagram', 'Amazon', 'Apple', 'Gemini', 'Claude', 'Perplexity', 'Microsoft', 'Salesforce', 'HubSpot', 'Shopify', 'Reddit', 'Pinterest', 'Uber', 'Dove', 'Target', 'Walmart', 'Canva', 'Adobe'];

/** How many headlines in a set of stories name each watched company. */
export const companiesIn = (stories: Story[]) =>
  WATCHED.map((name) => ({
    name,
    count: stories.filter((s) => new RegExp(`\\b${name}\\b`).test(s.title)).length,
  }))
    .filter((c) => c.count > 0)
    .sort((a, b) => b.count - a.count || a.name.localeCompare(b.name));

/**
 * The dashboard's ranking: stories going viral first, then stories Sonora
 * wrote about, then the newest.
 */
export const ranked = (stories: Story[]) =>
  [...stories].sort(
    (a, b) =>
      Number(!!b.viral) - Number(!!a.viral) ||
      Number(!!b.coveredIn) - Number(!!a.coveredIn) ||
      b.date.localeCompare(a.date)
  );

/** Monday of the week before. */
export const weekBefore = (week: string) => {
  const d = new Date(`${week}T12:00:00Z`);
  d.setUTCDate(d.getUTCDate() - 7);
  return d.toISOString().slice(0, 10);
};
