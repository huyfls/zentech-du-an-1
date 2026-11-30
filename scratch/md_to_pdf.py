"""Chuyển một file Markdown (có ảnh, bảng) thành PDF A4 bằng Chrome. Chạy: python scratch/md_to_pdf.py docs/X.md docs/X.pdf"""
import sys, markdown
from pathlib import Path
from playwright.sync_api import sync_playwright

src, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
body = markdown.markdown(src.read_text(encoding="utf-8"), extensions=["tables", "fenced_code", "sane_lists"])
html = f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><base href="{src.parent.as_uri()}/">
<style>
@page {{ size: A4; margin: 16mm 15mm 18mm; }}
body {{ font-family: -apple-system, "Helvetica Neue", Arial, sans-serif; font-size: 10.5pt; line-height: 1.55; color: #1d1d1f; }}
h1 {{ font-size: 21pt; color: #0f5de0; margin: 0 0 6pt; }}
h2 {{ font-size: 15pt; margin: 18pt 0 6pt; padding-bottom: 4pt; border-bottom: 2px solid #0f5de0; break-after: avoid; }}
h3 {{ font-size: 12pt; margin: 14pt 0 4pt; break-after: avoid; }}
p, li {{ margin: 4pt 0; }}
code {{ font-family: Menlo, monospace; font-size: 9pt; background: #f2f4f7; padding: 1px 4px; border-radius: 3px; }}
pre {{ background: #f5f5f7; border: 1px solid #e1e3e8; border-radius: 6px; padding: 8pt 10pt; break-inside: avoid; }}
pre code {{ background: none; padding: 0; }}
table {{ border-collapse: collapse; width: 100%; margin: 6pt 0; font-size: 9.5pt; break-inside: avoid; }}
th {{ background: #0f5de0; color: #fff; text-align: left; }}
th, td {{ border: 1px solid #e1e3e8; padding: 5pt 7pt; vertical-align: top; }}
tr:nth-child(even) td {{ background: #f7f8fa; }}
blockquote {{ margin: 6pt 0; padding: 6pt 10pt; background: #e8f0fe; border-left: 3px solid #0f5de0; border-radius: 4px; }}
img {{ display: block; max-width: 100%; max-height: 68mm; margin: 6pt auto; border: 1px solid #e1e3e8; border-radius: 6px; break-inside: avoid; }}
hr {{ border: none; border-top: 1px solid #e1e3e8; margin: 14pt 0; }}
</style></head><body>{body}</body></html>"""
tmp = src.parent / ".tmp_md_to_pdf.html"
tmp.write_text(html, encoding="utf-8")
try:
    with sync_playwright() as p:
        br = p.chromium.launch(channel="chrome")
        pg = br.new_page(); pg.goto(tmp.as_uri(), wait_until="load")
        pg.pdf(path=str(out), format="A4", print_background=True, display_header_footer=True,
               header_template="<span></span>",
               footer_template='<div style="font-size:8px;color:#888;width:100%;text-align:center"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
               margin={"top": "16mm", "bottom": "18mm", "left": "15mm", "right": "15mm"})
        br.close()
finally:
    tmp.unlink(missing_ok=True)
print("Đã tạo", out)
