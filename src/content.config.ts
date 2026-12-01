import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const seriesPart = z.object({
  name: z.string(),
  part: z.number(),
});

const blog = defineCollection({
  loader: glob({ pattern: '**/[^_]*.{md,mdx}', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(),
    excerpt: z.string().optional(),
    date: z.coerce.date(),
    reading_time: z.string().optional(),
    categories: z.array(z.string()).default([]),
    tags: z.array(z.string()).default([]),
    hero_image: z.string().optional(),
    // One series, or a list when a post belongs to more than one.
    series: z.union([seriesPart, z.array(seriesPart)])
      .optional()
      .transform((s) => (s === undefined ? [] : Array.isArray(s) ? s : [s])),
    comments: z.boolean().default(true),
    draft: z.boolean().default(false),
  }),
});

export const collections = { blog };
