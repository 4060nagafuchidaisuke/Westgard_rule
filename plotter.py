import matplotlib.pyplot as plt
from analyzer import LJData
from matplotlib.figure import Figure

# 日本語化
plt.rcParams['font.family'] = 'IPAexGothic'

def plot_levey_jennings(stats, violations=None):
    fig, ax = plt.subplots(figsize=(12, 6))

    # 折れ線
    ax.plot(stats.dates, stats.values, color='blue', linestyle='-', linewidth=1)

    # 通常点
    ax.scatter(
        stats.dates,
        stats.values,
        color='blue',
        s=35,
        label="測定値"
    )

    # 平均線
    ax.axhline(
        stats.mean,
        color='green',
        linestyle='-',
        linewidth=1.2,
        label='平均'
    )

    # ±2SD（黄）
    ax.axhline(
        stats.mean + 2 * stats.sd,
        color='gold',
        linestyle='--',
        linewidth=1,
        label='+2SD'
    )
    ax.axhline(
        stats.mean - 2 * stats.sd,
        color='gold',
        linestyle='--',
        linewidth=1,
        label='-2SD'
    )

    # ±3SD（赤）
    ax.axhline(
        stats.mean + 3 * stats.sd,
        color='red',
        linestyle=':',
        linewidth=1.2,
        label='+3SD'
    )
    ax.axhline(
        stats.mean - 3 * stats.sd,
        color='red',
        linestyle=':',
        linewidth=1.2,
        label='-3SD'
    )

    # Westgard異常点
    if violations:
        abnormal_dates = sorted(set(
            violations.get("1_2s", []) +
            violations.get("1_3s", []) +
            violations.get("2_2s", []) +
            violations.get("R_4s", [])
        ))

        if abnormal_dates:
            abnormal_mask = stats.dates.dt.strftime("%Y-%m-%d").isin(abnormal_dates)

            ax.scatter(
                stats.dates[abnormal_mask],
                stats.values[abnormal_mask],
                s=110,
                facecolors='orange',   # 中塗りオレンジ
                edgecolors='blue',     # 青枠
                linewidths=1.8,
                zorder=5,
                label='異常点'
            )

    ax.set_title("Levey-Jennings Chart")
    ax.set_xlabel("Date")
    ax.set_ylabel("Value")
    ax.legend()
    ax.grid(True, alpha=0.3)

    return fig