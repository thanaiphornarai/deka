"""สร้างหน้าแยกตามประเด็น (topic/<id>/) และ sitemap.xml จาก index.html และ data/cases.json
รันใหม่ทุกครั้งที่เพิ่มคำพิพากษา: python3 tools/build_topics.py"""
import json,re,os,subprocess,html,datetime,shutil
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
B='https://thanaiphornarai.github.io/deka/'
src=open('index.html',encoding='utf8').read()
i=src.index('var TAX = ['); j=src.index('\n];',i)+3
TAX=json.loads(subprocess.run(['node','-e',src[i:j]+';console.log(JSON.stringify(TAX))'],capture_output=True,text=True,check=True).stdout)
D=json.load(open('data/cases.json',encoding='utf8')); C=D['cases']
# เรื่องที่สำนักงานให้เอาออก (ใช้กฎหมายที่ยกเลิกแล้ว) ห้ามเพิ่มกลับ
OUT={'3477/2525','525/2534','4187-4188/2529','4888-4889/2536'}; assert not [c for c in C if c['number'] in OUT and c['court']=='sc'],'มีเรื่องที่ให้เอาออกแล้วกลับเข้ามา'
# ต่อเลขรุ่นท้ายไฟล์ตกแต่งและสคริปต์ เบราว์เซอร์จะได้ไม่ใช้ไฟล์เก่าที่จำไว้คู่กับหน้าใหม่
import hashlib
SRC={'page.css':'tools/page.css','calc.css':'calc/calc.css','calc.js':'calc/calc.js','read.js':'read.js','share.js':'share.js'}
VER={k:hashlib.sha256(open(p,'rb').read()).hexdigest()[:8] for k,p in SRC.items()}
def ver(h): return re.sub(r'((?:href|src)="(?:\.\./)*)(page\.css|calc\.css|calc\.js|read\.js|share\.js)"',lambda m:f'{m[1]}{m[2]}?v={VER[m[2]]}"',h)
COURT={'sc':'คำพิพากษาศาลฎีกาที่','spc':'คำพิพากษาศาลอุทธรณ์คดีชำนัญพิเศษที่'}
e=lambda s:html.escape(s or '',quote=True)
T=lambda t:H.get(t['id'],t['t'])
yr=lambda c:int((re.findall(r'/(\d{4})',c['number']) or ['0'])[-1])
def name(c):
    p='คำวินิจฉัยประธานศาลอุทธรณ์คดีชำนัญพิเศษที่' if c.get('kind')=='วร' else COURT.get(c['court'],'คำพิพากษาที่')
    k=c['kind']+' ' if c['court']=='spc' and c.get('kind') in('ร','วร') else ''
    return f"{p} {k}{c['number']}"+(' (ประชุมใหญ่)' if c.get('plenary') else '')
