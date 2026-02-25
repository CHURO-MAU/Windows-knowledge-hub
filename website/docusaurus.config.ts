import { themes as prismThemes } from 'prism-react-renderer';
import type { Config } from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

const config: Config = {
  title: 'Windows Knowledge Hub Project',
  tagline: 'Power Platform / Copilot / VBA のナレッジ集',
  favicon: 'img/favicon.ico',

  future: {
    v4: true,
  },

  url: 'https://CHURO-MAU.github.io',
  baseUrl: '/Windows-knowledge-hub/',

  organizationName: 'CHURO-MAU',
  projectName: 'Windows-knowledge-hub',

  onBrokenLinks: 'warn',

  i18n: {
    defaultLocale: 'ja',
    locales: ['ja'],
  },

  plugins: [
    [
      require.resolve('@easyops-cn/docusaurus-search-local'),
      {
        hashed: true,
        language: ['ja', 'en'],
        indexBlog: false,
        docsRouteBasePath: '/docs',
        searchResultLimits: 8,
      },
    ],
  ],

  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: './sidebars.ts',
          // Please change this to your repo.
          // Remove this to remove the "edit this page" links.
          editUrl:
            'https://github.com/CHURO-MAU/Windows-knowledge-hub/tree/main/website/',
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    // Replace with your project's social card
    image: 'img/docusaurus-social-card.jpg',
    colorMode: {
      respectPrefersColorScheme: true,
    },
    navbar: {
      title: 'Windows Knowledge Hub',
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'tutorialSidebar',
          position: 'left',
          label: 'ドキュメント',
        },
        {
          href: 'https://github.com/CHURO-MAU/Windows-knowledge-hub',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'ドキュメント',
          items: [
            {
              label: 'はじめに',
              to: '/docs/intro',
            },
          ],
        },
        {
          title: 'カテゴリ',
          items: [
            {
              label: 'Power Platform',
              to: '/docs/category/power-platform',
            },
            {
              label: 'Copilot',
              to: '/docs/category/copilot',
            },
            {
              label: 'VBA',
              to: '/docs/category/vba',
            },
          ],
        },
        {
          title: 'リンク',
          items: [
            {
              label: 'GitHub',
              href: 'https://github.com/CHURO-MAU/Windows-knowledge-hub',
            },
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} Windows Knowledge Hub Project`,
    },

    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
