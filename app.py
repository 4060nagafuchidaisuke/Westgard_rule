import streamlit as st
import pandas as pd
import analyzer as nlyz
import plotter as plr
import limits as lm
import reporter as rpt
import rules as rl
from rules import evaluate_westgard
from plotter import plot_levey_jennings

def format_westgard_messages(violations: dict) -> list[dict]:
    """
    Westgard判定結果を画面表示向けメッセージへ整形
    """
    messages = []

    rule_map = {
        "1_2s": {
            "level": "警告",
            "title": "1-2s",
            "message": "1点が ±2SD を超えています",
        },
        "1_3s": {
            "level": "棄却",
            "title": "1-3s",
            "message": "1点が ±3SD を超えています",
        },
        "2_2s": {
            "level": "棄却",
            "title": "2-2s",
            "message": "連続2点が同じ側で ±2SD を超えています",
        },
        "R_4s": {
            "level": "棄却",
            "title": "R-4s",
            "message": "連続2点が平均を跨いで 4SD 以上変動しています",
        },
    }

    for rule, hit_dates in violations.items():
        if not hit_dates:
            continue

        info = rule_map[rule]

        messages.append({
            "level": info["level"],
            "title": info["title"],
            "message": info["message"],
            "count": len(hit_dates),
            "dates": hit_dates,
            "details": [f"{d}" for d in hit_dates],
        })

    return messages

st.title("精度管理ツール（Levey-Jennings）")

# CSVアップロード
uploaded_file = st.file_uploader("CSVファイルを選択してください", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.write("データプレビュー")
    st.dataframe(df.head())

    # カラム選択
    # 測定日列チェック
    if "測定日" not in df.columns:
        st.error("CSVに『測定日』列がありません。")
        st.stop()
    
    # 日付列固定 
    date_col =  "測定日"

    # 分析項目候補（測定日を除外）
    value_candidates = [
    col for col in df.columns
    if col != date_col and pd.api.types.is_numeric_dtype(df[col])
    ]

    if not value_candidates:
        st.error("分析可能な数値列がありません。")
        st.stop()

    value_col = st.selectbox("分析項目を選択してください", value_candidates)

    # 2. 日付列を datetime に変換
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")

    # 3. 抽出期間
    start_date = st.date_input("開始日", df[date_col].min().date())
    end_date = st.date_input("終了日", df[date_col].max().date())

    if start_date > end_date:
        st.warning("終わりの期間が開始日よりの前になっています。")

    if st.button("分析実行"):
        if start_date > end_date:
            st.stop()

        # 期間フィルタ
        filtered_df = df[
            (df[date_col].dt.date >= start_date) & (df[date_col].dt.date <= end_date)
            ]

        if filtered_df.empty:
            st.warning("指定期間にデータがありません。")
            st.stop()

        # 元データ取得
        date_series = filtered_df[date_col]
        value_series = filtered_df[value_col]

        # 型チェック（元データ）
        if not pd.api.types.is_numeric_dtype(value_series):
            st.warning("数値列ではありません。数値に変換します。")

        # 統計計算(analyzer.py)
        stats = nlyz.analyze_item(date_series, value_series)

        # 管理限界(limits.py)
        limits = lm.calculate_limit(stats.mean, stats.sd)

        st.write("### 分析結果")
        st.write(f"平均: {stats.mean:.2f}")
        st.write(f"SD:{stats.sd:.2f}")

        # Westgard判定（1回だけ）
        westgard_results = evaluate_westgard(
            stats.dates,
            stats.values,
            stats.mean,
            stats.sd
        )

        # Westgard判定(rules.py)
        messages = format_westgard_messages(westgard_results)

        st.subheader("Westgard判定")

        if not messages:
            st.success("異常判定はありませんでした")
        else:
            for msg in messages:
                text = (
                    f"【{msg['title']}】{msg['level']}："
                    f"{msg['message']}（{msg['count']}件）"
                )

                detail_text = "該当：" + ", ".join(msg["details"])

                if msg["level"] == "警告":
                    st.warning(text)
                    st.caption(detail_text)
                else:
                    st.error(text)
                    st.caption(detail_text)

        # グラフ
        fig = plot_levey_jennings(stats, westgard_results)
        st.session_state.stats = stats
        st.session_state.fig = fig
        st.session_state.value_col = value_col
        st.session_state.start_date = start_date
        st.session_state.end_date = end_date
        st.session_state.westgard_results = westgard_results
    
    if "fig" in st.session_state:
        st.pyplot(st.session_state.fig)

    # コメント欄
    if "fig" in st.session_state and "stats" in st.session_state:
        if "qc_comment" not in st.session_state:
            st.session_state.qc_comment = ""

        if "pdf_bytes" not in st.session_state:
            st.session_state.pdf_bytes = None

        st.subheader("コメント")

        st.text_area(
            "所見・対応・確認内容を入力",
            placeholder="例）\n・4/26 試薬交換後に再測定\n・キャリブレーション再実施\n・管理値復帰を確認",
            height=180,
            key="qc_comment"
        )

        if st.button("PDF更新"):
            try:
                st.session_state.pdf_bytes = rpt.export_pdf(
                    fig=st.session_state.fig,
                    stats=st.session_state.stats,
                    analyte_name=st.session_state.value_col,
                    comment=st.session_state.qc_comment,
                    westgard_results=st.session_state.westgard_results,
                )
                st.success("PDFを更新しました")

            except Exception as e:
                st.session_state.pdf_bytes = None
                st.error(f"PDF生成エラー: {e}")

        

        if st.session_state.get("pdf_bytes") is not None:
 

            st.download_button(
                label="PDFダウンロード",
                data=st.session_state.pdf_bytes,
                file_name=f"{st.session_state.value_col}_LeveyJennings_Report.pdf",
                mime="application/pdf"
            )
        else:
            st.info("PDFを更新するとダウンロード可能になります。")