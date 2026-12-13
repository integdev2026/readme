// llms.txt: a Markdown summary of the site for AI tools.
// Served as a server route, not a file in public/, because Wix hosting replaces a static /llms.txt with its own.
import type { APIRoute } from 'astro';
import body from '../data/llms.md?raw';

export const prerender = false;

export const GET: APIRoute = () =>
  new Response(body, {
    headers: { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'public, max-age=3600' },
  });
