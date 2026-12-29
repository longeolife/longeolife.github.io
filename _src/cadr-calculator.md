title: คำนวณขนาดเครื่องฟอกอากาศตามขนาดห้อง
desc: ใส่ความกว้าง ความยาว และความสูงเพดาน แล้วดูว่าห้องคุณควรใช้เครื่องฟอกอากาศที่มี CADR เท่าไหร่ ทั้ง ลบ.ม./ชม. และ cfm
published: 2026-12-29
updated: 2026-12-29
related: air-purifier-30-sqm what-is-cadr where-to-place-air-purifier
---
ใส่ขนาดห้องเป็นเมตร แล้วเอาเลขที่ได้ไปเทียบกับ CADR บนฉลาก

<form class="calc" id="calc" onsubmit="return false"><label>กว้าง (เมตร)<input id="w" type="number" inputmode="decimal" min="1" max="30" step="0.1" value="5"></label><label>ยาว (เมตร)<input id="l" type="number" inputmode="decimal" min="1" max="30" step="0.1" value="6"></label><label>เพดานสูง (เมตร)<input id="h" type="number" inputmode="decimal" min="2" max="8" step="0.1" value="2.6"></label><label>วิธีใช้<select id="q"><option value="1">เปิดแรงได้</option><option value="1.25">อยากเปิดเบา โดยเฉพาะตอนนอน</option></select></label><output id="o" aria-live="polite">ห้อง 30 ตร.ม. ควรใช้ CADR อย่างน้อย<br><b>390</b> ลบ.ม./ชม.</output></form>
<script>(function(){var g=function(i){return document.getElementById(i)},f=function(){var a=["w","l","h"].map(function(i){return g(i).valueAsNumber});if(!a.every(function(x){return x>0&&x<=30})){g("o").textContent="ใส่ขนาดห้องให้ครบก่อน";return}var c=a[0]*a[1]*a[2]*5*g("q").value,m=Math.ceil(c/10-1e-6)*10;g("o").innerHTML="ห้อง "+(a[0]*a[1]).toLocaleString("th-TH",{maximumFractionDigits:1})+" ตร.ม. ควรใช้ CADR อย่างน้อย<br><b>"+m.toLocaleString("th-TH")+"</b> ลบ.ม./ชม. หรือราว "+Math.ceil(c/16.99-1e-6)*10+" cfm"};g("calc").addEventListener("input",f);f()})()</script>

## คิดจากอะไร

**กว้าง × ยาว × สูง × 5 = CADR ที่ควรมี (ลบ.ม./ชม.)**

เลข 5 คือจำนวนรอบที่อากาศทั้งห้องควรผ่านเครื่องในหนึ่งชั่วโมง ใกล้กับ [คำแนะนำที่ Energy Star อ้างจาก EPA](https://energystar.gov/products/ask-the-experts/how-choose-room-air-cleaner) ที่อย่างน้อย 4.8 รอบ ถ้าเลือกเปิดเบา หน้านี้เผื่อเพิ่มให้ 25%

## ใช้ผลลัพธ์ยังไง

1. หา CADR ค่าควันหรือ PM2.5 บนฉลาก ถ้าไม่แน่ใจ อ่าน [CADR คืออะไร](../what-is-cadr/)
2. เลือกรุ่นที่ได้เท่ากับหรือมากกว่าเลขด้านบน
3. ถ้าไม่มีรุ่นเดียวที่ถึง ใช้สองเครื่องแล้วรวม CADR กันได้ ในห้องที่โล่งถึงกัน

## ห้องที่ต้องคิดต่างออกไป

- **มีประตูกั้น** คำนวณทีละห้อง ไม่ใช่ทั้งยูนิต
- **ห้องรูปตัว L** แบ่งเป็นสี่เหลี่ยมสองส่วน คำนวณแยกแล้วบวกกัน
- **ห้องเพดานสูงหรือ loft** ใส่ความสูงจริง เพราะปริมาตรอากาศเพิ่มตามความสูง
- **ติดถนนใหญ่หรือปิดหน้าต่างไม่สนิท** ฝุ่นเข้าตลอด ให้เผื่อเพิ่มและอุดรอยรั่วก่อน

ได้ขนาดแล้ว ดูต่อว่า [เครื่องฟอกควรวางตรงไหน](../where-to-place-air-purifier/)
