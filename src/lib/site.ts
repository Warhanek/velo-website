import { getCollection, type CollectionEntry } from 'astro:content';

/**
 * Builds an internal link that respects the base path (on GitHub Pages the site
 * lives under /<repo-name>/). Use it for every internal href and file link.
 */
export function url(path = ''): string {
  const base = import.meta.env.BASE_URL.replace(/\/+$/, '');
  const clean = path.replace(/^\/+/, '');
  return `${base}/${clean}`;
}

const dateFormat = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
export const formatDate = (d: Date) => dateFormat.format(d);

const visible = ({ data }: { data: { draft: boolean } }) => import.meta.env.DEV || !data.draft;

export async function getArticles(): Promise<CollectionEntry<'articles'>[]> {
  const all = await getCollection('articles', visible);
  return all.sort((a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf() || a.data.order - b.data.order);
}

export async function getProjects(): Promise<CollectionEntry<'projects'>[]> {
  const all = await getCollection('projects', visible);
  return all.sort(
    (a, b) => Number(b.data.featured) - Number(a.data.featured) || b.data.startDate.valueOf() - a.data.startDate.valueOf(),
  );
}

export async function getProjectArticles(projectId: string): Promise<CollectionEntry<'articles'>[]> {
  const all = await getCollection('articles', (e) => visible(e) && e.data.project?.id === projectId);
  return all.sort((a, b) => a.data.order - b.data.order);
}

export const articleUrl = (e: CollectionEntry<'articles'>) => url(`articles/${e.id}/`);
export const projectUrl = (e: CollectionEntry<'projects'>) => url(`projects/${e.id}/`);
export const topicUrl = (topic: string) => url(`topics/${topic}/`);
