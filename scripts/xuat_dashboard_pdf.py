"""Xuất bản dashboard một trang A3 ngang từ Markdown; không tạo dữ liệu mới.

Cài tùy chọn: py -m pip install --target tmp/pdf-deps reportlab
Chạy: py scripts/xuat_dashboard_pdf.py
"""
from pathlib import Path
import os
import re
import sys
from html import escape

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tmp" / "pdf-deps"))
try:
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_LEFT
    from reportlab.lib.pagesizes import A3, landscape
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether,
    )
except ImportError:
    raise SystemExit("Cần reportlab: py -m pip install --target tmp/pdf-deps reportlab")

import _chung as C


def clean(s):
    s = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", s)
    return s.replace("`", "").replace("⏹", "[DỪNG]").replace("–", "-").replace("—", "-")


def main():
    font_root = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    pdfmetrics.registerFont(TTFont("Keeply", str(font_root / "arial.ttf")))
    pdfmetrics.registerFont(TTFont("KeeplyBold", str(font_root / "arialbd.ttf")))
    text = (ROOT / "ngay-27/5-dashboard.md").read_text(encoding="utf-8")
    fields = C.truong(text, ["Cập nhật", "ĐÈN BẬT TRƯỚC", "GUARDRAIL", "LUẬT CHẠY ĐẦU TIÊN", "KILL CRITERIA"])
    out = ROOT / "output/pdf/keeply-operating-dashboard.pdf"
    out.parent.mkdir(parents=True, exist_ok=True)
    page_w, page_h = landscape(A3)
    width = page_w - 56
    body = ParagraphStyle("Body", fontName="Keeply", fontSize=8.5, leading=11.4,
                          textColor=colors.HexColor("#223044"), alignment=TA_LEFT)
    small = ParagraphStyle("Small", parent=body, fontSize=7.6, leading=10.1)
    heading = ParagraphStyle("Heading", fontName="KeeplyBold", fontSize=10.7,
                             leading=14, textColor=colors.HexColor("#123852"), spaceAfter=5)
    title = ParagraphStyle("Title", parent=heading, fontSize=23, leading=27)

    def p(s, style=body):
        return Paragraph(escape(clean(s)), style)

    def table(rows, widths, header=True, style=body):
        t = Table([[p(c, style) for c in row] for row in rows], colWidths=widths, hAlign="LEFT")
        cmds = [("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LINEBELOW", (0, 0), (-1, -1), 0.3, colors.HexColor("#D7E0E8"))]
        if header:
            cmds += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DDEAF2"))]
        t.setStyle(TableStyle(cmds))
        return t

    story = [p("KEEPLY / OPERATING DASHBOARD", title),
             p("Bài A - B2C | Nguyễn Thị Khánh Linh - 2A202603845 | K5 - Track 1 | 14/12/2026", small),
             Spacer(1, 7), p(fields["ĐÈN BẬT TRƯỚC"], heading),
             p("Số tình huống của đề. XÁM = chưa đủ dữ liệu hoặc chưa có baseline. G2 xanh chỉ là kịch bản trực tiếp Khối 1, không phải hoàn vốn thực đo.", small),
             Spacer(1, 8)]
    metrics = C.bang_chi_so_dashboard(text)
    rows = [["TẦNG", "ID", "CHỈ SỐ", "HIỆN / GIỚI HẠN", "XANH / VÀNG / ĐỎ", "NGUỒN", "DỰ BÁO", "MÀU"]]
    rows += [[m[k] for k in ("tang", "id", "ten", "hien", "nguong", "nguon", "bao_truoc", "mau")] for m in metrics]
    weights = [7, 3, 11, 29, 18, 12, 13, 7]
    mt = table(rows, [width * n / 100 for n in weights])
    for i, m in enumerate(metrics, start=1):
        bg = "#D9F0E2" if m["mau"] == "XANH" else "#E8ECF0"
        mt.setStyle(TableStyle([("BACKGROUND", (-1, i), (-1, i), colors.HexColor(bg))]))
    story += [mt, Spacer(1, 10)]

    rule_lines = re.findall(r"^\d+\.\s+(.+)$", C.muc(text, r"^5 luật") or "", re.M)
    left_w, right_w = width * 0.51, width * 0.47
    left = [p("5 LUẬT / [DỪNG] = luật ngừng", heading)]
    for i, line in enumerate(rule_lines, 1):
        left += [p(f"{i}. {line}", small), Spacer(1, 5)]
    left += [p("GUARDRAIL", heading), p(fields["GUARDRAIL"], small), Spacer(1, 5),
             p("LUẬT CHẠY ĐẦU TIÊN", heading), p(fields["LUẬT CHẠY ĐẦU TIÊN"], small)]

    gates = C.cac_bang(C.muc(text, r"^Cổng") or "")[0]
    right = [p("CỔNG 90 NGÀY / NGÀY 0: 14/12/2026", heading),
             p("Bằng chứng tại cổng là đầu ra cần thu; chưa có kết quả đo tương lai.", small),
             table(gates, [right_w * x for x in (.15, .16, .20, .26, .23)], style=small),
             Spacer(1, 6), p("KILL CRITERIA", heading), p(fields["KILL CRITERIA"], small),
             Spacer(1, 6), p("CHƯA ĐO ĐƯỢC / LỊCH THU SỐ", heading)]
    missing = C.cac_bang(C.muc(text, r"^Chưa đo được") or "")[0]
    right += [table(missing, [right_w * x for x in (.13, .59, .28)], style=small)]
    columns = Table([[left, right]], colWidths=[width * .53, width * .47])
    columns.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                                ("RIGHTPADDING", (0, 0), (0, 0), width * .02),
                                ("RIGHTPADDING", (1, 0), (1, 0), 0)]))
    story += [KeepTogether(columns)]

    def footer(canvas, doc):
        canvas.setStrokeColor(colors.HexColor("#D7E0E8"))
        canvas.line(28, 24, page_w-28, 24)
        canvas.setFont("Keeply", 7)
        canvas.setFillColor(colors.HexColor("#58677C"))
        canvas.drawString(28, 13, "Nguồn: docs/02, docs/08; Mixpanel 2024 Benchmarks (kiểm tra 14/12/2026). Chi tiết: ngay-27/3-thresholds.md và evidence/DOI_CHIEU.md.")
        canvas.drawRightString(page_w-28, 13, "A3 ngang | 1 / 1")

    doc = SimpleDocTemplate(str(out), pagesize=(page_w,page_h), leftMargin=28, rightMargin=28,
                            topMargin=24, bottomMargin=32, title="Keeply - Operating Dashboard",
                            author="Nguyễn Thị Khánh Linh; hỗ trợ soạn bởi Codex")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(out)


if __name__ == "__main__":
    main()