# ชื่อหน้าที่ใช้คำแบบที่คนทั่วไปค้น (ประเด็นที่ไม่อยู่ในรายการใช้ชื่อเดิมในคลัง)
H={'leave-holiday':'วันหยุด พักร้อน ลาป่วย ได้กี่วัน ได้เงินเท่าไร','pregnancy':'ท้องแล้วถูกเลิกจ้าง และสิทธิลาคลอด 120 วัน','sexual-harassment':'ถูกคุกคามทางเพศในที่ทำงาน ทำอะไรได้บ้าง','platform-rider':'ไรเดอร์และคนขับรถรับเที่ยว เป็นลูกจ้างหรือไม่','covid':'คดีช่วงโควิด อะไรจบแล้ว อะไรยังใช้ได้','unfair-dismissal':'เลิกจ้างไม่เป็นธรรม ศาลดูเหตุอันสมควรอย่างไร','rd-resign':'ถูกบีบให้ลาออก ข่มขู่ให้เซ็นใบลาออก หรือขอถอนใบลาออก','notice':'สินจ้างแทนการบอกกล่าวล่วงหน้า (ค่าตกใจ)','wd-unpaid':'นายจ้างไม่จ่ายค่าจ้าง ค้างจ่ายค่าจ้าง','overtime':'ค่าล่วงเวลา (โอที) และค่าทำงานในวันหยุด','warning':'หนังสือเตือนลูกจ้าง ต้องมีอะไรจึงใช้ได้','transfer-job':'นายจ้างสั่งย้ายงาน ย้ายสถานที่ทำงาน','sev-abandon':'ขาดงาน 3 วัน ละทิ้งหน้าที่ ไม่ได้ค่าชดเชยหรือไม่','sev-other':'นายจ้างไม่ระบุเหตุในหนังสือเลิกจ้าง และหลักทั่วไปตามมาตรา 119','unfair-labour-practice':'การกระทำอันไม่เป็นธรรม ถูกกลั่นแกล้งเพราะสหภาพแรงงาน','retirement':'เกษียณอายุ ได้ค่าชดเชยหรือไม่','temporary-closure':'หยุดกิจการชั่วคราว จ่ายร้อยละ 75 และการปิดกิจการ','resign-or-dismiss':'การกระทำใดเป็นการเลิกจ้าง','ud-economic':'เลิกจ้างเพราะขาดทุน หรือลดคน','sev-dishonest':'เลิกจ้างเพราะทุจริตต่อหน้าที่ หรือทำผิดอาญาต่อนายจ้าง','sev-rules-serious':'ฝ่าฝืนข้อบังคับกรณีร้ายแรง เลิกจ้างได้โดยไม่ต้องเตือน','inspector-order':'ฟ้องเพิกถอนคำสั่งพนักงานตรวจแรงงาน ภายใน 30 วัน','fixed-term':'สัญญาจ้างมีกำหนดระยะเวลา และการทดลองงาน','non-compete':'ห้ามทำงานกับคู่แข่ง และความลับทางการค้า','bonus-welfare':'โบนัส ลูกจ้างเรียกร้องได้เมื่อใด'}
POP=['unfair-dismissal','rd-resign','notice','wd-unpaid','overtime','leave-holiday','pregnancy','sexual-harassment','platform-rider','warning','transfer-job','sev-abandon','sev-dishonest','ud-economic','fixed-term','retirement','temporary-closure','bonus-welfare','unfair-labour-practice']
CSS=''':root{color-scheme:only light}*{box-sizing:border-box}body{margin:0;background:#F4F7FB;color:#24364B;font:17px/1.75 "IBM Plex Sans Thai Looped",Tahoma,sans-serif}a{color:#0B5CB5}.w{max-width:860px;margin:0 auto;padding:0 18px}header{background:#0B3A6E;color:#fff;padding:22px 0 26px;border-bottom:4px solid #F5B301}header a{color:#FFE08A}header h1{font-size:29px;line-height:1.45;margin:12px 0 6px}header p{margin:0}.box{background:#fff;border:1px solid #D7E3F0;border-radius:12px;padding:16px 20px;margin:18px 0}.box h2{font-size:18px;line-height:1.55;margin:0 0 6px;color:#0B3A6E}.box p{margin:6px 0}.r{color:#8A2A0B;font-weight:600}.m{color:#5A6B7E;font-size:15px}h2.s{font-size:22px;color:#0B3A6E;margin:30px 0 4px}.go{display:inline-block;background:#B8330F;color:#fff;text-decoration:none;font-weight:600;padding:10px 20px;border-radius:24px;margin:6px 8px 6px 0}.go.b{background:#0B5CB5}ul.t{list-style:none;padding:0;margin:8px 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:4px 18px}footer{background:#0B3A6E;color:#fff;margin-top:34px;padding:22px 0}footer a{color:#FFE08A}@media(max-width:600px){header h1{font-size:24px}}ul.l{padding-left:20px}ul.l li{margin:8px 0}.y a{display:inline-block;padding:4px 12px;margin:3px;background:#fff;border:1px solid #D7E3F0;border-radius:18px;text-decoration:none}.go.s{border:0;font:inherit;font-weight:600;cursor:pointer;padding:7px 18px}'''
def page(path,title,desc,body,ld,css=None):
    os.makedirs(path,exist_ok=True)
    u=B+path+'/'
    open(path+'/index.html','w',encoding='utf8').write(ver(f'''<!doctype html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{u}">
<meta property="og:type" content="article">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{B}img/share.jpg">
<meta property="og:locale" content="th_TH">
<meta name="color-scheme" content="light">
{'' if css else ''}<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai+Looped:wght@400;600;700{'&family=Anuphan:wght@500;600;700' if css else ''}&display=swap">
{f'<link rel="stylesheet" href="{css}">' if css else '<style>'+CSS+'</style>'}
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace('</','<\\/')}</script>
</head>
<body>
{body}
<footer><div class="w"><p><b>สำนักงานทนายความและที่ปรึกษากฎหมายพรนารายณ์และเพื่อน</b><br>75 หมู่ 2 สองคอนเหนือ ซอย 10 ถนนอดิเรกสาร ตำบลสองคอน อำเภอแก่งคอย จังหวัดสระบุรี 18110<br>โทร <a href="tel:0813424263">081-3424263</a> (09.30–17.30 น.) อีเมล <a href="mailto:pornnarai2516@gmail.com">pornnarai2516@gmail.com</a><br><a href="https://www.thanaiphorn.com/">www.thanaiphorn.com</a></p></div></footer>
</body>
</html>
'''))
shutil.rmtree('topic',ignore_errors=True)
import sys; sys.path.insert(0,'tools'); import build_cases as K, guides, kit_pages as KP
shutil.copy('tools/page.css','page.css')
GC={g['g']:K.PAL[i%len(K.PAL)] for i,g in enumerate(TAX)}
items=[]
for g in TAX:
    for t in g['items']:
        t['g']=g['g']; t['c']=[c for c in C if t['id'] in (c.get('issues') or [])]
        if len(t['c'])>=5: items.append(t)
