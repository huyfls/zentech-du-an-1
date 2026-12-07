#!/usr/bin/env python3
"""
Tạo NOP_BAI_GIAI_DOAN_2/04_Slide_Thuyet_Trinh.pptx (16:9) cho buổi báo cáo Giai đoạn 2 của ZenTech, theo bố cục 6 phần trong docs/HUONG_DAN_THUYET_TRINH.md.

Nguồn số liệu: scratch/data/survey_stats.json (khảo sát 139 phản hồi), scratch/data/flow_result.txt
(kết quả kiểm thử), và các con số đã ghi trong báo cáo (28 bảng, 35 khóa ngoại, 403 sản phẩm...).
Mọi ô chữ đều được đo bằng phông Arial; chữ dài sẽ tự giảm cỡ cho vừa khung, và script in cảnh báo
nếu vẫn không vừa. Chạy:  python3 scratch/make_presentation.py [đường_dẫn_ra]
"""
import json, re, sys
from collections import Counter
from pathlib import Path
from PIL import ImageFont
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt, Emu

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "NOP_BAI_GIAI_DOAN_2/04_Slide_Thuyet_Trinh.pptx"
STATS = json.loads((ROOT / "scratch/data/survey_stats.json").read_text(encoding="utf-8"))["questions"]

# ---------- bảng màu: nền sáng, chữ đậm, một màu nhấn ----------
def rgb(h): return RGBColor.from_string(h.lstrip("#"))
BG, INK, MUTED = rgb("FFFFFF"), rgb("1D1D1F"), rgb("5F6368")
ACCENT, ACCENT_SOFT, ACCENT_MID = rgb("0F5DE0"), rgb("E8F0FE"), rgb("8FB3F2")
CARD, LINE, GRAY = rgb("F5F5F7"), rgb("E1E3E8"), rgb("B8BCC4")
FONT = "Arial"
F_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
F_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
_fc = {}
warnings = []


def _font(size, bold):
    k = (round(size * 4), bold)
    if k not in _fc: _fc[k] = ImageFont.truetype(F_BOLD if bold else F_REG, int(round(size * 4)))
    return _fc[k]


def text_height(text, size, bold, width_in, line_gap=1.2):
    """Chiều cao (inch) của đoạn chữ sau khi tự xuống dòng trong khung rộng width_in."""
    f, maxw, lines = _font(size, bold), width_in * 72 * 4, 0
    for para in text.split("\n"):
        cur = ""
        n = 1
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if f.getlength(t) <= maxw or not cur: cur = t
            else: n, cur = n + 1, w
        lines += n
    return lines * size * line_gap / 72


prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
slide_no = [0]


def new_slide(title=None, kicker=None):
    s = prs.slides.add_slide(BLANK)
    slide_no[0] += 1
    s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
    if title:
        if kicker:
            text(s, 0.6, 0.3, 9, 0.28, kicker.upper(), 11, True, ACCENT)
        text(s, 0.6, 0.62, 12.1, 0.8, title, 28, True, INK, anchor="top")
        s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.42), Inches(0.9), Emu(38100)).fill.solid()
        bar = s.shapes[-1]; bar.fill.fore_color.rgb = ACCENT; bar.line.fill.background()
        text(s, 0.6, 7.02, 8, 0.3, "ZenTech  |  Báo cáo Giai đoạn 2  |  Nhóm 1 Dự án 1", 9, False, MUTED)
        text(s, 11.9, 7.02, 0.85, 0.3, str(slide_no[0]), 9, False, MUTED, align="right")
    return s


