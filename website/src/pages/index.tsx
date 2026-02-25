import type {ReactNode} from 'react';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import HomepageFeatures from '@site/src/components/HomepageFeatures';
import Heading from '@theme/Heading';

import styles from './index.module.css';

function HomepageIntro() {
  return (
    <section className={styles.intro}>
      <div className="container">
        <p className={styles.introLabel}>ナレッジ集</p>
        <Heading as="h1" className={styles.introTitle}>
          Windows Knowledge Hub
        </Heading>
        <p className={styles.introDescription}>
          Power Platform / Copilot / VBA に関する社内ナレッジ集です。<br />
          新規参画メンバーの基礎学習から、技術的な問題の逆引き辞書として活用できます。
        </p>
        <Link to="/docs/intro" className={styles.introLink}>
          はじめに →
        </Link>
      </div>
    </section>
  );
}

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={siteConfig.title}
      description="Windows Knowledge Hub — Power Platform、Copilot、VBAのナレッジ集">
      <main>
        <HomepageIntro />
        <HomepageFeatures />
      </main>
    </Layout>
  );
}
