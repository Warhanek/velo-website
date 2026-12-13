/**
 * Site-wide settings. The name is a working title: change it here once it is decided.
 */
export const SITE = {
  name: 'Velo',
  tagline: 'Endurance, gravel and triathlon',
  description:
    'Projects and articles on endurance sport: gravel and road cycling, triathlon, races, routes and training methods.',
  lang: 'en',
  /**
   * Test site: while this is false every page carries a noindex tag and robots.txt
   * turns crawlers away, so search engines do not list the site.
   * Set it to true when the site goes public.
   */
  indexable: false,
} as const;

export const TOPIC_KEYS = ['gravel', 'cycling', 'triathlon', 'endurance', 'racing', 'training'] as const;
export type TopicKey = (typeof TOPIC_KEYS)[number];

export const TOPICS: Record<TopicKey, { label: string; description: string }> = {
  gravel: { label: 'Gravel', description: 'Gravel races, routes and equipment.' },
  cycling: { label: 'Cycling', description: 'Road and endurance cycling.' },
  triathlon: { label: 'Triathlon', description: 'Swim, bike, run: races and preparation.' },
  endurance: { label: 'Endurance', description: 'Long days and how to get through them: pacing, fuelling, water.' },
  racing: { label: 'Races', description: 'Race reports, course analysis and logistics.' },
  training: { label: 'Training', description: 'Training methods, plans and what the research says.' },
};

export const PROJECT_STATUS = {
  planning: 'Planning',
  'in-progress': 'In progress',
  done: 'Done',
} as const;
