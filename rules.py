from typing import Dict, List


def evaluate_westgard(dates, values, mean: float, sd: float) -> Dict[str, List[str]]:
    """
    Westgardルール判定

    Parameters
    ----------
    dates : iterable
        測定日配列
    values : iterable
        測定値配列
    mean : float
        平均
    sd : float
        標準偏差

    Returns
    -------
    dict
        各Westgardルールに該当した日付一覧
        {
            "1_2s": ["2026-04-01"],
            "1_3s": ["2026-04-18"],
            "2_2s": [],
            "R_4s": [],
        }
    """

    violations = {
        "1_2s": [],
        "1_3s": [],
        "2_2s": [],
        "R_4s": [],
    }

    dates = list(dates)
    values = list(values)

    for i, v in enumerate(values):
        current_date = dates[i].strftime("%Y-%m-%d")

        # =========================
        # 1-3s / 1-2s
        # =========================
        # 3SD超えは1_3s優先
        # 1_2sとは重複させない
        if abs(v - mean) > 3 * sd:
            violations["1_3s"].append(current_date)
        elif abs(v - mean) > 2 * sd:
            violations["1_2s"].append(current_date)

        # 2点目以降で判定
        if i == 0:
            continue

        prev = values[i - 1]

        # =========================
        # 2-2s
        # =========================
        # 連続2点が同じ側で2SD超え
        if (v > mean + 2 * sd and prev > mean + 2 * sd) or \
           (v < mean - 2 * sd and prev < mean - 2 * sd):
            violations["2_2s"].append(current_date)

        # =========================
        # R-4s
        # =========================
        # 連続2点が平均を跨いで反対側
        # かつ差が4SD超え
        opposite_sides = (
            (v > mean and prev < mean) or
            (v < mean and prev > mean)
        )

        if opposite_sides and abs(v - prev) > 4 * sd:
            violations["R_4s"].append(current_date)

    return violations