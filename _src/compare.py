#!/usr/bin/env python3
"""หน้าเทียบอาหาร (/compare/) และหน้าลิงก์ Shopee สายอาหาร (/shop/food/) : home.py และ build.py เรียกให้เอง
หน้า /shop/food/ ห้ามมีชื่อหรือลิงก์แอมเวย์เด็ดขาด (เงื่อนไข Shopee ข้อ 8.2(จ)) ลิงก์ Shopee ห้ามอยู่ในหน้าอื่น
ใส่เฉพาะตัวเลขบนฉลากหรือประกาศของร้าน Shopee Mall ห้ามเขียนสรรพคุณและห้ามจัดอันดับ"""
import re
from ui import *
SEEN = "30 ธ.ค. 2569"
SH = "https://s.shopee.co.th/"
# id, ชื่อ, ชนิด, [ค่าตามหัวตาราง], ราคา, ลิงก์, หมายเหตุหน้า Shopee
G = [
 ("meal", "อาหารทดแทนมื้อ", ["พลังงานต่อซอง", "โปรตีน", "ใยอาหาร", "ราคาที่เห็น"],
  ("BodyKey สูตรน้ำตาลน้อยกว่า", "../bodykey/", "โปรตีนจากพืช", ["205 kcal", "17 ก.", "5 ก.", "1,870 บาท / 14 ซอง"]),
  [("lod", "Dr.PONG LOD 001", "ซองละ 51 กรัม", ["211 kcal", "22 ก.", "4.2 ก.", "เริ่ม 352 บาท แล้วแต่ขนาด"], "3Vmz8KKAvq", "เริ่ม 352 บาท แล้วแต่จำนวนซองที่เลือก"),
   ("biovitt", "biovitt Meal Replacement รสช็อกโกแลต", "ซองชง", ["200 kcal", "25 ก.", "4 ก.", "เริ่ม 494 บาท แล้วแต่ขนาด"], "LpxMwkpQv", "เริ่ม 494 บาท แล้วแต่ขนาดที่เลือก"),
   ("suntory", "Suntory Meal Replacement รสโกโก้", "ซองชง มีแอลคาร์นิทีน 250 มก.", ["200 kcal", "22 ก.", "10 ก.", "1,760 บาท ชุด 1 แถม 1"], "8VBf5xlQky", "1,760 บาท ชุด 1 แถม 1 ประกาศระบุหมดอายุ ก.พ. 2570")]),
 ("protein", "โปรตีนผง", ["มาจาก", "โปรตีนต่อครั้ง", "น้ำตาล", "ราคาที่เห็น"],
  ("Nutrilite All Plant Protein", "../protein/", "", ["ถั่วเหลือง ข้าวสาลี ถั่วลันเตา", "35 ก. ต่อ 2 ช้อน (40 ก.)", "0 ก.", "2,530 บาท / 900 ก."]),
  [("plantae", "Plantae Complete Plant Protein รสมัทฉะ", "โปรตีนพืช", ["พืช", "30 ก.", "ไม่เติมน้ำตาล", "1,690 บาท / 800 ก."], "1LiUYQQXd4", "1,690 บาท / 800 กรัม"),
   ("matell", "MATELL Whey Protein Isolate", "เวย์ไอโซเลต จากนมวัว", ["นมวัว", "27 ก. ต่อ 1 ช้อน (30 ก.)", "0 ก.", "799 บาท / 908 ก."], "6q3R6cK9SF", "799 บาท / 908 กรัม"),
   ("baam", "BAAM My Whey Protein Max 1 LB", "เวย์ จากนมวัว", ["นมวัว", "25 ก.", "น้อยกว่า 1 ก.", "785 บาท / 1 ปอนด์"], "8VBf61jCEj", "785 บาท / 1 ปอนด์")]),
 ("vitamin", "วิตามินและแร่ธาตุรวม", ["วิตามินและแร่ธาตุ", "พืชและสารสกัด", "จำนวน", "ราคาที่เห็น"],
  ("Nutrilite Double X", "../double-x/", "", ["22 ชนิด", "22 ชนิด", "186 เม็ด วันละ 6 เม็ด ได้ 31 วัน", "2,600 บาท"]),
  [("swisse", "Swisse Multivitamin With B Vitamins", "30 เม็ด", ["23 ชนิด", "ดูที่ฉลาก", "30 เม็ด", "560 บาท"], "40jFjpOppp", "560 บาท / 30 เม็ด"),
   ("blackmores", "Blackmores Multivitamin Active", "สารอาหารรวม 23 ชนิดตามประกาศของร้าน", ["รวม 23 ชนิด นับโคคิวเท็นและลูทีนด้วย", "ดูที่ฉลาก", "50 เม็ด", "479 บาท"], "907vh3aozq", "479 บาท / 50 เม็ด")])]
def table(g):
    _, t, cols, own, rs = g
    row = lambda n, sub, vals, link: f'<tr><th scope="row">{n}{f"<small>{sub}</small>" if sub else ""}</th>{"".join(f"<td>{v}</td>" for v in vals)}<td>{link}</td></tr>'
    return (f'<section id="{g[0]}"><h2>{t}</h2><div class="t cmp"><table><thead><tr><th scope="col">สินค้า</th>{"".join(f"<th scope=col>{c}</th>" for c in cols)}<th scope="col">ดูต่อ</th></tr></thead><tbody>'
      + row(own[0], own[2], own[3], f'<a href="{own[1]}" data-t="cmp-{own[1][3:-1]}">รายละเอียด</a>')
      + "".join(row(n, s, v, f'<a href="../shop/food/#{i}" data-t="cmp-{i}">ดูราคา</a>') for i, n, s, v, *_ in rs) + "</tbody></table></div>")
