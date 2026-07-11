import pandas as pd
import numpy as nm
import matplotlib.pyplot as plt
import analyzer as nlyz
import plotter as plr


# 日本語化
plt.rcParams['font.family'] = 'IPAexGothic'

TARGET_COLUMNS = ['ALP', '総蛋白(TP)', '尿素窒素']

# CSVファイルの読み込み
def load_csv(path: str) -> pd.DataFrame:
    try:
        df = pd.read_csv('clinical_data.csv')
        print("読み込み成功！")
        return df

    except FileNotFoundError:
        print("エラー：CSVファイルが見つかりません。パスを確認してください。")
        exit()

# 平均値、標準偏差、±2SD、±3SDラインのデータ作成
def process_item(df: pd.DataFrame, target: str):
    print(f"\n---{target}の処理を開始！---")

    # 欠損データの確認
    data_series = df[target].dropna()

    if data_series.empty:
        print(f"⚠️:{target}はデータが1件も無いのでスキップします。")
        return

    # analyzer.pyの関数を呼び出す
    result = nlyz.analyze_item(data_series)

    print(f"--- {target} の分析完了 ---")
    print(f"平均: {result['mean']:.2f}")
    print(f"SD: {result['sd']:.2f}")

    # plotter.pyを使用し、グラフを作成
    plr.plot_levey_jennings(
        df=df,
        target=target,
        stats=result
    )

def main():
    df = load_csv('clinical_data.csv')

    for target in TARGET_COLUMNS:
        process_item(df, target)

    print("\n✅ すべての項目のグラフ作成が完了しました！")

if __name__ == "__main__":
    main()