ORG={"@type":"LegalService","name":"สำนักงานทนายความและที่ปรึกษากฎหมายพรนารายณ์และเพื่อน","url":"https://www.thanaiphorn.com/","telephone":"+66813424263"}
W='https://www.thanaiphorn.com/'
ART=[(W+'content.php?type=2&amp;id=953','ฟ้องศาลแรงงานภาค 1 สระบุรี ต้องเตรียมอะไร'),(W+'content.php?type=2&amp;id=948','ถูกให้เซ็นใบลาออก ยังมีสิทธิอะไร'),(W+'content.php?type=4&amp;id=951','กองทุนสงเคราะห์ลูกจ้าง เริ่มหักเงิน 1 มกราคม 2570'),(W+'content.php?type=4&amp;id=952','บำนาญประกันสังคมสูตรใหม่ (CARE)'),(W+'content.php?type=4&amp;id=950','เพดานค่าจ้างประกันสังคม 17,500 บาท'),(W+'content.php?type=4&amp;id=949','ค่าจ้างขั้นต่ำที่ใช้อยู่ปัจจุบัน'),(W+'service.php','บริการของสำนักงาน')]
ARTS='<h2 class="s">บทความจากสำนักงานทนายความพรนารายณ์และเพื่อน</h2><ul class="t">'+''.join(f'<li><a href="{u}">{x}</a></li>' for u,x in ART)+'</ul>'
def find(n): return next((c for c in C if c['number']==n),None)
def nav(x): return '<ul class="t">'+''.join(f'<li><a style="--c:{GC[k["g"]]}" href="../{k["id"]}/">{e(T(k))}</a></li>' for k in x)+'</ul>'
for t in items:
    n=len(t['c']); h=T(t)
    top=sorted(t['c'],key=lambda c:(t['id'] in guides.G and c['issues'][0]!=t['id'],not c.get('plenary'),-yr(c)))[:25]
    title=f'{h} | สรุปคำพิพากษาคดีแรงงาน'
    desc=f'{t["q"]} สรุปแนวคำพิพากษา {n} เรื่อง พร้อมเลขคดีและข้อกฎหมาย {t["law"]}'
    L=''.join(f'''<article class="box"><h2><a href="../../case/{K.slug(c)}/">{e(name(c))}</a></h2><p>{e(c['holding'])}</p>{f'<p class="r">ผล: {e(c["result"])}</p>' if c.get('result') else ''}<p class="m">{e(c['laws'])}{f' · <a href="{e(re.sub("^pdf/","../../pdf/",c.get("full") or c.get("url")))}" target="_blank" rel="noopener">เปิดเอกสารอ้างอิง</a>' if (c.get('full') or c.get('url')) else ''}</p></article>''' for c in top)
    same=[k for k in items if k['g']==t['g'] and k is not t]
    body=f'''{K.hd('../../')}<header style="--c:{GC[t['g']]}"><div class="w"><a href="../">ทุกประเด็น</a><h1>{e(h)}</h1><p>{e(t['q'])}</p></div></header>
<main style="--c:{GC[t['g']]}"><div class="w">
{guides.html(t['id'],find,K.slug,K.tiny,e)}
<div class="box"><p><b>กฎหมายที่เกี่ยวข้อง</b> {e(t['law'])}</p><p><b>คำพิพากษาในประเด็นนี้</b> {n} เรื่อง{f' ฉบับสรุป 25 เรื่องแรกเรียงจากคำพิพากษาประชุมใหญ่และเรื่องล่าสุด ส่วนที่เหลือเปิดอ่านได้จากรายการท้ายหน้า' if n>25 else ''}</p><p><a class="go b" href="../../#{t['id']}">ดูทั้งหมดและค้นต่อในคลัง</a><a class="go b" href="../../calc/">คำนวณค่าชดเชยและค่าล่วงเวลา</a>{KP.btn(t['id'])}</p></div>
<h2 class="s">สรุปคำพิพากษา</h2>
{L}
{'<h2 class="s">เรื่องอื่นในประเด็นนี้</h2><ul class="l">'+''.join(f'<li><a href="../../case/{K.slug(c)}/"><span class="no">{e(K.tiny(c))}</span><span>{e(K.cut(c["facts"] or c["holding"],120))}</span></a></li>' for c in sorted((c for c in t['c'] if c not in top),key=lambda c:-yr(c)))+'</ul>' if n>25 else ''}

{f'<h2 class="s">ประเด็นอื่นในหมวด {e(t["g"])}</h2>'+nav(same) if same else ''}
{ARTS}
<p><a href="../">ดูทุกประเด็น</a></p>
</div>{K.CALL}</main>'''
    page('topic/'+t['id'],title,desc,body,{"@context":"https://schema.org","@type":"CollectionPage","name":title,"description":desc,"inLanguage":"th","url":B+'topic/'+t['id']+'/',"publisher":ORG},css='../../page.css')
