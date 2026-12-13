// @ts-check
import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';

// On GitHub Pages the deploy workflow passes the site origin and the base path
// (for a project repository that is "/<repo-name>"), so nothing here depends on
// the repository name. Locally the site runs at the root.
const site = process.env.SITE_URL || 'http://localhost:4321';
const base = process.env.BASE_PATH || '/';

export default defineConfig({
  site,
  base,
  integrations: [mdx()],
});
