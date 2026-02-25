---
sidebar_position: 2
description: 最終行取得・高速化・配列処理など、Excel VBA の頻出パターンとトラブルシューティングを掲載しています。
---

# Excel マクロ Tips

Excel VBA でよく使うパターンと注意点をまとめています。

## 基本パターン

### 最終行の取得

```vba
' 最終行を取得する（A列基準）
Dim lastRow As Long
lastRow = Cells(Rows.Count, "A").End(xlUp).Row
```

**注意:** 空白セルがあると正しく取得できない場合がある

### 高速化の基本

```vba
Sub 高速処理のテンプレート()
    ' 画面更新を停止
    Application.ScreenUpdating = False
    ' 自動計算を停止
    Application.Calculation = xlCalculationManual

    ' ===== ここに処理を記述 =====

    ' 設定を戻す
    Application.Calculation = xlCalculationAutomatic
    Application.ScreenUpdating = True
End Sub
```

### 配列を使った高速処理

```vba
Sub 配列で高速処理()
    Dim arr As Variant
    Dim i As Long

    ' 範囲を配列に読み込み
    arr = Range("A1:D1000").Value

    ' 配列内で処理（セルアクセスより高速）
    For i = LBound(arr, 1) To UBound(arr, 1)
        arr(i, 2) = arr(i, 1) * 2  ' 例: B列 = A列 × 2
    Next i

    ' 配列を範囲に書き戻し
    Range("A1:D1000").Value = arr
End Sub
```

## トラブルシューティング

### 「実行時エラー 1004」

| 原因 | 対処法 |
|------|--------|
| シートが保護されている | `Unprotect` で保護解除 |
| 範囲指定が不正 | 行・列番号を確認 |
| ファイルが読み取り専用 | ファイルの属性を確認 |

### メモリ不足エラー

- 大量のコピー&ペーストは配列処理に置き換え
- 不要なオブジェクト参照は `Set obj = Nothing` で解放
- セル単位のループを範囲操作に置き換え

## ベストプラクティス

1. **Option Explicit を必ず記述** - 変数の宣言漏れを防止
2. **エラーハンドリングを実装** - `On Error GoTo` でエラー処理
3. **処理前にバックアップ** - 元データを別シートにコピー
4. **コメントを残す** - 処理の意図を明記
5. **モジュール分割** - 機能ごとにプロシージャを分ける

## コード例: 定型レポート生成

```vba
Sub 月次レポート生成()
    On Error GoTo ErrorHandler

    Application.ScreenUpdating = False

    ' 1. データ取得
    Dim wsData As Worksheet
    Set wsData = ThisWorkbook.Sheets("データ")

    ' 2. 集計処理
    ' （実際の集計ロジックをここに記述）

    ' 3. レポート出力
    ' （出力処理をここに記述）

    MsgBox "レポート生成が完了しました", vbInformation

CleanUp:
    Application.ScreenUpdating = True
    Exit Sub

ErrorHandler:
    MsgBox "エラーが発生しました: " & Err.Description, vbCritical
    Resume CleanUp
End Sub
```