TIP = {"meal": "ถ้าอยากได้โปรตีนต่อซองสูงกว่า สามยี่ห้อล่างให้มากกว่า BodyKey ถ้าคุมน้ำตาล ให้เทียบบรรทัดน้ำตาลบนฉลากของแต่ละรสด้วย ดู<a href='../meal-replacement-guide/'>วิธีเลือกอาหารทดแทนมื้อ</a>",
 "protein": "ถ้าดูแค่ราคาต่อกรัมโปรตีน เวย์มักถูกกว่า ส่วนโปรตีนพืชเหมาะกับคนที่ไม่กินนมหรือกินมังสวิรัติ ดู<a href='../plant-vs-whey-protein/'>โปรตีนพืชกับเวย์ต่างกันยังไง</a>",
 "vitamin": "จำนวนชนิดที่มากกว่าไม่ได้แปลว่าดีกว่า ให้ดูปริมาณต่อวันบนฉลาก และอย่ากินวิตามินรวมหลายยี่ห้อพร้อมกัน ดู<a href='../multivitamin-need/'>ใครจำเป็นต้องกินวิตามินรวม</a>"}
main = ('<article class="art" style="padding-inline:max(5vw,20px);max-width:1080px"><h1>เทียบโปรตีน อาหารทดแทนมื้อ และวิตามินรวม</h1><p class="d">ดูราคาเมื่อ ' + SEEN + '</p>'
  '<p>ตารางนี้วางตัวเลขจากฉลากและหน้าร้านไว้ข้างกัน ให้คุณเทียบเอง เราไม่ได้ทดสอบสินค้าและไม่ได้จัดอันดับ</p>'
  '<p class="fine">Longeo.Lab ขาย BodyKey, Nutrilite และ Double X และได้ค่าคอมมิชชันจากลิงก์ร้านค้าของยี่ห้ออื่นด้วย</p>'
  + "".join(table(g) + f'<p style="margin-top:16px">{TIP[g[0]]}</p></section>' for g in G) +
  '<h2>ก่อนซื้อ</h2><ul><li>ราคาและโปรเปลี่ยนทุกวัน ให้ดูขนาดที่เลือกและวันหมดอายุก่อนจ่าย</li><li>เช็กเลข อย. และสารก่อภูมิแพ้บนฉลากจริง โดยเฉพาะนม ถั่วเหลือง และข้าวสาลี</li><li>ตั้งครรภ์ เป็นโรคไต มีโรคประจำตัว หรือกินยาอยู่ ให้ถามแพทย์หรือเภสัชกรก่อน</li></ul>'
  '<p class="fine">ที่มา: ฉลากและหน้าสินค้าของแอมเวย์ ประกาศสินค้าในร้าน Shopee Mall และหน้าสินค้าของร้านค้าปลีก ตัวเลขอาจต่างกันตามรส</p></article>')
write("compare", shell("เทียบโปรตีนผง อาหารทดแทนมื้อ และวิตามินรวม", "เทียบโปรตีน พลังงาน ใยอาหาร จำนวนวิตามิน และราคาของ BodyKey, Nutrilite, Plantae, MATELL, BAAM, Dr.PONG, Suntory, Swisse และ Blackmores", "compare/", main, {"@context": "https://schema.org", "@type": "WebPage", "name": "เทียบโปรตีน อาหารทดแทนมื้อ และวิตามินรวม", "url": BASE + "compare/", "publisher": ORG}, "food"))
# ---- หน้าลิงก์ Shopee แยก ใช้หน้าตาเดียวกับ shop/index.html
o = (ROOT / "shop/index.html").read_text("utf-8")
head, tail = o[:o.index("<h1>")], '</main><script src="/s/n.js" defer></script></body></html>'
head = head.replace("เครื่องฟอกอากาศใน Shopee", "โปรตีนและวิตามินใน Shopee")
pic = lambda i, n: f'<img class="pi" src="../../s/img/shop/{i}.webp" alt="{n}" width="320" height="320" loading="lazy">' if (ROOT / f"s/img/shop/{i}.webp").exists() else ""   # รูปจาก Shopee เท่านั้น เจ้าของยืนยันสิทธิ์เมื่อ 30 ธ.ค. 2569
body = "".join(f'<h2 style="margin-top:44px;color:#0a786c;font-size:17px">{g[1]}</h2><ul style="margin-top:14px">' + "".join(f'<li id="{i}">{pic(i, n)}<h2>{n}</h2><p class="m">{s}</p><p class="p">{note}</p><a href="{SH}{c}" rel="sponsored noopener">ดูราคาวันนี้ใน Shopee</a></li>' for i, n, s, v, c, note in g[4]) + "</ul>" for g in G)
s = head + f'<h1>ดูราคาในร้าน Shopee</h1><p class="n">Longeo.Lab ได้ค่าคอมมิชชันเมื่อคุณซื้อผ่านลิงก์ในหน้านี้</p>{body}<p class="n">ราคาที่เห็นเมื่อ {SEEN} ก่อนจ่ายให้เช็กขนาด วันหมดอายุ เลข อย. และสารก่อภูมิแพ้บนฉลาก ผลิตภัณฑ์เสริมอาหารไม่มีผลในการป้องกันหรือรักษาโรค</p>' + tail
assert not re.search("amway|แอมเวย์|nutrilite|bodykey|double x|atmosphere", s, re.I)
(ROOT / "shop/food").mkdir(exist_ok=True); (ROOT / "shop/food/index.html").write_text(s, "utf-8")
print("เทียบสินค้า", sum(len(g[4]) for g in G), "ตัว")
