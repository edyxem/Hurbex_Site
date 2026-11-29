// Reads the news written as Markdown files in content/news/.
// File name: <date>-<slug>.<lang>.md, for example 2026-11-27-beta-ouverte-5-decembre.fr.md
// The top of each file (between the two --- lines) is the "front matter": date, category, title…
import type { Lang } from '../i18n/i18n';

export const CATEGORIES = ['version', 'nouveaute', 'avenir', 'correctif', 'coulisses'] as const;
export type Category = (typeof CATEGORIES)[number];

export type News = {
  slug: string;
  lang: Lang;
  date: string; // 2026-11-27
  category: Category;
  title: string;
  summary: string; // text of the card in the news list
  lead?: string; // first paragraph of the article (summary when missing)
  image?: string; // name of an app screenshot, e.g. "home"
  featured: boolean; // shown big at the top of the news page
  body: string; // the article itself, in Markdown
};

// Vite puts the text of every file in the site when it builds it.
const files = import.meta.glob('../../content/news/*.md', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;

function parse(path: string, raw: string): News | null {
  const name = /(\d{4}-\d{2}-\d{2})-(.+)\.(fr|en)\.md$/.exec(path);
  if (!name) return null;
  const m = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?([\s\S]*)$/.exec(raw);
  const meta: Record<string, string> = {};
  for (const line of (m ? m[1] : '').split(/\r?\n/)) {
    const kv = /^(\w+)\s*:\s*(.*)$/.exec(line);
    if (kv) meta[kv[1]] = kv[2].trim().replace(/^"(.*)"$/, '$1');
  }
  const category = (CATEGORIES as readonly string[]).includes(meta.category) ? (meta.category as Category) : 'nouveaute';
  return {
    slug: name[2],
    lang: name[3] as Lang,
    date: meta.date || name[1],
    category,
    title: meta.title || name[2],
    summary: meta.summary || '',
    lead: meta.lead || undefined,
    image: meta.image || undefined,
    featured: meta.featured === 'true',
    body: m ? m[2].trim() : raw,
  };
}

const ALL = Object.entries(files)
  .map(([p, raw]) => parse(p, raw))
  .filter((n): n is News => n !== null);

/** Every news in this language, newest first. A news missing in English shows in French. */
export function allNews(lang: Lang): News[] {
  const bySlug = new Map<string, News>();
  for (const n of ALL) {
    const prev = bySlug.get(n.slug);
    if (!prev || n.lang === lang) bySlug.set(n.slug, n);
  }
  return [...bySlug.values()].sort((a, b) => b.date.localeCompare(a.date) || a.slug.localeCompare(b.slug));
}

export function findNews(lang: Lang, slug: string): News | undefined {
  return allNews(lang).find((n) => n.slug === slug);
}

/** About 200 words read per minute. */
export function readMinutes(n: News): number {
  const words = `${n.lead ?? n.summary} ${n.body}`.split(/\s+/).filter(Boolean).length;
  return Math.max(1, Math.round(words / 200));
}
