#!/usr/bin/env python3
"""สร้างหน้าความรู้จาก _src/*.md: python3 _src/build.py (ต้องมี pip install markdown)"""
import re, runpy, sys
from datetime import date
from pathlib import Path
import markdown
from ui import *
pages = []
for f in sorted((ROOT / "_src").glob("*.md")):
    head, body = f.read_text("utf-8").split("\n---\n", 1)
    m = dict(l.split(": ", 1) for l in head.strip().splitlines())
    m = {k: re.sub(r"Longeo(?!\.Lab|Lab)", "Longeo.Lab", v) for k, v in m.items()}; body = re.sub(r"Longeo(?!\.Lab|Lab)", "Longeo.Lab", body)   # ชื่อแบรนด์เดียวกันทั้งเว็บ
    m["slug"], m["body"] = f.stem, body
    for k in ("title", "desc", "published", "updated", "related"):
        if k not in m: sys.exit(f"{f.name}: ขาด {k}")
    if not re.fullmatch(r"[a-z0-9-]+", f.stem): sys.exit(f"{f.name}: slug ไม่ถูก")
    pages.append(m)
by = {p["slug"]: p for p in pages}
TH = "ม.ค. ก.พ. มี.ค. เม.ย. พ.ค. มิ.ย. ก.ค. ส.ค. ก.ย. ต.ค. พ.ย. ธ.ค.".split()
def thai(s): d = date.fromisoformat(s); return f"{d.day} {TH[d.month-1]} {d.year+543}"
def links(ps): return '<ul class="more">' + "".join(f'<li><a href="../{p["slug"]}/">{e(p["title"])}</a></li>' for p in ps) + "</ul>"
for p in pages:
    rel = p["related"].split()
    bad = [r for r in rel if r not in by] + [x for x in re.findall(r"\]\(\.\./([a-z0-9-]+)/", p["body"]) if x not in by and not (ROOT / x).is_dir()]
    if bad: sys.exit(f'{p["slug"]}: ลิงก์ไปหน้าที่ไม่มี {bad}')
    b = markdown.markdown(p["body"], extensions=["tables", "sane_lists"]).replace("<table>", '<div class="t"><table>').replace("</table>", "</table></div>")
    b = re.sub(r"(\d) (ตร\.ม\.|ลบ\.ม\.)", "\\1\u00a0\\2", b)
    food = p.get("cat") == "food"
    cta = ("เช็กโปรตีนวันนี้ฟรี", "กดเลือกอาหารที่กินไปแล้ว ดูว่าได้โปรตีนพอกับน้ำหนักตัวไหม", "../food/#check", "เช็กโปรตีน") if food else ("เช็กห้องของคุณฟรี", "ใส่เขตที่อยู่และขนาดห้อง แล้วดูว่าควรใช้เครื่องแรงเท่าไหร่และวางตรงไหน", "../check/", "เช็กห้องของฉัน")
    main = f'<article class="art" style="padding-inline:max(5vw,20px)"><h1>{e(p["title"])}</h1><p class="d">อัปเดต {thai(p["updated"])}</p>\n{b}\n<h2>{cta[0]}</h2><p>{cta[1]}</p><p><a class="btn" href="{cta[2]}" data-t="art-{p["slug"]}">{cta[3]}</a></p><h2>อ่านต่อ</h2>{links([by[r] for r in rel])}</article>'
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["desc"], "inLanguage": "th", "datePublished": p["published"], "dateModified": p["updated"], "mainEntityOfPage": f'{BASE}{p["slug"]}/', "author": ORG, "publisher": ORG}
    write(p["slug"], shell(p["title"], p["desc"], p["slug"] + "/", main, ld, "guide", kind="article"))
gt, gd = "ความรู้เรื่องอาหารและอากาศ", "บทความเรื่องโปรตีน วิตามิน การเลือกเครื่องฟอกอากาศ และฝุ่นในห้อง พร้อมแหล่งอ้างอิง"
new = sorted(pages, key=lambda p: p["published"], reverse=True)
grp = "".join(f"<h2>{t}</h2>{links(ps)}" for t, ps in (("อาหารและสารอาหาร", [p for p in new if p.get("cat") == "food"]), ("ฝุ่นและอากาศในห้อง", [p for p in new if p.get("cat") != "food"])) if ps)
write("guide", shell(gt, gd, "guide/", f'<article class="art" style="padding-inline:max(5vw,20px)"><h1>{gt}</h1>{grp}</article>', {"@context": "https://schema.org", "@type": "CollectionPage", "name": gt, "url": BASE + "guide/"}, "guide"))
runpy.run_path(str(ROOT / "_src/home.py")); runpy.run_path(str(ROOT / "_src/compare.py"))
last = max(p["updated"] for p in pages)
urls = [(q, last) for q in ("", "air/", "check/", "food/", "bodykey/", "protein/", "double-x/", "compare/", "join/", "guide/")] + [(p["slug"] + "/", p["updated"]) for p in pages]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n", "utf-8")
print("สร้างแล้ว", len(pages), "หน้า")
