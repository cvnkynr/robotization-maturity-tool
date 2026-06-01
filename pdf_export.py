"""
PDF report generation using ReportLab.
"""

import io
from datetime import date

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    HRFlowable,
    KeepTogether,
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

from questions import KEY_FACTORS, MATURITY_LEVELS
from charts import radar_chart, bar_chart, fig_to_bytes


# ── Colours ──────────────────────────────────────────────────────────────────
DARK_BG   = colors.HexColor("#0f1117")
ACCENT    = colors.HexColor("#00b4d8")
LIGHT_TXT = colors.HexColor("#f0f0f0")
MID_TXT   = colors.HexColor("#aaaaaa")
PANEL_BG  = colors.HexColor("#1a1d27")
BORDER    = colors.HexColor("#333355")

ML_COLORS = {
    1: colors.HexColor("#e74c3c"),
    2: colors.HexColor("#e67e22"),
    3: colors.HexColor("#f1c40f"),
    4: colors.HexColor("#2ecc71"),
    5: colors.HexColor("#27ae60"),
}


def _styles():
    base = getSampleStyleSheet()
    s = {}

    s["title"] = ParagraphStyle(
        "DocTitle",
        fontSize=20,
        leading=26,
        textColor=ACCENT,
        spaceAfter=4,
        alignment=TA_CENTER,
        fontName="Helvetica-Bold",
    )
    s["subtitle"] = ParagraphStyle(
        "DocSubtitle",
        fontSize=11,
        leading=14,
        textColor=MID_TXT,
        spaceAfter=2,
        alignment=TA_CENTER,
        fontName="Helvetica",
    )
    s["section"] = ParagraphStyle(
        "Section",
        fontSize=13,
        leading=16,
        textColor=ACCENT,
        spaceBefore=10,
        spaceAfter=4,
        fontName="Helvetica-Bold",
    )
    s["body"] = ParagraphStyle(
        "Body",
        fontSize=9.5,
        leading=14,
        textColor=LIGHT_TXT,
        spaceAfter=4,
        alignment=TA_JUSTIFY,
        fontName="Helvetica",
    )
    s["bullet"] = ParagraphStyle(
        "Bullet",
        fontSize=9.5,
        leading=14,
        textColor=LIGHT_TXT,
        spaceBefore=1,
        leftIndent=12,
        bulletIndent=0,
        fontName="Helvetica",
    )
    s["small"] = ParagraphStyle(
        "Small",
        fontSize=8,
        leading=11,
        textColor=MID_TXT,
        fontName="Helvetica",
    )
    s["ml_badge"] = ParagraphStyle(
        "MLBadge",
        fontSize=18,
        leading=22,
        textColor=colors.white,
        alignment=TA_CENTER,
        fontName="Helvetica-Bold",
    )
    return s


