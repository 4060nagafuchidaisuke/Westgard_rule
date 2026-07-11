"""
    平均値と標準偏差から管理限界（±2SD, ±3SD）を計算する
"""

def calculate_limit(mean_val: float, sd_val: float) -> dict:
    return{
        "upper_2sd": mean_val + 2 * sd_val, #2SD上限ライン
        "lower_2sd": mean_val - 2 * sd_val, #2SD下限ライン
        "upper_3sd": mean_val + 3 * sd_val, #3SD上限ライン
        "lower_3sd": mean_val - 3 * sd_val, #3SD下限ライン
    }