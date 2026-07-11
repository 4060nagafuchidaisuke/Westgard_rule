from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont


def _format_westgard(results: dict) -> str:
    """
    Westgard結果をPDF表示用テキストへ整形
    """
    if not results:
        return "Westgard判定：なし"

    lines = ["Westgard判定"]

    labels = {
        "1_2s": "1-2s（警告）",
        "1_3s": "1-3s（棄却）",
        "2_2s": "2-2s（棄却）",
        "R_4s": "R-4s（棄却）",
    }

    has_any = False
    for key, label in labels.items():
        vals = results.get(key, [])
        if vals:
            has_any = True
            joined = ", ".join(str(v) for v in vals)
            lines.append(f"・{label}: {joined}")

    if not has_any:
        lines.append("・違反なし")

    return "<br/>".join(lines)

def _format_warning_summary(results: dict) -> str:
    """
    コメント欄下に表示する
    警告 / 棄却 / 該当日 の要約
    """
    if not results:
        return "警告 / 棄却：なし"

    warning_lines = []
    reject_lines = []

    # 警告
    if results.get("1_2s"):
        warning_lines.append(f"警告：1-2s（{', '.join(results['1_2s'])}）")

    # 棄却
    reject_parts = []

    if results.get("1_3s"):
        reject_parts.append(f"1-3s（{', '.join(results['1_3s'])}）")

    if results.get("2_2s"):
        reject_parts.append(f"2-2s（{', '.join(results['2_2s'])}）")

    if results.get("R_4s"):
        reject_parts.append(f"R-4s（{', '.join(results['R_4s'])}）")

    if reject_parts:
        reject_lines.append("棄却：" + " / ".join(reject_parts))

    if not warning_lines and not reject_lines:
        return "警告 / 棄却：なし"

    return "<br/>".join(warning_lines + reject_lines)


def export_pdf(fig, stats, analyte_name, comment="", westgard_results=None):
    """
    横向きA4 PDF
    上：Levey-Jenningsグラフ
    左下：Westgard判定・統計情報
    右下：コメント欄
    """
    buffer = BytesIO()

    pdfmetrics.registerFont(UnicodeCIDFont("HeiseiMin-W3"))

    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        leftMargin=10 * mm,
        rightMargin=10 * mm,
        topMargin=10 * mm,
        bottomMargin=10 * mm,
    )

    styles = getSampleStyleSheet()
    styles["Normal"].fontName = "HeiseiMin-W3"
    styles["Title"].fontName = "HeiseiMin-W3"

    styles.add(ParagraphStyle(
        name="Section",
        fontName="HeiseiMin-W3",
        fontSize=10,
        leading=14,
    ))

    story = []

    # =========================
    # タイトル
    # =========================
    story.append(Paragraph(f"精度管理レポート（{analyte_name}）", styles["Title"]))
    story.append(Spacer(1, 4 * mm))

    # =========================
    # グラフ
    # =========================
    img_buffer = BytesIO()
    fig.savefig(img_buffer, format="png", dpi=150, bbox_inches="tight")
    img_buffer.seek(0)

    chart = Image(img_buffer, width=255 * mm, height=95 * mm)
    chart.hAlign = "CENTER"

    story.append(chart)
    story.append(Spacer(1, 5 * mm))

    # =========================
    # 左下：Westgard + 統計
    # =========================
    westgard_text = _format_westgard(westgard_results)

    info_text = (
        f"分析項目：{analyte_name}<br/>"
        f"平均値：{stats.mean:.2f}<br/>"
        f"SD：{stats.sd:.2f}<br/><br/>"
        f"{westgard_text}"
    )

    info_box = Paragraph(info_text, styles["Section"])

    # =========================
    # 右下：コメント
    # =========================
    comment_text = comment.strip() if comment else "（コメントなし）"
    comment_box = Paragraph(
        f"コメント<br/><br/>{comment_text.replace(chr(10), '<br/>')}",
        styles["Section"]
    )

    # =========================
    # 右下下：警告 / 棄却 / 該当日
    # =========================
    warning_summary = _format_warning_summary(westgard_results)
    warning_box = Paragraph(
        warning_summary,
        styles["Section"]
    )

    right_table = Table(
        [[comment_box], [warning_box]],
        colWidths=[125 * mm],
        rowHeights=[35 * mm, 20 * mm],
    )

    right_table.setStyle(TableStyle([
        ("BOX", (0, 0), (0, 0), 0.8, colors.black),
        ("BOX", (0, 1), (0, 1), 0.8, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
    ]))

    bottom_table = Table(
        [[info_box, right_table]],
        colWidths=[125 * mm, 125 * mm],
        rowHeights=[55 * mm],
    )

    bottom_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
    ]))

    story.append(bottom_table)

    doc.build(story)
    buffer.seek(0)
    return buffer.getvalue()