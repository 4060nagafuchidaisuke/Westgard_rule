--------------------------------------------------
#内部精度管理用ツール
###　Levey-Jennings Chart & Westgard Rules

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Framework-FF4B4B?logo=streamlit)
![Pandas](https://img.shields.io/badge/pandas-Data%20Analysis-150458?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C)
![GitHub](https://img.shields.io/badge/Git-Version%20Control-F05032?logo=git)
![License](https://img.shields.io/badge/License-MIT-green)

##概要
臨床検査室で実施される**内部精度管理（Internal Quality Control：IQC）**を支援するWebアプリケーションです。
Levey-Jennings管理図の作成から、Westgardルールによる品質判定、PDF・Excelレポート出力までを一貫して行えるよう設計しています。
**「業務を理解した上で設計された、実務志向の品質管理ツール」**として開発しています。

##このプロジェクトについて
私は臨床検査技師として17年以上勤務し、

- 精度管理責任者
- 品質保証（Quality Assurance）
- 内部精度管理（Internal Quality Control）
- Levey-Jennings管理図
- Westgardルール運用
- 標準化
- 業務改善

に携わってきました。その実務経験を活かし、**現場で本当に使える品質管理ツール**を目指して設計・開発しました。

- 業務フローの理解
- 保守性
- 拡張性
- 責務分離
- モジュール設計

を重視し作成しています。

---
# ✨ Features

本アプリケーションでは以下の機能を実装しています。

## データ処理

- CSVアップロード
- 日付列選択
- 測定項目選択
- 表示期間指定
- 日付変換
- 数値変換
- 欠損値除外

---

## 統計処理

- 平均値
- 標準偏差
- 管理限界（±2SD）
- 管理限界（±3SD）

---

## Levey-Jennings管理図

- 測定値プロット
- 平均線
- ±2SD表示
- ±3SD表示
- 異常点マーキング
- Westgardルール別表示

---

## Westgard Rules

実装済みルール

- ✅ 1-2s
- ✅ 1-3s
- ✅ 2-2s
- ✅ R-4s
- ✅ 4-1s
- ✅ 10x

ルール判定は描画処理から完全に分離し、

保守性・拡張性を重視した設計としています。

---

## レポート出力

- PDF出力
- Excel出力
- 印刷対応

---

# 📷 スクリーンショット
・トップ画面
<img width="1920" height="1032" alt="スクリーンショット 2026-07-11 114331" src="https://github.com/user-attachments/assets/ee96fb13-29d7-4cd0-ad1e-a595f0a71486" />
・CSV　Upload画面
<img width="1920" height="1032" alt="スクリーンショット 2026-07-11 114344" src="https://github.com/user-attachments/assets/e8a30eea-a5f5-4a93-9fdd-1c1831a301e6" />
・分析実行後画面
<img width="1920" height="1032" alt="スクリーンショット 2026-07-11 114408" src="https://github.com/user-attachments/assets/94d5aede-b451-4ec9-a3cb-b6163f95420b" />
・コメント入力画面
<img width="1920" height="1032" alt="スクリーンショット 2026-07-11 114419" src="https://github.com/user-attachments/assets/2fe940ba-7ef1-4bc8-ab65-908c9871b641" />
・PDF画面
<img width="1920" height="1032" alt="スクリーンショット 2026-07-11 114452" src="https://github.com/user-attachments/assets/8fc49e16-26b3-4030-ac1a-67134d9c2a1c" />

# 🚀 Highlights

このプロジェクトで特に意識したポイント

- 実務経験を設計へ反映
- 業務知識をソフトウェアへ落とし込む設計
- UI・統計処理・判定・描画・出力の責務分離
- 保守性を考慮したモジュール構成

##システム構成図
```text
Westgard_rule
│
├── app.py
├── analyzer.py
├── limits.py
├── rules.py
├── plotter.py
├── reporter.py
├── models.py
│
├── clinical_data.csv
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
│
├── images
│   ├── top.png
│   ├── upload.png
│   ├── chart.png
│   ├── westgard.png
│   └── report.png
│
└── .venv
```

---

## 責務設計図

### app.py

**役割**

- UI表示
- CSV読込
- 測定項目選択
- 表示期間指定
- 各モジュールの呼び出し

アプリケーション全体の司令塔として動作します。

---

### analyzer.py

**役割**

- DataFrame生成
- 日付変換
- 数値変換
- 欠損値除外
- 平均値
- 標準偏差
- LJData生成

統計処理のみを担当し、描画処理は行いません。

---

### limits.py

**役割**

- 平均値
- ±2SD
- ±3SD

管理限界の計算のみを担当します。

---

### rules.py

**役割**

Westgardルール判定

実装済み

- 1-2s
- 1-3s
- 2-2s
- R-4s
- 4-1s
- 10x

判定ロジックのみを担当し、

描画処理とは完全に分離しています。

---

### plotter.py

**役割**

Levey-Jennings管理図の描画

担当

- 折れ線グラフ
- 平均線
- ±2SD
- ±3SD
- 異常点マーキング
- ルール別表示

描画以外の処理は持たせていません。

---

### reporter.py

**役割**

レポート生成

- PDF
- Excel
- 印刷

出力機能のみを担当します。

---

### models.py

dataclass

```python
@dataclass
class LJData:
```

保持データ

- dates
- values
- mean
- sd

アプリケーション全体で利用するデータモデルとして設計しています。

---

##使用技術
| Category | Technology |
|-----------|------------|
| Language | Python 3.12 |
| Framework | Streamlit |
| Data Analysis | pandas |
| Visualization | matplotlib |
| Data Model | dataclass |
| Report | ReportLab / openpyxl |
| Version Control | Git |
| Repository | GitHub |
| Development Environment | WSL2 (Ubuntu) |
| Virtual Environment | Python venv |
| IDE | Visual Studio Code |

---

##インストール
```bash
pip install -r requirements.txt
```

---


##使い方
```bash
streamlit run app.py
```

ブラウザで以下のURLへアクセスします。

```
http://localhost:8501
```
サンプルデータは
clinical_data.csv

---

##設計思想
本プロジェクトで最も重視したのは、**「現場で長く運用できる品質管理ツール」を実現するための設計**です。
単にLevey-Jennings管理図やWestgardルールを実装することではなく、**業務要件をソフトウェア設計へ落とし込むこと**を目的としました。
臨床検査室では、品質管理ツールは一度作って終わりではありません。

- 新しいWestgardルールの追加
- レポート様式の変更
- 管理項目の追加
- 将来的な機能拡張

など、継続的な改善が求められます。

そのため、本プロジェクトでは**保守性・拡張性・再利用性**を重視したアーキテクチャを採用しています。
今後の展望

--------------------------------------------------
