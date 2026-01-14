#!/usr/bin/env python3
"""
機密情報マスク処理スクリプト

生データから機密情報を検出し、マスク処理を行う。
処理後のデータは processed-data/ に出力される。

使用方法:
    python scripts/mask_sensitive_data.py raw-data/sample-teams-chat.txt
"""

import re
import sys
from pathlib import Path
from datetime import datetime


class SensitiveDataMasker:
    """機密情報をマスクするクラス"""

    def __init__(self):
        # マスク処理のカウンター（同一セッション内でユニークな識別子を生成）
        self.person_counter = {}
        self.company_counter = {}
        self.project_counter = {}

    def mask_email(self, text: str) -> str:
        """メールアドレスをマスク"""
        pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
        return re.sub(pattern, '[email@example.com]', text)

    def mask_phone(self, text: str) -> str:
        """電話番号をマスク"""
        # 携帯電話番号
        pattern = r'0[789]0-\d{4}-\d{4}'
        text = re.sub(pattern, '[PHONE_REDACTED]', text)
        # 固定電話
        pattern = r'0\d{1,4}-\d{1,4}-\d{4}'
        text = re.sub(pattern, '[PHONE_REDACTED]', text)
        return text

    def mask_url(self, text: str) -> str:
        """URLをマスク（環境固有の情報を含むもの）"""
        # Power Automate の環境URLなど
        pattern = r'https://make\.powerautomate\.com/environments/[^\s]+'
        text = re.sub(pattern, '[POWERAUTOMATE_URL_REDACTED]', text)
        return text

    def mask_person_name(self, text: str, names: list[str]) -> str:
        """人名をマスク（指定されたリストに基づく）"""
        for name in names:
            if name not in self.person_counter:
                self.person_counter[name] = f"担当者{chr(65 + len(self.person_counter))}"
            text = text.replace(name, f"[{self.person_counter[name]}]")
        return text

    def mask_company_name(self, text: str, companies: list[str]) -> str:
        """企業名をマスク（指定されたリストに基づく）"""
        for company in companies:
            if company not in self.company_counter:
                self.company_counter[company] = f"企業{chr(65 + len(self.company_counter))}"
            text = text.replace(company, f"[{self.company_counter[company]}]")
        return text

    def mask_project_name(self, text: str, projects: list[str]) -> str:
        """プロジェクト名をマスク（指定されたリストに基づく）"""
        for project in projects:
            if project not in self.project_counter:
                self.project_counter[project] = f"プロジェクト{chr(65 + len(self.project_counter))}"
            text = text.replace(project, f"[{self.project_counter[project]}]")
        return text

    def process(self, text: str, config: dict = None) -> str:
        """
        テキストに対してマスク処理を実行

        Args:
            text: 処理対象のテキスト
            config: マスク対象の設定（人名、企業名、プロジェクト名のリスト）

        Returns:
            マスク処理後のテキスト
        """
        config = config or {}

        # 自動検出によるマスク
        text = self.mask_email(text)
        text = self.mask_phone(text)
        text = self.mask_url(text)

        # 設定に基づくマスク
        if 'persons' in config:
            text = self.mask_person_name(text, config['persons'])
        if 'companies' in config:
            text = self.mask_company_name(text, config['companies'])
        if 'projects' in config:
            text = self.mask_project_name(text, config['projects'])

        return text


def main():
    if len(sys.argv) < 2:
        print("使用方法: python mask_sensitive_data.py <入力ファイル>")
        print("例: python scripts/mask_sensitive_data.py raw-data/sample-teams-chat.txt")
        sys.exit(1)

    input_path = Path(sys.argv[1])

    if not input_path.exists():
        print(f"エラー: ファイルが見つかりません: {input_path}")
        sys.exit(1)

    # 出力先の設定
    output_dir = Path("processed-data")
    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_path = output_dir / f"masked_{timestamp}_{input_path.name}"

    # マスク対象の設定（実運用では設定ファイルから読み込む）
    config = {
        'persons': ['田中太郎', '佐藤花子', '山田一郎'],
        'companies': ['株式会社XYZコーポレーション', 'example-corp'],
        'projects': ['ABCプロジェクト'],
    }

    # 処理実行
    masker = SensitiveDataMasker()

    print(f"入力ファイル: {input_path}")
    print(f"出力ファイル: {output_path}")
    print("-" * 50)

    with open(input_path, 'r', encoding='utf-8') as f:
        original_text = f.read()

    masked_text = masker.process(original_text, config)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(masked_text)

    print("マスク処理が完了しました。")
    print()
    print("【マスク対応表】")
    for original, masked in masker.person_counter.items():
        print(f"  {original} → [{masked}]")
    for original, masked in masker.company_counter.items():
        print(f"  {original} → [{masked}]")
    for original, masked in masker.project_counter.items():
        print(f"  {original} → [{masked}]")


if __name__ == "__main__":
    main()