def text(s, x, y, w, h, t, size=14, bold=False, color=INK, align="left", anchor="middle", min_size=9, name=None):
    """Ô chữ tự giảm cỡ cho vừa khung (trừ lề 0.05 inch mỗi bên)."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.02)
    tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE, "bottom": MSO_ANCHOR.BOTTOM}[anchor]
    sz = size
    while sz > min_size and text_height(t, sz, bold, w - 0.1) > h - 0.04: sz -= 0.5
    if text_height(t, sz, bold, w - 0.1) > h - 0.04:
        warnings.append(f"slide {slide_no[0]}: chữ có thể tràn ({t[:40]!r} cỡ {sz})")
    for i, line in enumerate(t.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}[align]
        r = p.add_run(); r.text = line
        r.font.size = Pt(sz); r.font.bold = bold; r.font.color.rgb = color; r.font.name = FONT
    return tb


def box(s, x, y, w, h, fill=CARD, line=None, radius=True):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius: sh.adjustments[0] = 0.06
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line: sh.line.color.rgb = line; sh.line.width = Pt(0.75)
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def card(s, x, y, w, h, title, body, accent=False, tsize=16, bsize=13):
    box(s, x, y, w, h, ACCENT_SOFT if accent else CARD)
    text(s, x + 0.2, y + 0.15, w - 0.4, 0.5, title, tsize, True, ACCENT if accent else INK, anchor="top")
    text(s, x + 0.2, y + 0.7, w - 0.4, h - 0.85, body, bsize, False, INK if accent else MUTED, anchor="top")


def big(s, x, y, w, value, label, h=1.7, accent=True):
    box(s, x, y, w, h, ACCENT_SOFT if accent else CARD)
    text(s, x + 0.15, y + 0.15, w - 0.3, h * 0.52, value, 40, True, ACCENT if accent else INK, align="center")
    text(s, x + 0.15, y + h * 0.62, w - 0.3, h * 0.3, label, 13, False, MUTED, align="center", anchor="top")


def chart(s, kind, x, y, w, h, cats, vals, fmt='0.0"%"', colors=None, legend=False, label_size=12):
    cd = CategoryChartData(); cd.categories = cats; cd.add_series("S", vals)
    gf = s.shapes.add_chart(kind, Inches(x), Inches(y), Inches(w), Inches(h), cd); ch = gf.chart
    ch.has_title = False; ch.has_legend = legend
    ch.font.size = Pt(label_size); ch.font.name = FONT; ch.font.color.rgb = INK
    pl = ch.plots[0]; pl.has_data_labels = True
    dl = pl.data_labels; dl.number_format = fmt; dl.number_format_is_linked = False
    dl.font.size = Pt(label_size); dl.font.bold = True; dl.font.color.rgb = INK
    if kind == XL_CHART_TYPE.PIE:
        dl.position = XL_LABEL_POSITION.OUTSIDE_END
        pal = colors or [ACCENT, ACCENT_MID, GRAY, LINE]
        for i, pt_ in enumerate(pl.series[0].points):
            pt_.format.fill.solid(); pt_.format.fill.fore_color.rgb = pal[i % len(pal)]
        ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(label_size)
    else:
        pl.gap_width = 60
        ser = pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb = ACCENT
        if colors:
            for i, c in enumerate(colors):
                pt_ = ser.points[i]; pt_.format.fill.solid(); pt_.format.fill.fore_color.rgb = c
        dl.position = XL_LABEL_POSITION.OUTSIDE_END
        va = ch.value_axis; va.visible = False; va.has_major_gridlines = False
        va.maximum_scale = max(vals) * 1.25; va.minimum_scale = 0
        ca = ch.category_axis; ca.format.line.color.rgb = LINE; ca.tick_labels.font.size = Pt(label_size)
        ca.has_major_gridlines = False
        if kind == XL_CHART_TYPE.BAR_CLUSTERED: ca.reverse_order = True
    return ch


def table(s, x, y, w, col_w, rows, row_h=0.62, header=True, size=13):
    n, m = len(rows), len(rows[0])
    gt = s.shapes.add_table(n, m, Inches(x), Inches(y), Inches(w), Inches(row_h * n))
    t = gt.table
    tblPr = gt._element.graphic.graphicData.tbl.tblPr
    tblPr.set("firstRow", "0"); tblPr.set("bandRow", "0")
    for j, cw in enumerate(col_w): t.columns[j].width = Inches(cw)
    for i, row in enumerate(rows):
        t.rows[i].height = Inches(row_h)
        for j, val in enumerate(row):
            c = t.cell(i, j); c.margin_left = c.margin_right = Inches(0.12); c.margin_top = c.margin_bottom = Inches(0.04)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.fill.solid(); c.fill.fore_color.rgb = ACCENT if (header and i == 0) else (CARD if i % 2 else BG)
            tf = c.text_frame; tf.word_wrap = True
            hdr = header and i == 0
            bold = hdr or j == 0
            sz = size
            while sz > 9 and text_height(val, sz, bold, col_w[j] - 0.26) > row_h - 0.1: sz -= 0.5
            if text_height(val, sz, bold, col_w[j] - 0.26) > row_h - 0.1: warnings.append(f"slide {slide_no[0]}: ô bảng có thể tràn ({val[:30]!r})")
            r = tf.paragraphs[0].add_run(); r.text = val
            r.font.size = Pt(sz); r.font.bold = bold; r.font.name = FONT
            r.font.color.rgb = rgb("FFFFFF") if hdr else INK
    return t


def pct(q): return [r["pct"] for r in STATS[q]["rows"]]
def lab(q): return [r["label"] for r in STATS[q]["rows"]]



from PIL import Image
IMG = ROOT / "scratch/data/slides_img"


def shot(s, name, x, y, w, h, crop_top=0.0, crop_h=1.0, crop_side=0.0):
    """Ảnh chụp màn hình vừa khung (giữ tỉ lệ; cắt dọc theo crop_top/crop_h, cắt đều hai bên theo crop_side), có viền mảnh."""
    p = IMG / name
    iw, ih = Image.open(p).size
    vis_w, vis_h = iw * (1 - 2 * crop_side), ih * crop_h
    scale = min(w / vis_w, h / vis_h)
    pw, ph = vis_w * scale, vis_h * scale
    px, py = x + (w - pw) / 2, y + (h - ph) / 2
    pic = s.shapes.add_picture(str(p), Inches(px), Inches(py), Inches(pw), Inches(ph))
    pic.crop_top, pic.crop_bottom = crop_top, max(0.0, 1 - crop_top - crop_h)
    pic.crop_left = pic.crop_right = crop_side
    pic.line.color.rgb = LINE; pic.line.width = Pt(0.75)
    return pic


def flow_steps(s, y, steps, w=None, h=1.35, size=12, start_x=0.6, total=12.15):
    w = w or total / len(steps)
    for i, t_ in enumerate(steps):
        x = start_x + i * w
        sh = s.shapes.add_shape(MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON, Inches(x), Inches(y), Inches(w - 0.04), Inches(h))
        hot = i in (0, len(steps) - 1)
        sh.fill.solid(); sh.fill.fore_color.rgb = ACCENT if hot else ACCENT_SOFT; sh.line.fill.background(); sh.shadow.inherit = False
        sh.adjustments[0] = 0.3  # mũi nhọn ngắn hơn mặc định để chữ có chỗ
        notch = h * 0.3 if i else 0  # chữ nằm trong thân mũi tên, tránh phần khuyết bên trái
        text(s, x + notch + 0.04, y + 0.08, w - notch - 0.2, h - 0.16, t_, size, True, rgb("FFFFFF") if hot else INK, align="center")


def part(n, title, sub, who):
    """Slide mở đầu mỗi phần: giúp người nghe biết đang ở đâu, người nói biết đến lượt mình."""
    s = new_slide()
    box(s, 0, 0, 13.333, 7.5, ACCENT_SOFT, radius=False)
    text(s, 0.9, 1.6, 3, 1.6, f"0{n}", 96, True, ACCENT, anchor="top")
    text(s, 0.9, 3.35, 11.5, 1.0, title, 44, True, INK, anchor="top")
    text(s, 0.9, 4.45, 11.5, 0.6, sub, 18, False, MUTED, anchor="top")
    text(s, 0.9, 6.3, 11.5, 0.4, "Người trình bày: " + who, 14, True, ACCENT)
    return s


flow = [(m.group(1) == "PASS", m.group(2)) for l in (ROOT / "scratch/data/flow_result.txt").read_text(encoding="utf-8").splitlines()
        if (m := re.match(r"(PASS|FAIL) \[(.+?)\]", l))]
e2e = [l for l in (ROOT / "scratch/data/e2e_result.txt").read_text(encoding="utf-8").splitlines() if l.startswith(("PASS", "FAIL"))]
N_FLOW, N_E2E = len(flow), len(e2e)
OK_ALL = sum(ok for ok, _ in flow) + sum(l.startswith("PASS") for l in e2e) + 1  # + 1 bài variant_picker_test.js
N_ALL = N_FLOW + N_E2E + 1
TESTS = f"{OK_ALL}/{N_ALL}"

# =====================================================================
# 1. Bìa
s = new_slide()
box(s, 0, 0, 13.333, 7.5, ACCENT_SOFT, radius=False)
box(s, 0.9, 1.0, 0.18, 2.6, ACCENT, radius=False)
text(s, 1.35, 0.95, 11, 0.4, "BÁO CÁO GIAI ĐOẠN 2  |  MÔN DỰ ÁN 1, LẬP TRÌNH WEBSITE", 13, True, ACCENT)
text(s, 1.35, 1.5, 11, 1.2, "ZenTech", 66, True, INK)
text(s, 1.35, 2.7, 11, 0.9, "Cửa hàng công nghệ online: phía người mua và phía người bán", 26, False, INK)
text(s, 1.35, 4.3, 11, 0.4, "Giảng viên hướng dẫn: Trương Công Kiên  |  Nhóm 1, trưởng nhóm: Lê Thành Huy (PA00423)", 15, False, MUTED)
text(s, 1.35, 4.8, 11, 0.4, "PHP 8.2.4 (MVC)  ·  MariaDB 10.4.28  ·  Tailwind CSS 3.4.0  ·  JavaScript", 15, False, MUTED)
text(s, 1.35, 6.5, 11, 0.4, "github.com/huyfls/zentech-du-an-1", 12, False, MUTED)

# 2. Thành viên
s = new_slide("Nhóm 1 gồm 7 thành viên", "Giới thiệu")
members = [("Lê Thành Huy", "PA00423", "Trưởng nhóm"), ("Nguyễn Văn Phong", "PA00535", ""), ("Vũ Thị Kim Oanh", "PA00447", ""),
           ("Lê Thanh Sơn", "PA00501", ""), ("Lê Đình Đức", "PA00493", ""), ("Hoàng Bách Khoa", "PA00504", ""), ("Trịnh Đức Duy", "PA00451", "")]
for i, (nm, code, role) in enumerate(members):
    x, y = 0.6 + (i % 4) * 3.07, 1.95 + (i // 4) * 2.4
    box(s, x, y, 2.9, 2.15, ACCENT_SOFT if i == 0 else CARD)
    text(s, x + 0.2, y + 0.3, 2.5, 0.8, nm, 17, True, ACCENT if i == 0 else INK, anchor="top")
    text(s, x + 0.2, y + 1.15, 2.5, 0.4, code, 13, False, MUTED, anchor="top")
    if role: text(s, x + 0.2, y + 1.55, 2.5, 0.4, role, 13, True, ACCENT, anchor="top")

# 3. Nội dung
s = new_slide("Nội dung trình bày", "Mục lục")
items = [("1", "ZenTech là gì", "Một cửa hàng online thu nhỏ"), ("2", "Vì sao chọn đề tài", "Khảo sát 139 người"),
         ("3", "Giao diện", "Tối giản, dễ dùng"), ("4", "Cơ sở dữ liệu", "28 bảng, đặt hàng an toàn"),
         ("5", "Demo trực tiếp", "Một đơn hàng từ đầu đến cuối"), ("6", "Kiểm thử và kết luận", f"{TESTS} bài kiểm tra đạt")]
for i, (n_, t_, d_) in enumerate(items):
    x, y = 0.6 + (i % 3) * 4.1, 1.95 + (i // 3) * 2.45
    box(s, x, y, 3.85, 2.2)
    text(s, x + 0.25, y + 0.2, 0.8, 0.7, n_, 36, True, ACCENT, anchor="top")
    text(s, x + 0.25, y + 1.0, 3.35, 0.5, t_, 18, True, INK, anchor="top")
    text(s, x + 0.25, y + 1.5, 3.35, 0.5, d_, 13, False, MUTED, anchor="top")

# ===================== PHẦN 1 =====================
part(1, "ZenTech là gì", "Một cửa hàng online thu nhỏ, có cả phía người mua lẫn phía người bán", "Lê Thành Huy")

s = new_slide("Một cửa hàng online có hai phía", "Phần 1  ·  ZenTech là gì")
card(s, 0.6, 1.95, 5.95, 3.0, "Phía người mua", "Xem sản phẩm, chọn màu và phiên bản\nBỏ giỏ, đặt hàng, chọn cách thanh toán\nTheo dõi đơn, xác nhận đã nhận, đánh giá\nTrả hàng trong 7 ngày, hoàn tiền về ví", True, 20, 15)
card(s, 6.8, 1.95, 5.95, 3.0, "Phía người bán", "Quản lý sản phẩm, biến thể, khách hàng\nXử lý đơn theo từng bước, ghi kết quả giao\nDuyệt yêu cầu trả hàng, tạo mã giảm giá\nMỗi nhân viên chỉ làm phần việc của mình", False, 20, 15)
for i, (v, l) in enumerate([("403", "sản phẩm đang bán"), ("1.255", "biến thể màu × phiên bản"), ("28", "bảng dữ liệu"), (TESTS, "bài kiểm tra tự động đạt")]):
    big(s, 0.6 + i * 3.05, 5.2, 2.85, v, l, h=1.6, accent=i == 3)

s = new_slide("Trang chủ ZenTech", "Phần 1  ·  ZenTech là gì")
shot(s, "home.png", 0.6, 1.75, 12.15, 5.1)

# ===================== PHẦN 2 =====================
part(2, "Vì sao chọn đề tài", "Khảo sát Google Form trước khi làm", "Vũ Thị Kim Oanh")

s = new_slide("Khảo sát: 139 phản hồi, vượt yêu cầu 100", "Phần 2  ·  Khảo sát")
for i, (v, l) in enumerate([("139", "phản hồi hợp lệ"), ("60,4%", "từ 18 đến 22 tuổi"), ("59,7%", "ngân sách dưới 1 triệu"), ("67,6%", "hào hứng với trợ lý AI")]):
    big(s, 0.6 + i * 3.05, 1.95, 2.85, v, l, h=2.0)
text(s, 0.6, 4.25, 12.1, 0.4, "Khó khăn lớn nhất khi mua đồ công nghệ online (%)", 15, True, INK, anchor="top")
short = ["Khó biết thông số có hợp không", "Khó so sánh phiên bản, màu", "Lo hàng không chính hãng", "Giá cao, ít ưu đãi", "Bảo hành, đổi trả"]
chart(s, XL_CHART_TYPE.BAR_CLUSTERED, 0.6, 4.6, 12.15, 2.35, short, [26.6, 26.6, 25.2, 11.5, 10.1], colors=[ACCENT, ACCENT, ACCENT_MID, GRAY, GRAY], label_size=11)

s = new_slide("Từ khảo sát đến quyết định thiết kế", "Phần 2  ·  Khảo sát")
table(s, 0.6, 1.9, 12.15, [5.4, 6.75], [
    ["Người mua nói gì", "Website làm gì"],
    ["Khó biết thông số có hợp nhu cầu", "Trang sản phẩm ghi rõ thông số, có so sánh tối đa 3 sản phẩm"],
    ["Khó so sánh phiên bản, màu sắc", "Bấm chọn màu và phiên bản, giá và ảnh đổi ngay"],
    ["Ngân sách phần lớn dưới 1 triệu", "Bộ lọc khoảng giá có nút chọn nhanh"],
    ["Lo hàng giả, lo đổi trả", "Trả hàng 7 ngày có ảnh minh chứng, hoàn tiền về ví"],
    ["Muốn được tư vấn", "Trợ lý ZenBot gợi ý theo nhu cầu"]], row_h=0.78, size=14)

# ===================== PHẦN 3 =====================
part(3, "Giao diện", "Tối giản, nền sáng, một màu nhấn xanh dương", "Nguyễn Văn Phong")

s = new_slide("Một màu nhấn: chỗ nào bấm được là màu xanh", "Phần 3  ·  Giao diện")
for i, (nm, hx, tx) in enumerate([("Nhấn", "0F5DE0", "FFFFFF"), ("Chữ chính", "1D1D1F", "FFFFFF"), ("Chữ phụ", "5F6368", "FFFFFF"), ("Nền thẻ", "F5F5F7", "1D1D1F"), ("Viền", "E1E3E8", "1D1D1F")]):
    x = 0.6 + i * 2.45
    box(s, x, 1.95, 2.25, 1.5, rgb(hx), LINE if hx in ("F5F5F7", "E1E3E8") else None)
    text(s, x + 0.1, 2.3, 2.05, 0.4, nm, 14, True, rgb(tx)); text(s, x + 0.1, 2.75, 2.05, 0.4, "#" + hx, 12, False, rgb(tx))
card(s, 0.6, 3.8, 3.95, 2.85, "Dễ đọc", "Phông Be Vietnam Pro hỗ trợ tiếng Việt, chữ lớn, độ tương phản đạt chuẩn", False)
card(s, 4.7, 3.8, 3.95, 2.85, "Dễ dùng", "Tìm kiếm Ctrl K, bộ lọc nhiều lựa chọn, so sánh sản phẩm, danh sách yêu thích", True)
card(s, 8.8, 3.8, 3.95, 2.85, "Mọi thiết bị", "Chạy tốt trên máy tính và điện thoại; có thanh mua nhanh trên điện thoại", False)

s = new_slide("Trang sản phẩm: chọn màu và dung lượng, giá đổi ngay", "Phần 3  ·  Giao diện")
shot(s, "product.png", 0.6, 1.75, 8.3, 5.15)
card(s, 9.15, 1.75, 3.6, 2.45, "Biến thể", "iPhone 18 Pro: 4 màu × 4 dung lượng. Mỗi tổ hợp có giá và tồn kho riêng", True, 16, 13)
card(s, 9.15, 4.45, 3.6, 2.45, "Dữ liệu thật", "73 dòng máy Apple lấy từ CellphoneS, kèm ảnh gốc", False, 16, 13)

# ===================== PHẦN 4 =====================
part(4, "Cơ sở dữ liệu", "Cuốn sổ cái của cửa hàng: 28 trang sổ nối với nhau", "Lê Thanh Sơn")

s = new_slide("28 bảng, chia 6 nhóm", "Phần 4  ·  Cơ sở dữ liệu")
table(s, 0.6, 1.9, 12.15, [3.6, 1.4, 7.15], [
    ["Nhóm", "Số bảng", "Bảng chính"],
    ["Tài khoản và phân quyền", "4", "roles, users, addresses, password_resets"],
    ["Danh mục và thương hiệu", "2", "categories, brands"],
    ["Sản phẩm, biến thể, thông số", "9", "products, product_variants, product_images, product_attributes..."],
    ["Giỏ hàng và đơn hàng", "6", "carts, cart_items, orders, order_items, order_status_logs, order_coupons"],
    ["Trả hàng, ví, khuyến mãi", "3", "order_returns, wallet_transactions, coupons"],
    ["Đánh giá và trợ lý AI", "4", "reviews, review_images, ai_conversations, ai_messages"]], row_h=0.68, size=14)

s = new_slide("Đặt hàng: làm hết hoặc không làm gì", "Phần 4  ·  Cơ sở dữ liệu")
flow_steps(s, 2.0, ["Bắt đầu", "Giữ chỗ hàng trong kho", "Kiểm tra kho, mã giảm giá", "Tạo đơn, trừ kho", "Ghi lịch sử", "Hoàn tất"], size=12)
card(s, 0.6, 3.75, 5.95, 2.9, "Hai người mua chiếc cuối cùng", "Người đến trước giữ chỗ hàng, người sau phải chờ và được báo hết hàng. Không bao giờ bán âm kho.", True, 18, 15)
card(s, 6.8, 3.75, 5.95, 2.9, "Lỗi ở bất kỳ bước nào", "Mọi thay đổi được hoàn tác, như chưa có gì xảy ra. Không có chuyện trừ kho mà không có đơn.", False, 18, 15)

# ===================== PHẦN 5 =====================
part(5, "Demo trực tiếp", "Theo một đơn hàng từ lúc đặt đến lúc nhận", "Lê Thành Huy (nói)  ·  Lê Đình Đức (bấm máy)")

s = new_slide("Bốn tài khoản dùng trong demo", "Phần 5  ·  Demo")
table(s, 0.6, 1.9, 12.15, [3.0, 4.1, 5.05], [
    ["Ai", "Đăng nhập", "Làm gì trong demo"],
    ["Khách hàng", "nguyenvanan@gmail.com", "Chọn iPhone, đặt hàng, bấm Đã nhận hàng, xem form trả hàng"],
    ["Nhân viên bán hàng", "donhang@zentech.vn", "Xác nhận, đóng gói, giao vận chuyển, ghi giao thất bại"],
    ["Quản lý sản phẩm", "sanpham@zentech.vn", "Thử vào trang đơn hàng và bị chặn; tạo mã giảm giá theo danh mục"],
    ["Quản trị viên", "thanhhuyfls@gmail.com", "Xem tổng quan, lọc doanh thu theo thời gian"]], row_h=0.9, size=14)

s = new_slide("Đơn hàng chỉ đi một chiều", "Phần 5  ·  Demo")
flow_steps(s, 1.95, ["Chờ xác nhận", "Đã xác nhận", "Đang đóng gói", "Giao vận chuyển", "Shipper giao", "Khách đã nhận", "Hoàn thành"], size=11, h=1.1)
card(s, 0.6, 3.5, 3.95, 3.15, "Hai cách ghi đã giao", "Khách bấm \"Đã nhận hàng\", hoặc nhân viên ghi giao thành công theo báo của đơn vị vận chuyển.", True, 16, 13)
card(s, 4.7, 3.5, 3.95, 3.15, "Giao thất bại 3 lần", "Mỗi lần giao không được ghi 1/3, 2/3. Lần thứ 3 đơn tự hủy, hàng về kho, tiền trả trước hoàn về ví.", False, 16, 13)
card(s, 8.8, 3.5, 3.95, 3.15, "Không hủy khi đã gửi", "Đơn đã giao cho đơn vị vận chuyển thì cả khách và cửa hàng đều không hủy được.", False, 16, 13)

s = new_slide("Khách theo dõi đơn từng bước", "Phần 5  ·  Demo")
shot(s, "customer_order.png", 0.6, 1.75, 8.3, 5.15, 0.07, 0.55, 0.2)
card(s, 9.15, 1.75, 3.6, 2.45, "Tự cập nhật", "Thanh 7 bước; cửa hàng đổi trạng thái thì trang của khách tự tải lại", True, 16, 13)
card(s, 9.15, 4.45, 3.6, 2.45, "Trả hàng 7 ngày", "Chọn lý do, mô tả, ảnh minh chứng; hoàn về ví hoặc ngân hàng", False, 16, 13)

s = new_slide("Chuyển khoản qua SePay: tiền về, đơn tự ghi đã thanh toán", "Phần 5  ·  Demo")
shot(s, "sepay_order.png", 0.6, 1.75, 8.3, 5.15, 0.14, 0.56, 0.2)
card(s, 9.15, 1.75, 3.6, 2.45, "Quét là xong", "Mã QR có sẵn số tiền và mã đơn; SePay báo tiền về cho website", True, 16, 13)
card(s, 9.15, 4.45, 3.6, 2.45, "Kiểm tra kỹ", "Đúng khóa, đúng mã đơn, đủ tiền mới ghi. Mới thử bằng dữ liệu giả lập", False, 16, 13)

s = new_slide("Mỗi nhân viên chỉ làm việc của mình", "Phần 5  ·  Demo")
table(s, 0.6, 1.9, 6.6, [2.4, 4.2], [
    ["Vai trò", "Được vào"],
    ["Quản trị viên", "Tất cả"],
    ["Nhân viên bán hàng", "Tổng quan, Đơn hàng, Hoàn hàng"],
    ["Quản lý sản phẩm", "Tổng quan, Sản phẩm, Biến thể, Mã giảm giá"]], row_h=0.8, size=14)
text(s, 0.6, 5.3, 6.6, 1.3, "Giống cửa hàng thật: thu ngân không vào được kho, thủ kho không mở được két. Vào sai chỗ sẽ bị chặn, kể cả gõ thẳng đường link.", 14, False, MUTED, anchor="top")
shot(s, "denied.png", 7.5, 1.9, 5.25, 4.75, 0.27, 0.46, 0.3)

s = new_slide("Những chức năng khác", "Phần 5  ·  Demo")
feats = [("Giỏ hàng theo tài khoản", "Đăng nhập máy khác vẫn thấy cùng giỏ"), ("Giới hạn và chống spam", "Tối đa 10 cái mỗi sản phẩm, 20 lần thêm giỏ mỗi phút"),
         ("4 cách thanh toán", "Tiền mặt khi nhận, online (giả lập), chuyển khoản SePay, ví ZenTech"), ("Mã giảm giá linh hoạt", "Cho cả cửa hàng, một danh mục hoặc một sản phẩm"),
         ("Kiểm tra email tức thì", "Báo ngay khi gõ email sai hoặc đã có tài khoản"), ("Bộ lọc tổng quan", "Doanh thu, đơn hủy, trả hàng theo khoảng thời gian")]
for i, (t_, b_) in enumerate(feats):
    card(s, 0.6 + (i % 3) * 4.1, 1.95 + (i // 3) * 2.45, 3.95, 2.2, t_, b_, i in (0, 3), 16, 13)

s = new_slide("Trang tổng quan của quản trị viên", "Phần 5  ·  Demo")
shot(s, "dashboard.png", 0.6, 1.75, 12.15, 5.15)

# ===================== PHẦN 6 =====================
part(6, "Kiểm thử và kết luận", "Robot tự đăng ký, mua hàng, trả hàng... rồi kiểm tra kết quả", "Hoàng Bách Khoa (kiểm thử)  ·  Trịnh Đức Duy (hạn chế, kết luận)")

areas = Counter(a for ok, a in flow).most_common(6)
s = new_slide(f"Kiểm thử tự động: {OK_ALL} trên {N_ALL} bài đạt", "Phần 6  ·  Kiểm thử")
for i, (v, l) in enumerate([(TESTS, "tổng số bài đạt"), (str(N_E2E), "bài kiểm tra trang, bảo mật,\nđơn hàng, phân quyền"), (str(N_FLOW), "bài kiểm tra luồng nghiệp vụ,\ncộng 1 bài bộ chọn biến thể")]):
    big(s, 0.6, 1.9 + i * 1.65, 3.4, v, l, h=1.5, accent=i == 0)
text(s, 4.4, 1.8, 8.3, 0.4, "Bài kiểm tra luồng nghiệp vụ theo nhóm chức năng", 14, True, INK, anchor="top")
chart(s, XL_CHART_TYPE.BAR_CLUSTERED, 4.4, 2.2, 8.35, 4.55, [a for a, _ in areas], [n for _, n in areas], fmt="0", label_size=12)

s = new_slide("Bảo mật được kiểm thử, không chỉ khai báo", "Phần 6  ·  Kiểm thử")
sec = [("Mật khẩu", "Chỉ lưu \"dấu vân tay\" (bcrypt), không lưu mật khẩu thật"), ("Chống phá dữ liệu", "Tách lệnh và dữ liệu khi truy vấn (chống SQL injection)"),
       ("Chống bấm hộ", "Mã bí mật đi kèm mọi biểu mẫu (chống CSRF)"), ("Đăng nhập sai", "Sai 5 lần khóa 15 phút; báo lỗi chung chung"),
       ("Tự đăng xuất", "Khách sau 2 giờ, quản trị sau 30 phút không thao tác"), ("Phân quyền", "Mỗi vai trò chỉ vào được khu vực của mình")]
for i, (t_, b_) in enumerate(sec):
    card(s, 0.6 + (i % 3) * 4.1, 1.95 + (i // 3) * 2.45, 3.95, 2.2, t_, b_, False, 16, 13)

s = new_slide("Những gì chưa làm (nói thật)", "Phần 6  ·  Kết luận")
for i, (t_, b_) in enumerate([("Thanh toán thật", "Online là giả lập; SePay mới thử bằng thông báo giả lập, chưa chạy với tài khoản ngân hàng thật"), ("Email thông báo", "Chưa gửi email xác nhận đơn và quên mật khẩu thật"),
                              ("Tồn kho hàng Apple", "Là số mặc định, vì CellphoneS không công khai tồn kho"), ("Đơn khách quên xác nhận", "Chưa tự chuyển trạng thái khi khách không bấm \"Đã nhận hàng\"")]):
    card(s, 0.6 + (i % 2) * 6.2, 1.95 + (i // 2) * 2.45, 5.95, 2.2, t_, b_, False, 18, 15)

s = new_slide("Hướng phát triển tiếp theo", "Phần 6  ·  Kết luận")
for i, (t_, b_) in enumerate([("Thanh toán thật", "Chạy SePay với tài khoản thật, nối cổng VNPay, MoMo"), ("Email theo dõi đơn", "Gửi email mỗi khi đơn đổi trạng thái"),
                              ("Thống kê nâng cao", "Biểu đồ doanh thu theo tháng, sản phẩm bán chạy"), ("Ứng dụng điện thoại", "Dùng chung cơ sở dữ liệu hiện tại")]):
    card(s, 0.6 + (i % 2) * 6.2, 1.95 + (i // 2) * 2.45, 5.95, 2.2, t_, b_, i == 0, 18, 15)

s = new_slide("Bàn giao và cảm ơn", "Kết luận")
table(s, 0.6, 1.9, 12.15, [3.6, 8.55], [
    ["Sản phẩm", "Vị trí"],
    ["Mã nguồn", "github.com/huyfls/zentech-du-an-1"],
    ["Báo cáo, kiểm thử, hướng dẫn", "Thư mục NOP_BAI_GIAI_DOAN_2"],
    ["Cơ sở dữ liệu", "NOP_BAI_GIAI_DOAN_2/2_Database/zentech_full_dump.sql"],
    ["Chạy trên Windows", "windows\\1_cai_dat.bat rồi windows\\2_chay_web.bat"]], row_h=0.68, size=14)
text(s, 0.6, 5.55, 12.15, 0.9, "Xin cảm ơn thầy và các bạn đã lắng nghe", 28, True, ACCENT, align="center")
text(s, 0.6, 6.55, 12.15, 0.35, "Câu hỏi và thảo luận", 14, False, MUTED, align="center")

prs.save(OUT)
print(f"Đã lưu {OUT}  ({len(prs.slides)} slide)")
for w in warnings: print("CẢNH BÁO:", w)
if not warnings: print("Không có ô chữ nào tràn khung.")