gs=[]
for g in TAX:
    k=[t for t in items if t['g']==g['g']]
    if k: gs.append(f'<h2 class="s">{e(g["g"])}</h2><ul class="t">'+''.join(f'<li><a style="--c:{GC[g["g"]]}" href="{t["id"]}/">{e(T(t))}<small>{len(t["c"])} คดี</small></a></li>' for t in k)+'</ul>')
page('topic','รวมประเด็นคดีแรงงาน เลิกจ้าง ค่าชดเชย ค่าจ้าง สหภาพแรงงาน | คลังคำพิพากษาคดีแรงงาน',f'สารบัญคำพิพากษาคดีแรงงาน {len(C):,} เรื่อง แยกตามประเด็น {len(items)} ประเด็น เช่น เลิกจ้างไม่เป็นธรรม ค่าชดเชย ค่าล่วงเวลา ย้ายงาน และสหภาพแรงงาน',K.hd('../')+'<header style="--c:var(--sky)"><div class="w"><h1>เจอปัญหาแบบไหน เลือกอ่านตามเรื่อง</h1><p>รวมประเด็นคดีแรงงานที่ขึ้นศาล พร้อมคำตอบว่าศาลเคยตัดสินไว้อย่างไร</p></div></header><main><div class="w">'+''.join(gs)+ARTS+'</div>'+K.CALL+'</main>',{"@context":"https://schema.org","@type":"CollectionPage","name":"รวมประเด็นคดีแรงงาน","inLanguage":"th","url":B+'topic/',"publisher":ORG},css='../page.css')
page('calc','คำนวณค่าชดเชยเลิกจ้าง โอที และบำนาญประกันสังคมสูตร CARE | ทนายความคดีแรงงาน','คำนวณค่าชดเชยเลิกจ้างตามมาตรา 118 ค่าบอกกล่าวล่วงหน้า ค่าล่วงเวลา และบำนาญชราภาพประกันสังคมสูตร CARE เทียบสูตรเดิม ใช้ฟรี ไม่ต้องสมัคร',open('tools/calc_body.html',encoding='utf8').read(),{"@context":"https://schema.org","@type":"WebApplication","name":"คำนวณค่าชดเชยเลิกจ้าง โอที และบำนาญประกันสังคม","applicationCategory":"FinanceApplication","operatingSystem":"Any","inLanguage":"th","url":B+'calc/',"offers":{"@type":"Offer","price":"0","priceCurrency":"THB"},"publisher":ORG},css='calc.css')
# ลิงก์ในหน้าแรก (Google ตามไปได้โดยไม่ต้องรันสคริปต์)
a,b='<!--topics-->','<!--/topics-->'
blk=a+'<section class="topiclinks" aria-label="อ่านตามประเด็น"><div class="wrap"><h2>เลือกอ่านจากเรื่องที่เจออยู่</h2><ul>'+''.join(f'<li><a style="--c:{GC[t["g"]]}" href="topic/{t["id"]}/">{e(T(t))}</a></li>' for t in sorted((x for x in items if x['id'] in POP),key=lambda x:POP.index(x['id'])))+f'</ul><p><a href="topic/"><b>ดูครบ {len(items)} ประเด็น</b></a> &nbsp; <a href="case/"><b>เลือกตามปีที่ตัดสิน</b></a> &nbsp; <a href="calc/"><b>คำนวณค่าชดเชย โอที และบำนาญ</b></a></p></div></section>'+b
if a in src: src=src[:src.index(a)]+blk+src[src.index(b)+len(b):]
else:
    k='<section class="ask" aria-label="ติดต่อสำนักงาน">'; assert src.count(k)==1
    src=src.replace(k,blk+'\n\n'+k).replace('</style>','.topiclinks{padding:26px 0;font-size:15.5px;line-height:2.1}.topiclinks h2{font-size:21px;margin:0 0 6px}.topiclinks p{margin:0}\n</style>',1)
if 'rel="canonical"' not in src: src=src.replace('<title>',f'<link rel="canonical" href="{B}">\n<title>',1)
open('index.html','w',encoding='utf8').write(src)
d=datetime.date.today().isoformat()
CU=K.build(C,items,page,e,name,yr,T,B,ORG,GC,POP)
KP.build(B,ORG,e)
U=['','calc/','deadline/','union/','forms/','topic/']+['topic/'+t['id']+'/' for t in items]+CU
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{B}{u}</loc><lastmod>{d}</lastmod></url>\n' for u in U)+'</urlset>\n')
open('sitemap-topics.txt','w').write('\n'.join(B+u for u in U)+'\n')
print(len(items),'topics',len(U),'urls')
