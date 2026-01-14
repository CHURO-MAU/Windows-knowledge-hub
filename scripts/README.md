# Scripts - マスク処理スクリプト

このディレクトリには、機密情報のマスク処理に使用するスクリプトが含まれています。

---

## mask_sensitive_data.py

生データから機密情報を検出・置換し、安全なデータを出力するPythonスクリプト。

### 前提条件

- Python 3.10 以上
- 追加ライブラリ不要（標準ライブラリのみ使用）

### 使用方法

```bash
# プロジェクトルートから実行
python3 scripts/mask_sensitive_data.py <入力ファイル>

# 例
python3 scripts/mask_sensitive_data.py raw-data/sample-teams-chat.txt
```

### 入出力

| 項目 | パス |
|------|------|
| 入力 | 引数で指定したファイル（例: `raw-data/*.txt`） |
| 出力 | `processed-data/masked_YYYYMMDD_HHMMSS_<元ファイル名>` |

### マスク対象

#### 自動検出（正規表現）

| 対象 | 検出パターン | 置換後 |
|------|-------------|--------|
| メールアドレス | `xxx@xxx.xxx` | `[email@example.com]` |
| 携帯電話番号 | `0X0-XXXX-XXXX` | `[PHONE_REDACTED]` |
| 固定電話番号 | `0X-XXXX-XXXX` | `[PHONE_REDACTED]` |
| Power Automate URL | `https://make.powerautomate.com/environments/...` | `[POWERAUTOMATE_URL_REDACTED]` |

#### 設定ベース（リスト指定）

| 対象 | 置換後 |
|------|--------|
| 人名 | `[担当者A]`, `[担当者B]`, ... |
| 企業名 | `[企業A]`, `[企業B]`, ... |
| プロジェクト名 | `[プロジェクトA]`, `[プロジェクトB]`, ... |

### 設定のカスタマイズ

現在、マスク対象の人名・企業名・プロジェクト名はスクリプト内にハードコードされています。

```python
# mask_sensitive_data.py 内の config を編集
config = {
    'persons': ['田中太郎', '佐藤花子', '山田一郎'],  # ← ここを変更
    'companies': ['株式会社XYZコーポレーション', 'example-corp'],
    'projects': ['ABCプロジェクト'],
}
```

> **TODO（本番運用時）:** 外部の設定ファイル（JSON/YAML）から読み込むように改修予定

### 実行例

#### 入力（raw-data/sample.txt）

```
田中太郎 (tanaka.taro@example-corp.co.jp) [14:30]
ABCプロジェクトの件でご連絡です。
株式会社XYZコーポレーションの担当者へ連絡してください。
電話: 090-1234-5678
```

#### コマンド実行

```bash
$ python3 scripts/mask_sensitive_data.py raw-data/sample.txt

入力ファイル: raw-data/sample.txt
出力ファイル: processed-data/masked_20250114_143000_sample.txt
--------------------------------------------------
マスク処理が完了しました。

【マスク対応表】
  田中太郎 → [担当者A]
  株式会社XYZコーポレーション → [企業A]
  ABCプロジェクト → [プロジェクトA]
```

#### 出力（processed-data/masked_20250114_143000_sample.txt）

```
[担当者A] ([email@example.com]) [14:30]
[プロジェクトA]の件でご連絡です。
[企業A]の担当者へ連絡してください。
電話: [PHONE_REDACTED]
```

### クラス構成

```
SensitiveDataMasker
├── mask_email()        # メールアドレスのマスク
├── mask_phone()        # 電話番号のマスク
├── mask_url()          # URLのマスク
├── mask_person_name()  # 人名のマスク（設定ベース）
├── mask_company_name() # 企業名のマスク（設定ベース）
├── mask_project_name() # プロジェクト名のマスク（設定ベース）
└── process()           # 全マスク処理を実行
```

### 今後の改善予定

| 項目 | 内容 |
|------|------|
| 設定ファイル対応 | JSON/YAMLから設定を読み込み |
| バッチ処理 | 複数ファイルの一括処理 |
| 検出精度向上 | 住所、クレジットカード番号等の追加 |
| ログ出力 | 処理履歴のファイル出力 |
| テスト | ユニットテストの追加 |

---

## 注意事項

- **マスク処理後も必ず人間がレビューしてください**（Human-in-the-loop）
- 自動検出には限界があるため、設定リストは適宜更新してください
- 出力ファイルは `processed-data/` に保存されます（Git管理外）
