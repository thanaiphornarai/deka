"""สร้างหน้าแยกรายเรื่อง case/<slug>/ และสารบัญรายปี เรียกจาก build_topics.py (ใช้ตัวแปรร่วมกัน)"""
import re,os,html,json,shutil
KS={'ฎ':'sc','ร':'spc-r','วร':'spc-wr'}
slug=lambda c:KS[c['kind']]+'-'+c['number'].replace('/','-')
def short(c): return {'ฎ':'ฎีกาที่ ','ร':'คำพิพากษาศาลอุทธรณ์คดีชำนัญพิเศษที่ ร ','วร':'คำวินิจฉัยศาลอุทธรณ์คดีชำนัญพิเศษที่ วร '}[c['kind']]+c['number']
def cut(s,n):
    s=re.sub(r'\s+',' ',s or '').strip()
    if len(s)<=n: return s
    k=s.rfind(' ',int(n*.6),n); return s[:k if k>0 else n].rstrip()+'…'
def build(C,items,page,e,name,yr,T,B,ORG,CSS):
    shutil.rmtree('case',ignore_errors=True); os.makedirs('case')
    TP={t['id']:t for t in items}; by={}
    for c in C:
        for i in c.get('issues') or []: by.setdefault(i,[]).append(c)
    for v in by.values(): v.sort(key=lambda c:(-yr(c),c['number']))
    pos={i:{c['id']:n for n,c in enumerate(v)} for i,v in by.items()}
    assert len({slug(c) for c in C})==len(C)
    U=[]
    for c in C:
        iss=[TP[i] for i in c.get('issues') or [] if i in TP]
        s=slug(c); nm=name(c); sh=short(c)
        tt=T(iss[0]) if iss else 'คดีแรงงาน'
        title=f'{sh} {tt}'
        desc=cut(c['holding'] or c['facts'],155)
        f=c.get('full') or ''; f='../../'+f if f.startswith('pdf/') else f
        lab={'scdeka':'อ่านคำพิพากษาฉบับเต็ม','short':'อ่านย่อคำพิพากษา','official':'อ่านย่อข้อกฎหมายของศาล','kssr':'เปิดเอกสารของกรมสวัสดิการและคุ้มครองแรงงาน'}.get(c.get('fullKind'),'อ่านคำพิพากษาฉบับเต็ม')
        near=[]
        for t in iss[:2]:
            v=by[t['id']]; k=pos[t['id']][c['id']]
            for x in v[max(0,k-3):k]+v[k+1:k+4]:
                if x is not c and x not in near: near.append(x)
        near=near[:8]
        P=lambda h,x:f'<div class="box"><h2>{h}</h2><p>{e(x)}</p></div>' if x else ''
        y=yr(c)
        body=f'''<header><div class="w"><a href="../../">คลังคำพิพากษาคดีแรงงาน</a> › <a href="../{y}/">ปี {y}</a><h1>{e(nm)}</h1><p>{e(tt)}</p></div></header>
<main class="w">
{P('หลักกฎหมายที่ศาลวินิจฉัย',c['holding'])}
{P('ข้อเท็จจริงโดยย่อ',c['facts'])}
<div class="box">{f'<p class="r">ผลคดี: {e(c["result"])}</p>' if c.get('result') else ''}{f'<p><b>กฎหมายที่เกี่ยวข้อง</b> {e(c["laws"])}</p>' if c.get('laws') else ''}{'<p><b>ประเด็น</b> '+' · '.join(f'<a href="../../topic/{t["id"]}/">{e(T(t))}</a>' for t in iss)+'</p>' if iss else ''}{f'<p><b>ข้อควรระวัง</b> {e(c["note"])}</p>' if c.get('note') else ''}<p class="m">ที่มา: {e(c['source'])} หน้านี้เป็นสรุปโดยสำนักงาน ไม่ใช่คำพิพากษาฉบับเต็ม ก่อนใช้อ้างอิงในคดีควรตรวจกับฉบับเต็ม</p>{f'<p><a class="go b" href="{e(f)}" target="_blank" rel="noopener">{lab}</a></p>' if f else ''}</div>
<div class="box"><h2>ส่งต่อเรื่องนี้</h2><p class="sh"></p></div>
<div class="box"><h2>เรื่องของท่านคล้ายคดีนี้หรือไม่</h2><p>คำพิพากษาตัดสินตามข้อเท็จจริงของแต่ละคดี ผลของเรื่องอื่นอาจต่างออกไป</p><p><a class="go" href="tel:0813424263">โทร 081-3424263</a><a class="go b" href="../../calc/">คำนวณค่าชดเชยและค่าล่วงเวลา</a><a class="go b" href="https://www.thanaiphorn.com/">เว็บไซต์สำนักงาน</a></p></div>
{'<h2 class="s">คำพิพากษาเรื่องใกล้เคียง</h2><ul class="l">'+''.join(f'<li><a href="../{slug(x)}/">{e(short(x))}</a> <span class="m">{e(cut(x["holding"],110))}</span></li>' for x in near)+'</ul>' if near else ''}
</main><script src="../../share.js" defer></script>'''
        u=f'case/{s}'
        page(u,title+' | คลังคำพิพากษาคดีแรงงาน',desc,body,{"@context":"https://schema.org","@graph":[{"@type":"WebPage","name":title,"description":desc,"inLanguage":"th","url":B+u+'/',"publisher":ORG},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"คลังคำพิพากษาคดีแรงงาน","item":B},{"@type":"ListItem","position":2,"name":f"ปี {y}","item":f"{B}case/{y}/"},{"@type":"ListItem","position":3,"name":sh}]}]},css='../../page.css')
        U.append(u+'/')
    ys=sorted({yr(c) for c in C},reverse=True); Y=[]
    yn=lambda p:'<p class="y">'+' '.join(f'<a href="{p}{y}/">{y}</a>' for y in ys)+'</p>'
    for y in ys:
        v=sorted((c for c in C if yr(c)==y),key=lambda c:(c['kind'],int(re.match(r'\d+',c['number'])[0])))
        body=f'<header><div class="w"><a href="../../">คลังคำพิพากษาคดีแรงงาน</a> › <a href="../">เรียงตามปี</a><h1>คำพิพากษาคดีแรงงาน ปี {y}</h1><p>{len(v)} เรื่อง พร้อมสรุปหลักกฎหมาย</p></div></header><main class="w"><ul class="l">'+''.join(f'<li><a href="../{slug(c)}/">{e(short(c))}</a> <span class="m">{e(cut(c["holding"],120))}</span></li>' for c in v)+f'</ul><h2 class="s">ปีอื่น</h2>{yn("../")}</main>'
        page(f'case/{y}',f'ฎีกาแรงงาน ปี {y} สรุป {len(v)} เรื่อง | คลังคำพิพากษาคดีแรงงาน',f'รวมคำพิพากษาศาลฎีกาและศาลอุทธรณ์คดีชำนัญพิเศษ คดีแรงงาน ปี {y} จำนวน {len(v)} เรื่อง พร้อมสรุปหลักกฎหมายและลิงก์เอกสารอ้างอิง',body,{"@context":"https://schema.org","@type":"CollectionPage","name":f"คำพิพากษาคดีแรงงาน ปี {y}","inLanguage":"th","url":f"{B}case/{y}/","publisher":ORG},css='../../page.css'); Y.append(f'case/{y}/')
    page('case','รวมฎีกาแรงงานเรียงตามปี | คลังคำพิพากษาคดีแรงงาน',f'สารบัญคำพิพากษาคดีแรงงาน {len(C):,} เรื่อง เรียงตามปี พ.ศ. {min(ys)}–{max(ys)} เปิดอ่านสรุปได้ทุกเรื่องโดยไม่ต้องสมัครสมาชิก',f'<header><div class="w"><a href="../">คลังคำพิพากษาคดีแรงงาน</a><h1>รวมคำพิพากษาคดีแรงงานเรียงตามปี</h1><p>{len(C):,} เรื่อง เปิดอ่านได้ทุกเรื่อง</p></div></header><main class="w"><ul class="t">'+''.join(f'<li><a href="{y}/">ปี {y}</a> <span class="m">{sum(yr(c)==y for c in C)} เรื่อง</span></li>' for y in ys)+'</ul></main>',{"@context":"https://schema.org","@type":"CollectionPage","name":"รวมคำพิพากษาคดีแรงงานเรียงตามปี","inLanguage":"th","url":B+'case/',"publisher":ORG},css='../page.css')
    return ['case/']+Y+U
