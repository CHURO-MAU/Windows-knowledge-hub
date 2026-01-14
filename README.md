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

## 4. ディレクトリ構成

```
.
├── README.md                    # プロジェクト概要（本ファイル）
├── CLAUDE.md                    # Claude Code用の指示ファイル
├── .gitignore                   # Git除外設定
│
├── .claude/
│   └── settings.json            # Claude Code 権限設定（チーム共有）
│
├── .github/
│   └── workflows/
│       └── deploy.yml           # GitHub Pages 自動デプロイ設定
│
├── website/                     # Docusaurus サイト
│   ├── docusaurus.config.ts     # サイト設定
│   ├── package.json
│   ├── docs/                    # 公開用ドキュメント
│   │   ├── intro.md             # トップページ
│   │   ├── power-platform/      # Power Platform関連
│   │   ├── copilot/             # Copilot関連
│   │   └── vba/                 # VBA関連
│   └── src/                     # カスタムコンポーネント等
│
├── docs/                        # プロジェクト関連ドキュメント
│   ├── prototype-presentation.md    # プロトタイプ説明資料
│   └── internal-access-proposal.md  # 社内限定アクセス化提案
│
├── scripts/                     # Pythonスクリプト
│   ├── README.md                # スクリプト使用方法
│   └── mask_sensitive_data.py   # 機密情報マスク処理
│
├── prompts/                     # AI要約用プロンプト
│   └── summarize-chat.md        # チャット→記事変換テンプレート
│
├── raw-data/                    # 生データ格納（※Git管理外）
└── processed-data/              # マスク処理済みデータ（※Git管理外）
```

### 各ディレクトリの用途

| ディレクトリ | 用途 | Git管理 |
|-------------|------|---------|
| `website/` | Docusaurusサイト本体 | ○ |
| `website/docs/` | 公開用ナレッジドキュメント | ○ |
| `docs/` | プロジェクト関連ドキュメント（提案資料等） | ○ |
| `scripts/` | マスク処理・データ変換用Pythonスクリプト | ○ |
| `prompts/` | AI要約・構造化用のプロンプトテンプレート | ○ |
| `.claude/` | Claude Code 権限設定 | ○ |
| `.github/workflows/` | GitHub Actions 設定 | ○ |
| `raw-data/` | Teams/Slack等から取得した生データ | ✗ |
| `processed-data/` | マスク処理後の中間データ | ✗ |

## 5. チーム体制
* **Project Lead / Tech Lead:** 山口 (情報収集、ディレクション、パイプライン構築、GitHub管理)
* **Operator:** 伊藤 (情報収集、マスク処理確認、コンテンツ作成、検証)
* **Stakeholder / Approver:** 皆川 (上司・決裁者)
* **Advisor:** 上田

## 6. ロードマップ (WBS)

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

## 7. 開発・運用ルール

### 7.1 セキュリティ対応

本プロジェクトでは機密情報の漏洩防止を最優先事項として扱う。

#### Git管理外のデータ

以下のディレクトリは `.gitignore` により Git管理対象外としている：

```
# .gitignore（抜粋）
raw-data/           # 生データ（Teams/Slack/SharePointからの取得データ）
processed-data/     # マスク処理済み中間データ
*.log               # ログファイル
.env                # 環境変数（APIキー等）
```

#### データ処理フロー

```
[生データ] → [マスク処理] → [AI要約] → [レビュー] → [公開]
 raw-data/   scripts/      prompts/     Human-in     docs/
 (Git外)     (Git管理)     (Git管理)    -the-loop   (Git管理)
```

#### マスク処理対象

| 対象 | 処理方法 |
|------|----------|
| 企業名・クライアント名 | `[企業A]`, `[クライアントX]` 等に置換 |
| 個人名 | `[担当者A]`, `[ユーザーB]` 等に置換 |
| メールアドレス | `[email@example.com]` に置換 |
| 電話番号・住所 | 削除または `[REDACTED]` に置換 |
| プロジェクト固有ID | 汎用的な名称に置換 |

### 7.2 リポジトリ設定

* リポジトリは必ず **Private** に設定する
* ブランチ保護ルールを設定し、mainへの直接pushを禁止（推奨）

### 7.3 コントリビューション

* ドキュメントの修正・追加はPull Requestベースで行う
* マスク処理の確認は必ず人間がレビューする（Human-in-the-loop）

### 7.4 AI Assistant Policy

* 常にフラットな視点で建設的な意見を出すこと
* セキュリティリスクや設計上の懸念がある場合は躊躇なく指摘すること
* 機密情報が含まれている可能性のあるデータを受け取った場合は即座に警告すること

### 7.5 Claude Code 権限設定

本プロジェクトでは、Claude Code（CLI）の操作範囲を `.claude/settings.local.json` で制限している。

#### 許可されている操作（allow）

| 操作 | 対象 | 用途 |
|------|------|------|
| Read | `*.md`, `*.txt`, `*.docx`, `*.pdf` | ドキュメントの読み取り・レビュー |
| Read | `*.py` | スクリプトの読み取り・分析 |
| Write | `*.md`, `*.txt` | ドキュメントの作成・編集 |
| Write | `*.py` | マスク処理スクリプト等の開発 |
| Bash | `python scripts/*.py` | `scripts/`配下のPython実行のみ |

#### 拒否されている操作（deny）

| カテゴリ | 対象 | 理由 |
|----------|------|------|
| 管理者・破壊系 | `sudo`, `rm -rf` | 意図しないシステム変更・データ削除の防止 |
| 外部通信 | `curl`, `wget`, `nc` | 不正な外部通信の防止 |
| 機密情報 | `.env*`, `id_rsa`, `id_ed25519` | APIキー・SSH鍵等の漏洩防止 |
| DB操作 | `psql`, `mysql` | データベースへの直接操作の防止 |
| パッケージ操作 | `npm` | 不要な依存関係変更の防止 |

#### 設定ファイルの場所

| ファイル | 用途 | Git管理 |
|----------|------|---------|
| `.claude/settings.json` | チーム共有設定 | ○ |
| `.claude/settings.local.json` | 個人用上書き設定 | ✗ |

> **Note:** チーム共有設定は `settings.json` で管理。
> 個人的にカスタマイズしたい場合は `settings.local.json` を作成して上書き可能（Git管理外）。