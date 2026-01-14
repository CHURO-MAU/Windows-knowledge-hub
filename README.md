# Windows Tool Knowledge Base Project

## 1. プロジェクト概要
Windows関連ツール（Power Platform, Copilot, VBA）に関する社内ナレッジを収集・資産化するためのプロジェクト。
Teamsチャット履歴、SharePoint録画、Slackチャンネルなどの非構造化データを収集し、AIを活用して構造化されたドキュメントサイトとして構築・運用する。

### ターゲット読者
1.  **新規参画メンバー:** 1時間の通読で「何ができるか」「何に注意すべきか」の土地勘を得られること。
2.  **既存メンバー:** 技術的な壁にぶつかった際、検索から3分以内に「具体的な解決策・コード」に到達できること（逆引き辞書）。

## 2. ゴール定義 & コンセプト
* **ストック型ナレッジ:** Wiki形式で整理され、検索性に優れた状態。
* **エンジニアリングフローへの統合:** GitHubを中心に据え、PRベースでの更新やIssue管理を行う。
* **形骸化防止:** 更新通知の自動化や運用ルールの策定により、継続的にメンテナンスされる仕組みを作る。
* **セキュリティファースト:** クライアント固有情報は徹底してマスク処理を行い、汎用的な技術Tipsとして昇華させる。

## 3. 技術スタック & アーキテクチャ
* **Source Data:** Teams chat, SharePoint recordings, Slack channels.
* **Pre-processing:** Python scripts (機密情報の自動マスク処理/置換).
* **Summarization:** AI (Claude/Gemini) による要約・Markdown生成.
* **Repository:** GitHub (Private Repository).
    * *初期段階:* 山口個人アカウントで開発。
    * *完成後:* Organizationへ移管予定。
* **Documentation:** Docusaurus (Markdownベースの静的サイトジェネレーター).
* **Deployment:** GitHub Actions -> GitHub Pages (予定).
* **Dev Environment:** AI統合開発環境 (Antigravity), Claude Code (CLI).

## 4. チーム体制
* **Project Lead / Tech Lead:** 山口 (情報収集、ディレクション、パイプライン構築、GitHub管理)
* **Operator:** 伊藤 (情報収集、マスク処理確認、コンテンツ作成、検証)
* **Stakeholder / Approver:** 皆川 (上司・決裁者)
* **Advisor:** 上田

## 5. ロードマップ (WBS)

### Phase 0: 構想・合意 (〜1/17)
- [ ] プロジェクト設計・アーキテクチャ選定 (山口)
- [ ] 上司への方針提案・承認取得 (山口)
- [ ] パートナー(伊藤)へのオリエン (山口)
- [ ] GitHubリポジトリセットアップ (山口)

### Phase 1: パイプライン構築 & MVP (〜1/30)
**Goal:** 仕組みの3〜4割完成、パイロット記事の公開。
- [ ] **Tech:** 機密情報マスク処理スクリプトの作成 (Python)
- [ ] **Tech:** AI要約プロンプトの設計・検証
- [ ] **Tech:** Docusaurusの基本構築・デプロイ設定
- [ ] **Ops:** 既存データの収集・リスト化 (伊藤)
- [ ] **Ops:** マスク処理テスト・Human-in-the-loop検証 (伊藤)
- [ ] **Ops:** パイロット記事作成 (3〜5件)
- [ ] **Review:** 一次納品レビュー

### Phase 2: 量産 & 運用設計 (〜2/13)
**Goal:** 全データの取り込み、自動通知等の運用確立。
- [ ] コンテンツ拡充 (残りデータ処理)
- [ ] カテゴリ整理・タグ付け
- [ ] **Tech:** 更新通知Botの実装 (GitHub -> Slack/Teams)
- [ ] 運用ガイドライン策定
- [ ] 最終リリース・展開

## 6. 開発・運用ルール
1.  **Security Constraint:**
    * リポジトリは必ず **Private** に設定する。
    * AIにデータを渡す前に、必ずマスク処理（企業名・個人名の削除/置換）を行うこと。
    * 生のログデータはリポジトリにコミットしない（`.gitignore` 設定の徹底）。
2.  **Contribution:**
    * ドキュメントの修正・追加はPull Requestベースで行う。
3.  **AI Assistant Policy:**
    * 常にフラットな視点で建設的な意見を出すこと。
    * セキュリティリスクや設計上の懸念がある場合は躊躇なく指摘すること。