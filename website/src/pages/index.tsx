import type {ReactNode} from 'react';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import HomepageFeatures from '@site/src/components/HomepageFeatures';

export default function Home(): ReactNode {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={siteConfig.title}
      description="Windows Knowledge Hub — Power Platform、Copilot、VBAのナレッジ集">
      <main>
        <HomepageFeatures />
      </main>
    </Layout>
  );
}
