"""โครงหน้าเว็บที่ทุกหน้าใช้ร่วมกัน: หัว เมนู ท้าย"""
import hashlib, html, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BASE = "https://longeolife.github.io/"   # เปลี่ยนที่เดียวเมื่อมีโดเมนของตัวเอง
AIR = "https://longeolife.github.io/air/"
e = html.escape
VER = hashlib.md5(b"".join((ROOT / "s" / f).read_bytes() for f in ("site.css", "motion.js", "lab.js"))).hexdigest()[:8]   # กันมือถือจำหน้าตาเก่า
ORG = {"@type": "Organization", "name": "Longeo.Lab", "alternateName": "Longeo", "url": BASE}
TK = "document.addEventListener('click',e=>{const a=e.target.closest('[data-t]');if(!a)return;try{if(localStorage.getItem('lg-in')=='1')import('/acct.js').then(q=>q.track('click',a.dataset.t)).catch(()=>{})}catch{}});"
def shell(title, desc, path, main, ld, nav="", js="", kind="website"):
    u, r = BASE + path, "../" * path.count("/") or "./"
    m = lambda k, h, t: f'<a href="{h}"{" aria-current=page" if k == nav else ""}>{t}</a>'
    return f"""<!DOCTYPE html>
<html lang="th"><head><meta charset="utf-8"><title>{e(title)}{"" if "Longeo.Lab" in title else " | Longeo.Lab"}</title>
<meta name="description" content="{e(desc)}"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{u}"><meta property="og:type" content="{kind}"><meta property="og:url" content="{u}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{BASE}s/img/og.jpg">
<link rel="stylesheet" href="{r}s/site.css?v={VER}"><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("<", chr(92) + "u003c")}</script></head>
<body><header class="top"><div class="in"><a href="{r}" aria-label="Longeo.Lab หน้าแรก"><img src="{r}s/img/logo-ink.webp" alt="Longeo.Lab" width="138" height="32"></a><nav aria-label="เมนูหลัก">{m("air", AIR, "เครื่องฟอก")}{m("food", r + "food/", "อาหาร")}{m("vit", r + "double-x/", "วิตามิน")}{m("guide", r + "guide/", "ความรู้")}</nav>{f'<a class="btn" href="check/" data-t="check-top">เช็กห้องฟรี</a>' if not path else f'<a class="btn" href="{r}join/" data-t="join-top">สมัครสมาชิก</a>'}</div></header>
<main>{main}</main>
<footer><div class="in"><nav aria-label="ลิงก์ท้ายหน้า"><a href="{r}check/">เช็กห้องฟรี</a><a href="{AIR}">Atmosphere</a><a href="{r}food/">เช็กโปรตีน</a><a href="{r}bodykey/">BodyKey</a><a href="{r}protein/">โปรตีนพืช</a><a href="{r}double-x/">Double X</a><a href="{r}compare/">เทียบยี่ห้อ</a><a href="{r}guide/">บทความ</a><a href="{r}join/">วิธีสมัคร</a><a href="{r}me/">ข้อมูลของฉัน</a><a href="{r}privacy/">ความเป็นส่วนตัว</a></nav>
<p>Longeo.Lab ดูแลโดยนักธุรกิจแอมเวย์อิสระ ไม่ใช่เว็บทางการของแอมเวย์ เราได้รายได้เมื่อคุณซื้อสินค้าผ่านการสมัครจากเว็บนี้ เนื้อหาเขียนโดยใช้ AI ช่วย เป็นความรู้ทั่วไป ไม่ใช่คำแนะนำทางการแพทย์</p>
<p>ผลิตภัณฑ์เสริมอาหารไม่มีผลในการป้องกันหรือรักษาโรค อ่านคำเตือนในฉลากก่อนบริโภค ควรกินอาหารหลากหลายครบ 5 หมู่ ในสัดส่วนที่เหมาะสมเป็นประจำ</p></div></footer>
<script type="module" src="{r}s/motion.js?v={VER}"></script><script type="module">{TK}{js}</script><script src="/s/n.js" defer></script></body></html>
"""
def write(path, s):
    d = ROOT / path; d.mkdir(exist_ok=True); (d / "index.html").write_text(s, "utf-8")
