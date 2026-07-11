import pandas as pd
from models import LJData

# 平均値、標準偏差、上下ラインの作成関数
def analyze_item(date_series: pd.Series, value_series: pd.Series) -> LJData: # データ型で返しなさい！意味

    # docstring（ドックストリング）
    """
    平均値・標準偏差・管理限界線を計算する
    """

    df = pd.DataFrame({
        "date": pd.to_datetime(date_series, errors="coerce"),
        "value": pd.to_numeric(value_series, errors="coerce"),
    })

    # 日付または測定値が欠損している行を除外
    df = df.dropna(subset=["date", "value"]).copy()

    if df.empty:
        raise ValueError("有効なデータがありません")

    # 平均値、標準偏差、管理限界値を作成する
    mean_val = df["value"].mean()
    sd_val = df["value"].std()

    # 出力
    return LJData(
        dates = df["date"],
        values = df["value"],
        mean = mean_val,
        sd =  sd_val,
    )