def generate_pdf(summary: dict) -> bytes:
    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
    )

    S = _styles()
    story = []
    W = A4[0] - 36 * mm  # usable width

    # ── Cover / Header ────────────────────────────────────────────────────────
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("Robotization Maturity Assessment", S["title"]))
    story.append(Paragraph("Based on Hetmanczyk (2024)", S["subtitle"]))
    story.append(Spacer(1, 2 * mm))
    story.append(HRFlowable(width="100%", thickness=1, color=ACCENT))
    story.append(Spacer(1, 4 * mm))

    # ── Company info ─────────────────────────────────────────────────────────
    ci = summary["company_info"]
    info_data = [
        ["Company", ci.get("name", "—")],
        ["Sector", ci.get("sector", "—")],
        ["Employee Count", ci.get("employees", "—")],
        ["Assessment Date", str(date.today())],
    ]
    info_table = Table(info_data, colWidths=[45 * mm, W - 45 * mm])
    info_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), PANEL_BG),
                ("BACKGROUND", (1, 0), (1, -1), DARK_BG),
                ("TEXTCOLOR", (0, 0), (-1, -1), LIGHT_TXT),
                ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9.5),
                ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
                ("ROWBACKGROUNDS", (0, 0), (-1, -1), [PANEL_BG, DARK_BG]),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    story.append(info_table)
    story.append(Spacer(1, 5 * mm))

    # ── Overall result badge ──────────────────────────────────────────────────
    level = summary["maturity_level"]
    ml_info = summary["maturity_info"]
    ml_color = ML_COLORS[level]

    badge_data = [
        [
            Paragraph(f"Overall Score: {summary['overall_score']:.2f} / 5.00", S["ml_badge"]),
            Paragraph(ml_info["label"], S["ml_badge"]),
        ]
    ]
    badge_table = Table(badge_data, colWidths=[W / 2, W / 2])
    badge_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), ml_color),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("ROUNDEDCORNERS", [4, 4, 4, 4]),
            ]
        )
    )
    story.append(badge_table)
    story.append(Spacer(1, 3 * mm))
    story.append(Paragraph(ml_info["description"], S["body"]))
    story.append(Spacer(1, 5 * mm))

    # ── Charts ────────────────────────────────────────────────────────────────
    story.append(Paragraph("Visual Results", S["section"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
    story.append(Spacer(1, 3 * mm))

    radar_bytes = fig_to_bytes(radar_chart(summary["kf_scores"]))
    bar_bytes = fig_to_bytes(bar_chart(summary["kf_scores"]))

    chart_table = Table(
        [[Image(io.BytesIO(radar_bytes), width=80 * mm, height=80 * mm),
          Image(io.BytesIO(bar_bytes), width=W - 88 * mm, height=80 * mm)]],
        colWidths=[84 * mm, W - 84 * mm],
    )
    chart_table.setStyle(
        TableStyle([
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ])
    )
    story.append(chart_table)
    story.append(Spacer(1, 5 * mm))

    # ── Per-KF scores table ───────────────────────────────────────────────────
    story.append(Paragraph("Key Factor Scores", S["section"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
    story.append(Spacer(1, 3 * mm))

    kf_header = [
        Paragraph("<b>Key Factor</b>", S["body"]),
        Paragraph("<b>Name</b>", S["body"]),
        Paragraph("<b>Score</b>", S["body"]),
        Paragraph("<b>Level</b>", S["body"]),
    ]
    kf_rows = [kf_header]
    for kf_id, kf_data in KEY_FACTORS.items():
        score = summary["kf_scores"].get(kf_id, 0)
        from logic import determine_maturity_level
        lv = determine_maturity_level(score)
        kf_rows.append([
            Paragraph(kf_id, S["body"]),
            Paragraph(kf_data["name"], S["body"]),
            Paragraph(f"{score:.2f}", S["body"]),
            Paragraph(MATURITY_LEVELS[lv]["label"], S["body"]),
        ])

    kf_table = Table(
        kf_rows,
        colWidths=[18 * mm, W - 74 * mm, 18 * mm, 38 * mm],
    )
    kf_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), PANEL_BG),
                ("TEXTCOLOR", (0, 0), (-1, -1), LIGHT_TXT),
                ("GRID", (0, 0), (-1, -1), 0.4, BORDER),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [DARK_BG, PANEL_BG]),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    story.append(kf_table)
    story.append(Spacer(1, 5 * mm))

    # ── Recommendations ───────────────────────────────────────────────────────
    recs = summary["recommendations"]
    story.append(Paragraph(f"Recommendations → {recs['next_level']}", S["section"]))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
    story.append(Spacer(1, 3 * mm))
    story.append(Paragraph(recs["current_summary"], S["body"]))
    story.append(Spacer(1, 2 * mm))

    for i, step in enumerate(recs["steps"], 1):
        story.append(
            Paragraph(f"<bullet>&bull;</bullet> {step}", S["bullet"])
        )

    story.append(Spacer(1, 6 * mm))

    # ── Footer ────────────────────────────────────────────────────────────────
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
    story.append(Spacer(1, 2 * mm))
    story.append(
        Paragraph(
            "Generated by Robotization Maturity Tool &nbsp;|&nbsp; "
            "Based on Hetmanczyk (2024) &nbsp;|&nbsp; "
            f"github.com/cvnkynr/robotization-maturity-tool",
            S["small"],
        )
    )

    doc.build(story)
    buf.seek(0)
    return buf.read()
