import { defineConfig } from 'astro/config';
import mdx from '@astrojs/mdx';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';
import { satteri } from '@astrojs/markdown-satteri';
import { transformerMetaHighlight } from '@shikijs/transformers';
import { peleDiagrams } from './src/plugins/pele-diagrams.ts';
import { localEditor } from './src/integrations/local-editor/index.ts';

// https://astro.build/config
export default defineConfig({
  site: 'https://stacktoheap.com',
  vite: {
    plugins: [tailwindcss()],
  },
  // Astro 7 defaults this to 'jsx', which drops whitespace between inline
  // elements. `true` keeps the Astro 5 HTML-aware compression.
  compressHTML: true,
  // localEditor adds /_edit under `astro dev` only.
  integrations: [mdx(), sitemap(), localEditor()],
  markdown: {
    processor: satteri({
      hastPlugins: [peleDiagrams],
    }),
    syntaxHighlight: {
      type: 'shiki',
      excludeLangs: ['mermaid'],
    },
    shikiConfig: {
      themes: {
        light: 'github-light',
        dark: 'github-dark',
      },
      wrap: true,
      // ```lang {2-4} highlights those lines (class "highlighted" on each, styled in global.css).
      transformers: [transformerMetaHighlight()],
    },
  },
});
