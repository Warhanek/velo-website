import { defineCollection, reference } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { TOPIC_KEYS } from './config';

const topics = z.array(z.enum(TOPIC_KEYS)).default([]);

/** A project bundles several articles around one goal, such as preparing for a race. */
const projects = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    kicker: z.string().optional(),
    status: z.enum(['planning', 'in-progress', 'done']),
    startDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    location: z.string().optional(),
    topics,
    /** Key numbers shown on cards and at the top of the project page. */
    figures: z.array(z.object({ value: z.string(), label: z.string() })).default([]),
    /** Route outline drawn on cards: one of the route data sets in src/data. */
    sketch: z.enum(['abyss', 'rift200']).optional(),
    featured: z.boolean().default(false),
    draft: z.boolean().default(false),
  }),
});

const articles = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/articles' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    kicker: z.string().optional(),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    topics,
    project: reference('projects').optional(),
    /** Position within its project; lower comes first. */
    order: z.number().default(100),
    draft: z.boolean().default(false),
  }),
});

export const collections = { projects, articles };
