import type { APIRoute } from 'astro';
import { SITE } from '../config';

/**
 * While the site is a test version (SITE.indexable = false) every page carries a
 * noindex tag. Google and Bing may fetch pages so they can read that tag (a robots.txt
 * block would hide it from them); every other crawler is turned away.
 */
export const GET: APIRoute = () => {
  const body = SITE.indexable
    ? 'User-agent: *\nAllow: /\n'
    : [
        '# Test version: not for search engines. Pages carry a noindex tag.',
        'User-agent: Googlebot',
        'User-agent: Bingbot',
        'Allow: /',
        '',
        'User-agent: *',
        'Disallow: /',
        '',
      ].join('\n');
  return new Response(body, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
