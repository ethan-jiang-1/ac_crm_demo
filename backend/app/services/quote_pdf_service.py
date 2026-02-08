"""Quote PDF generation service.

GOAL/TRACE: GOAL-QUOT-001 | VS-QUOT-001
primary_us: US-QUOT-001
ac_ref: AC-QUOT-005
"""
import io
import os
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from app.core.logging import logger

# Try to register a Chinese font; fall back to Helvetica if unavailable
_CN_FONT = "Helvetica"
_CN_FONT_BOLD = "Helvetica-Bold"
_FONT_PATHS = [
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/STHeiti Light.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
]
for fp in _FONT_PATHS:
    if os.path.exists(fp):
        try:
            pdfmetrics.registerFont(TTFont("CJK", fp, subfontIndex=0))
            _CN_FONT = "CJK"
            _CN_FONT_BOLD = "CJK"
            break
        except Exception:
            pass


def generate_quote_pdf(quote: dict) -> bytes:
    """Generate a professional PDF for a quote.

    Args:
        quote: dict with keys: quote_number, customer_name, customer_contact,
               customer_phone, title, description, terms, valid_until,
               subtotal, discount_amount, tax_rate, tax_amount, total_amount,
               items (list of dicts with name, quantity, unit, unit_price, total)

    Returns:
        PDF file content as bytes.
    """
    start_time = datetime.utcnow()
    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=20 * mm, rightMargin=20 * mm,
        topMargin=20 * mm, bottomMargin=20 * mm,
    )

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle("CTitle", fontName=_CN_FONT_BOLD, fontSize=18, alignment=1, spaceAfter=6))
    styles.add(ParagraphStyle("CSub", fontName=_CN_FONT, fontSize=10, alignment=1, textColor=colors.grey))
    styles.add(ParagraphStyle("CBody", fontName=_CN_FONT, fontSize=10, leading=14))
    styles.add(ParagraphStyle("CLabel", fontName=_CN_FONT_BOLD, fontSize=10))
    styles.add(ParagraphStyle("CSmall", fontName=_CN_FONT, fontSize=8, textColor=colors.grey))
    styles.add(ParagraphStyle("CLogo", fontName=_CN_FONT_BOLD, fontSize=10, alignment=1))

    elements = []

    # ── Header ──
    company_name = quote.get("company_name") or "CRM 智能管理系统"
    logo_text = quote.get("company_logo_text") or "LOGO"
    header_table = Table(
        [[
            Paragraph(logo_text, styles["CLogo"]),
            Paragraph(company_name, styles["CTitle"]),
        ]],
        colWidths=[45, 430],
    )
    header_table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, 0), _CN_FONT_BOLD),
        ("ALIGN", (0, 0), (0, 0), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOX", (0, 0), (0, 0), 0.5, colors.grey),
        ("BACKGROUND", (0, 0), (0, 0), colors.HexColor("#f5f5f5")),
    ]))
    elements.append(header_table)
    elements.append(Paragraph(quote.get("title", "报价单"), styles["CSub"]))
    elements.append(Paragraph(
        f"报价单号: {quote.get('quote_number', '-')}  |  日期: {datetime.utcnow().strftime('%Y-%m-%d')}",
        styles["CSub"],
    ))
    elements.append(Spacer(1, 8 * mm))

    # ── Customer Info ──
    elements.append(Paragraph("客户信息", styles["CLabel"]))
    elements.append(HRFlowable(width="100%", thickness=0.5, color=colors.lightgrey))
    info_data = [
        ["客户名称", quote.get("customer_name", "-"), "联系人", quote.get("customer_contact", "-")],
        ["电话", quote.get("customer_phone", "-"), "有效期至", str(quote.get("valid_until", "-"))[:10]],
    ]
    info_table = Table(info_data, colWidths=[60, 150, 60, 150])
    info_table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), _CN_FONT),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("FONTNAME", (0, 0), (0, -1), _CN_FONT_BOLD),
        ("FONTNAME", (2, 0), (2, -1), _CN_FONT_BOLD),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    elements.append(info_table)
    elements.append(Spacer(1, 6 * mm))

    # ── Items Table ──
    elements.append(Paragraph("产品明细", styles["CLabel"]))
    elements.append(HRFlowable(width="100%", thickness=0.5, color=colors.lightgrey))

    items = quote.get("items", [])
    header = ["#", "名称", "数量", "单位", "单价(¥)", "小计(¥)"]
    table_data = [header]
    for i, it in enumerate(items, 1):
        table_data.append([
            str(i),
            str(it.get("name", "")),
            str(it.get("quantity", "")),
            str(it.get("unit", "")),
            f"{it.get('unit_price', 0):,.2f}",
            f"{it.get('total', it.get('subtotal', 0)):,.2f}",
        ])

    col_widths = [25, 170, 45, 35, 70, 80]
    items_table = Table(table_data, colWidths=col_widths)
    items_table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), _CN_FONT),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("FONTNAME", (0, 0), (-1, 0), _CN_FONT_BOLD),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f0f0f0")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("ALIGN", (0, 0), (0, -1), "CENTER"),
        ("ALIGN", (2, 0), (-1, -1), "RIGHT"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
    ]))
    elements.append(items_table)
    elements.append(Spacer(1, 4 * mm))

    # ── Totals ──
    subtotal = quote.get("subtotal", 0) or 0
    discount = quote.get("discount_amount", 0) or 0
    tax_rate = quote.get("tax_rate", 0) or 0
    tax_amount = quote.get("tax_amount", 0) or 0
    total = quote.get("total_amount", 0) or 0

    totals_data = [
        ["", "", "", "", "小计", f"¥{subtotal:,.2f}"],
    ]
    if discount:
        totals_data.append(["", "", "", "", "折扣", f"-¥{discount:,.2f}"])
    totals_data.append(["", "", "", "", f"税率({tax_rate}%)", f"¥{tax_amount:,.2f}"])
    totals_data.append(["", "", "", "", "合计", f"¥{total:,.2f}"])

    totals_table = Table(totals_data, colWidths=col_widths)
    totals_table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), _CN_FONT),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("FONTNAME", (-2, -1), (-1, -1), _CN_FONT_BOLD),
        ("ALIGN", (-2, 0), (-1, -1), "RIGHT"),
        ("LINEABOVE", (-2, -1), (-1, -1), 1, colors.black),
    ]))
    elements.append(totals_table)
    elements.append(Spacer(1, 6 * mm))

    # ── Terms ──
    terms = quote.get("terms")
    if terms:
        elements.append(Paragraph("条款说明", styles["CLabel"]))
        elements.append(HRFlowable(width="100%", thickness=0.5, color=colors.lightgrey))
        for line in terms.split("\n"):
            if line.strip():
                elements.append(Paragraph(line.strip(), styles["CBody"]))
        elements.append(Spacer(1, 6 * mm))

    # ── Signature area ──
    elements.append(Spacer(1, 10 * mm))
    sig_data = [
        ["供方签章:", "________________", "客户签章:", "________________"],
        ["日期:", "________________", "日期:", "________________"],
    ]
    sig_table = Table(sig_data, colWidths=[70, 130, 70, 130])
    sig_table.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), _CN_FONT),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
    ]))
    elements.append(sig_table)

    # ── Footer ──
    elements.append(Spacer(1, 6 * mm))
    elements.append(Paragraph(
        f"本报价单由系统自动生成 | {datetime.utcnow().strftime('%Y-%m-%d %H:%M')} UTC",
        styles["CSmall"],
    ))

    doc.build(elements)
    elapsed = (datetime.utcnow() - start_time).total_seconds()
    if elapsed > 3:
        logger.warning("QUOTE_PDF_SLOW: %.2fs for quote %s", elapsed, quote.get("quote_number"))
    return buf.getvalue()
