#!/usr/bin/env python3
"""Build chuong-XXX.html + index.html from src/chuong-XXX.txt using template.html.

src file format: line 1 = chapter title; one paragraph per line;
optional '## Ghi chú' section at the end: '- term :: explanation' (tooltip on first
occurrence of term in the text + listed at the end) or '- text' (listed only).
"""
import glob, html, os, re

BOOK = "Mô phỏng xong rồi hẵng yêu"
ROOT = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(ROOT, "template.html"), encoding="utf-8").read()
srcs = sorted(glob.glob(os.path.join(ROOT, "src", "chuong-*.txt")))
esc = html.escape
chapters = []

for path in srcs:
    slug = os.path.splitext(os.path.basename(path))[0]
    lines = open(path, encoding="utf-8").read().splitlines()
    title, rest = lines[0].strip(), lines[1:]
    body, notes, in_notes = [], [], False
    for ln in rest:
        ln = ln.strip()
        if not ln:
            continue
        if ln.startswith("## "):
            in_notes = True
            continue
        (notes if in_notes else body).append(ln[2:] if in_notes and ln.startswith("- ") else ln)
    chapters.append((slug, title, body, notes))

def link(i, cls, label):
    if 0 <= i < len(chapters):
        return f'<a class="btn" id="{cls}" href="{chapters[i][0]}.html">{label}</a>'
    return f'<span class="btn">{label}</span>'

def render(body, notes):
    """Escape paragraphs; wrap the first occurrence of each note term in a tooltip span.

    A note line "term :: explanation" gets a tooltip; a note without "::" is listed at the end only.
    """
    paras = [esc(p, quote=False) for p in body]
    items = []
    for k, n in enumerate(notes, 1):
        if " :: " not in n:
            items.append(f"    <li>{esc(n, quote=False)}</li>")
            continue
        term, expl = (x.strip() for x in n.split(" :: ", 1))
        t = esc(term, quote=False)
        items.append(f'    <li id="n{k}"><b>{t}</b>: {esc(expl, quote=False)}</li>')
        for j, p in enumerate(paras):
            m = re.search(re.escape(t), re.sub(r"<[^>]*>", lambda x: "\0" * len(x.group()), p), re.I)
            if m:
                a, z = m.span()
                paras[j] = (p[:a] + f'<span class="tip" tabindex="0" role="button" data-tip="{esc(expl)}" data-n="{k}">'
                            + p[a:z] + "</span>" + p[z:])
                break
        else:
            print(f"  ! note term not found in text: {term}")
    return "\n".join(f"<p>{p}</p>" for p in paras), "\n".join(items)


for i, (slug, title, body, notes) in enumerate(chapters):
    body_html, notes_html = render(body, notes)
    page = (tpl.replace("{{TITLE}}", esc(title))
               .replace("{{SHORT}}", esc(title.split(":")[0]))
               .replace("{{BOOK}}", esc(BOOK))
               .replace("{{BODY}}", body_html)
               .replace("{{NOTES}}", notes_html)
               .replace("{{PREV}}", link(i - 1, "prev", "‹ Chương trước"))
               .replace("{{NEXT}}", link(i + 1, "next", "Chương sau ›")))
    if not notes:
        page = re.sub(r'<section class="notes">.*?</section>', "", page, flags=re.S)
    open(os.path.join(ROOT, slug + ".html"), "w", encoding="utf-8").write(page)

# table of contents
items = "\n".join(f'<li><a href="{s}.html">{esc(t)}</a></li>' for s, t, _, _ in chapters)
toc = f"""<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="robots" content="noindex, nofollow"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(BOOK)} · Mục lục</title>
<link href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,600&family=Be+Vietnam+Pro:wght@400;600&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#f4ecd8;color:#3b2f20;font-family:"Be Vietnam Pro",system-ui,sans-serif}}
@media (prefers-color-scheme:dark){{body{{background:#111315;color:#c9c5bc}} main{{background:#1b1e21!important;border-color:#2b2f33!important}} li a{{border-color:#2b2f33!important}}}}
main{{max-width:760px;margin:32px auto;background:#fbf5e6;border:1px solid #e2d6b9;border-radius:6px;padding:40px clamp(18px,5vw,48px)}}
h1{{font-family:"Literata",Georgia,serif;font-size:34px;line-height:1.2;margin:0 0 6px}}
.by{{color:#8a7a62;margin:0 0 24px}}
.go{{display:inline-block;background:#b5651d;color:#fff;text-decoration:none;padding:12px 20px;border-radius:8px;margin-bottom:28px}}
h2{{font-size:16px;margin:0 0 10px}}
ol{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:0 24px}}
li a{{display:block;padding:12px 2px;border-bottom:1px solid #e2d6b9;color:inherit;text-decoration:none}}
li a:hover{{color:#b5651d}}
@media (max-width:600px){{main{{margin:0;border:0;border-radius:0}}}}
</style></head><body><main>
<h1>{esc(BOOK)}</h1>
<p class="by">Tác giả: Xích Gian Huỳnh Hỏa (尺间萤火) · Đã dịch {len(chapters)} chương</p>
<a class="go" id="go" href="{chapters[-1][0] if chapters else '#'}.html">Đọc chương mới nhất ›</a>
<h2>Danh sách chương</h2>
<ol>
{items}
</ol>
</main></body></html>
"""
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(toc)
print(f"Built {len(chapters)} chapter(s) + index.html")
