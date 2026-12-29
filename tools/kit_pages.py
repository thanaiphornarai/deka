"""หน้าเครื่องมือ: deadline/ (นับวันหมดสิทธิ) และ union/ (ชุดเครื่องมือสหภาพ) ต้นฉบับอยู่ใน tools/kit/ เรียกจาก build_topics.py"""
import os,json,hashlib
K='tools/kit/'; o=lambda f:open(K+f,encoding='utf8').read()
CHK='29 ธันวาคม 2569'
F=[('union-1-general-meeting','รายงานการประชุมใหญ่ ลงมติข้อเรียกร้อง','ใช้ในขั้นที่ 1 มีช่องมติ คะแนน และขอบเขตอำนาจผู้แทน'),('union-2-demand-by-union','หนังสือแจ้งข้อเรียกร้อง โดยสหภาพ','ใช้เมื่อสมาชิกไม่น้อยกว่า 1 ใน 5 พร้อมบัญชีผู้แทนเจรจา'),('union-3-demand-by-employees','หนังสือแจ้งข้อเรียกร้อง โดยลูกจ้างลงชื่อ','ใช้เมื่อไม่มีสหภาพ พร้อมแผ่นลงลายมือชื่อ 20 คน'),('union-4-negotiators','หนังสือแจ้งชื่อผู้แทนเจรจาและที่ปรึกษา','ใช้ได้ทั้งฝ่ายนายจ้างและฝ่ายลูกจ้าง'),('union-5-agreement','บันทึกข้อตกลงเกี่ยวกับสภาพการจ้าง','ใช้เมื่อตกลงกันได้ มีข้อปิดประกาศและจดทะเบียน'),('union-6-dispute-notice','หนังสือแจ้งข้อพิพาทแรงงาน','เตรียมไว้ตั้งแต่วันยื่นข้อเรียกร้อง เพราะมีเวลาแจ้งแค่ 24 ชั่วโมง'),('union-7-strike-notice','หนังสือแจ้งการนัดหยุดงาน','ใช้เมื่อผ่านครบทุกขั้นแล้วเท่านั้น')]
P=[('deadline','เหลือกี่วันก่อนหมดสิทธิ คดีแรงงาน เลิกจ้าง ลาออก ค้างค่าจ้าง','ใส่วันที่เกิดเรื่อง แล้วดูวันสุดท้ายที่ต้องยื่น ที่ยื่น และหลักฐานที่ต้องเก็บ ทั้งถูกเลิกจ้าง ถูกบีบให้ลาออก ค้างค่าจ้าง บาดเจ็บจากงาน และอุทธรณ์คดีแรงงาน','ไม่แน่ใจว่าเหลือเวลาไหม','เล่าวันที่เกิดเหตุและเอกสารที่มีให้สำนักงานฟังได้ 09.30–17.30 น.'),
('union','ยื่นข้อเรียกร้องให้ถูกทุกขั้น พร้อมแบบหนังสือสหภาพแรงงาน','7 ขั้นตอนยื่นข้อเรียกร้องตาม พ.ร.บ.แรงงานสัมพันธ์ ตั้งแต่ประชุมใหญ่ เจรจา ไกล่เกลี่ย จนถึงนัดหยุดงาน พร้อมช่องนับวันและแบบหนังสือ Word 7 ฉบับ ใช้ฟรี','ไม่แน่ใจว่าถึงขั้นไหนแล้ว','เล่าขั้นตอนและวันที่ให้สำนักงานฟังก่อนยื่นได้ 09.30–17.30 น.')]
def build(B,ORG,e):
    for i,(n,title,desc,h,p) in enumerate(P):
        b=o(n+'_body.html')
        for k,(f,t,d) in enumerate(F,1): b=b.replace('{DOC%d}'%k,f'<a class="go s" href="#d{k}">แบบ: {t}</a>')
        b=b.replace('{FORMS}',''.join(f'<li id="d{k}"><h3>{t}</h3><p>{d}</p><a class="go" href="files/{f}.docx?v={hashlib.sha256(open("union/files/"+f+".docx","rb").read()).hexdigest()[:8]}" download="{f}.docx">ดาวน์โหลด Word</a></li>' for k,(f,t,d) in enumerate(F,1)))
        b=b.replace('{IMG}','../img/').replace('{BASE}','../')
        u=B+n+'/'; other=P[1-i]
        ld={"@context":"https://schema.org","@type":"WebApplication","name":title,"description":desc,"applicationCategory":"UtilitiesApplication","operatingSystem":"Any","inLanguage":"th","url":u,"offers":{"@type":"Offer","price":"0","priceCurrency":"THB"},"publisher":ORG}
        nav=''.join(f'<a href="{x}">{y}</a>' for x,y in (('../','ค้นหา'),('../topic/','ตามประเด็น'),('../calc/','คำนวณเงิน'),(f'../{other[0]}/','ชุดเครื่องมือสหภาพ' if i==0 else 'นับวันหมดสิทธิ'),('../forms/','แบบพิมพ์ศาล')))
        out=f'''<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | ทนายความคดีแรงงาน</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{u}">
<meta property="og:type" content="article">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{B}img/share.jpg">
<meta property="og:locale" content="th_TH">
<meta name="color-scheme" content="light">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai+Looped:wght@400;600;700&family=Anuphan:wght@500;600;700&display=swap">
<style>{o('kit.css')}</style>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body>
<div class="hd"><div class="w"><a href="https://www.thanaiphorn.com/">สำนักงานทนายความพรนารายณ์และเพื่อน</a>{nav}</div></div>
{b}
<div class="call"><div class="w"><div><h2>{h}</h2><p>{p}</p></div><a class="go red" href="tel:0813424263">โทร 081-3424263</a></div></div>
<footer><div class="w"><p><b>สำนักงานทนายความและที่ปรึกษากฎหมายพรนารายณ์และเพื่อน</b><br>ข้อมูลทั่วไปตามกฎหมายที่ตรวจเมื่อ {CHK} ไม่ใช่ความเห็นเฉพาะคดี ก่อนยื่นเรื่องสำคัญควรถามทนายความหรือเจ้าหน้าที่อีกครั้ง<br>อีเมล <a href="mailto:pornnarai2516@gmail.com">pornnarai2516@gmail.com</a> <a href="https://www.thanaiphorn.com/">www.thanaiphorn.com</a></p></div></footer>
<script>{o(n+'.js')}</script>
</body>
</html>
'''
        assert '{BASE}' not in out and '{DOC' not in out and '{IMG' not in out
        os.makedirs(n,exist_ok=True); open(n+'/index.html','w',encoding='utf8').write(out)
# ประเด็น -> เรื่องในหน้านับวัน
EV={**{k:'fired' for k in('unfair-dismissal','notice','ud-capacity','ud-conduct','ud-economic','ud-trust','sev-abandon','sev-dishonest','sev-negligence','sev-other','sev-rules','sev-rules-serious','sev-rules-warning','sev-wilful','temporary-closure','fixed-term','performance')},**{k:'resign' for k in('rd-resign','resign-or-dismiss','rd-scheme')},**{k:'unpaid' for k in('wd-unpaid','overtime','leave-holiday','wage-deduction')},**{k:'order' for k in('inspector-order','inspector-route')},**{k:'court' for k in('appeal','appeal-other')},'compensation-ss':'hurt','unfair-labour-practice':'ulp','sexual-harassment':'sex','pregnancy':'birth','limitation':'fired'}
UN={'demands-agreement','strike-lockout','union','unfair-labour-practice'}
def btn(i): return (f'<a class="go b" href="../../deadline/#{EV[i]}">นับวันหมดสิทธิ</a>' if i in EV else '')+('<a class="go b" href="../../union/">ขั้นตอนยื่นข้อเรียกร้องและแบบหนังสือ</a>' if i in UN else '')
