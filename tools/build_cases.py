"""สร้างหน้าแยกรายเรื่อง case/<slug>/ สารบัญรายปี และ case/pick.json (เรื่องสำหรับ "ลองเดาก่อน") เรียกจาก build_topics.py"""
import re,os,json,shutil,math
KS={'ฎ':'sc','ร':'spc-r','วร':'spc-wr'}
PAL=['#FFC21A','#72C7FF','#4FDDA0','#FF8FB1','#FFA24D','#B9A5FF','#FFE07A']
HD='<div class="hd"><div class="w"><a href="https://www.thanaiphorn.com/">สำนักงานทนายความพรนารายณ์และเพื่อน</a><a href="{r}">ค้นหา</a><a href="{r}case/">ฎีกาตามปี</a><a href="{r}topic/">ตามประเด็น</a><a href="{r}calc/">คำนวณเงิน</a></div></div>'
CALL='<div class="call"><div class="w"><div><h2>เรื่องของท่านคล้ายคดีนี้ไหม</h2><p>ศาลตัดสินตามข้อเท็จจริงของแต่ละคดี เล่าเรื่องของท่านให้สำนักงานฟังได้ 09.30–17.30 น.</p></div><a class="go red" href="tel:0813424263">โทร 081-3424263</a></div></div>'
hd=lambda r:HD.replace('{r}',r)
slug=lambda c:KS[c['kind']]+'-'+c['number'].replace('/','-')
def short(c): return {'ฎ':'ฎีกาที่ ','ร':'คำพิพากษาศาลอุทธรณ์คดีชำนัญพิเศษที่ ร ','วร':'คำวินิจฉัยศาลอุทธรณ์คดีชำนัญพิเศษที่ วร '}[c['kind']]+c['number']
def tiny(c): return {'ฎ':'ฎีกา ','ร':'อุทธรณ์ ร ','วร':'อุทธรณ์ วร '}[c['kind']]+c['number']
def cut(s,n):
    s=re.sub(r'\s+',' ',s or '').strip()
    if len(s)<=n: return s
    k=s.rfind(' ',int(n*.6),n); return s[:k if k>0 else n].rstrip()+'…'
def build(C,items,page,e,name,yr,T,B,ORG,GC,POP):
    shutil.rmtree('case',ignore_errors=True); os.makedirs('case')
    TP={t['id']:t for t in items}; by={}
    first=lambda c:next((TP[i] for i in c.get('issues') or [] if i in TP),None)
    col=lambda c:GC[first(c)['g']] if first(c) else PAL[0]
    tn=lambda c:T(first(c)) if first(c) else 'คดีแรงงาน'
    for c in C:
        t=first(c); by.setdefault(t['id'] if t else '',[]).append(c)
    for v in by.values(): v.sort(key=lambda c:(-yr(c),c['number']))
    pos={c['id']:n for v in by.values() for n,c in enumerate(v)}
    assert len({slug(c) for c in C})==len(C)
    li=lambda c,p,n=120,tg=1:f'<li style="--c:{col(c)}" data-g="{e(first(c)["g"]) if first(c) else ""}"><a href="{p}{slug(c)}/"><span class="no">{e(tiny(c))}</span><span>{f'<span class="tag">{e(tn(c))}</span><br>' if tg else ""}{e(cut(c["facts"] or c["holding"],n))}</span></a></li>'
    U=[]
    for c in C:
        iss=[TP[i] for i in c.get('issues') or [] if i in TP]
        s=slug(c); nm=name(c); sh=short(c); tt=tn(c); y=yr(c)
        title=f'{sh} {tt}'; desc=cut(c['holding'] or c['facts'],155)
        f=c.get('full') or ''; f='../../'+f if f.startswith('pdf/') else f
        lab={'scdeka':'อ่านคำพิพากษาฉบับเต็ม','short':'อ่านย่อคำพิพากษา','official':'อ่านย่อข้อกฎหมายของศาล','kssr':'เปิดเอกสารของกรมสวัสดิการและคุ้มครองแรงงาน'}.get(c.get('fullKind'),'อ่านคำพิพากษาฉบับเต็ม')
        v=by[iss[0]['id'] if iss else '']; k=pos[c['id']]; seq=[v[(k+i)%len(v)] for i in range(1,min(6,len(v)))]
        nx=seq[0] if seq else C[0]
        r=(c.get('result') or '').strip()
        res=f'<span class="stamp">{e(r)}</span>' if r and len(r)<=44 else (f'<p class="res"><b>ผลคดี</b> {e(r)}</p>' if r else '')
        body=f'''{hd('../../')}
<header style="--c:{col(c)}"><div class="w"><a href="../{y}/">ปี {y}</a><h1>{e(nm)}</h1><p>{e(tt)}</p></div></header>
<main style="--c:{col(c)}"><div class="w">
{f'<section class="q"><h2>เกิดอะไรขึ้น</h2><p>{e(c["facts"])}</p></section>' if c['facts'] else ''}
<section class="court"><h2>ศาลว่าอย่างไร</h2><p>{e(c['holding'])}</p>{res}</section>
<section class="ref">{f'<p><b>กฎหมายที่เกี่ยวข้อง</b> {e(c["laws"])}</p>' if c.get('laws') else ''}{'<p><b>อ่านคดีอื่นในประเด็น</b> '+' · '.join(f'<a href="../../topic/{t["id"]}/">{e(T(t))}</a>' for t in iss)+'</p>' if iss else ''}{f'<p class="warn"><b>ข้อควรระวัง</b> {e(c["note"])}</p>' if c.get('note') else ''}{f'<p><a class="go s" href="{e(f)}" target="_blank" rel="noopener">{lab}</a></p>' if f else ''}<p class="m">ที่มา: {e(c['source'])} หน้านี้เป็นสรุปโดยสำนักงาน ไม่ใช่คำพิพากษาฉบับเต็ม ก่อนใช้อ้างอิงในคดีควรตรวจกับฉบับเต็ม</p><p class="sh"></p></section>
<a class="next" href="../{slug(nx)}/"><h2>เรื่องต่อไป</h2><span class="no">{e(short(nx))}</span><p>{e(cut(nx['facts'] or nx['holding'],210))}</p><span class="go">อ่านคดีนี้</span></a>
{f'<h2 class="s">ยังมีอีกในประเด็นนี้</h2><ul class="l">'+''.join(li(x,'../',150,0) for x in seq[1:])+'</ul>' if len(seq)>1 else ''}
<p style="margin-top:26px"><button type="button" class="go" data-rnd="../">สุ่มเรื่องอื่นมาอ่าน</button></p>
</div>{CALL}</main><script src="../../share.js" defer></script><script src="../../read.js" defer></script>'''
        u=f'case/{s}'
        page(u,title+' | คลังคำพิพากษาคดีแรงงาน',desc,body,{"@context":"https://schema.org","@graph":[{"@type":"WebPage","name":title,"description":desc,"inLanguage":"th","url":B+u+'/',"publisher":ORG},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"คลังคำพิพากษาคดีแรงงาน","item":B},{"@type":"ListItem","position":2,"name":f"ปี {y}","item":f"{B}case/{y}/"},{"@type":"ListItem","position":3,"name":sh}]}]},css='../../page.css')
        U.append(u+'/')
    # เรื่องสำหรับลองเดาก่อน
    pk=[]
    for t in POP:
        q=[c for c in by.get(t,[]) if yr(c)>=2551 and 130<=len(c['facts'])<=430 and 60<=len(c['holding'])<=480 and len(c.get('result') or '')<=110 and not re.match('หนังสือ|ไม่รับ|ศาลฎีกาไม่รับ|อุทธรณ์|ยกอุทธรณ์',c.get('result') or '') and 'ไม่รับวินิจฉัย' not in c['holding']]
        pk+=[{'s':slug(c),'n':short(c),'t':tn(c),'c':col(c),'f':c['facts'],'h':c['holding'],'r':c.get('result') or ''} for c in q[:14]]
    json.dump(pk,open('case/pick.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
    ys=sorted({yr(c) for c in C},reverse=True); Y=[]; yc={y:PAL[i%len(PAL)] for i,y in enumerate(ys)}; ct={y:sum(yr(c)==y for c in C) for y in ys}
    yn=lambda p:'<p class="y">'+' '.join(f'<a style="--c:{yc[y]}" href="{p}{y}/">{y}</a>' for y in ys)+'</p>'
    for i,y in enumerate(ys):
        v=sorted((c for c in C if yr(c)==y),key=lambda c:(c['kind'],int(re.match(r'\d+',c['number'])[0])))
        gs=[g for g in GC if any(first(c) and first(c)['g']==g for c in v)]
        ch=f'<div class="chips" role="group" aria-label="เลือกหมวด"><button type="button" aria-pressed="true" data-f="" style="--c:#E6EBF5">ทั้งหมด {len(v)}</button>'+''.join(f'<button type="button" aria-pressed="false" data-f="{e(g)}" style="--c:{GC[g]}">{e(g)} {sum(1 for c in v if first(c) and first(c)["g"]==g)}</button>' for g in gs)+'</div>' if len(v)>12 else ''
        body=f'{hd("../../")}<header style="--c:{yc[y]}"><div class="w"><a href="../">ทุกปี</a><h1>ฎีกาแรงงาน ปี {y}</h1><p>{len(v)} คดีที่ศาลตัดสินแล้ว เลือกหมวดที่ตรงกับเรื่องของท่าน แล้วกดอ่านได้เลย</p></div></header><main><div class="w">{ch}<ul class="l" id="ls">'+''.join(li(c,'../') for c in v)+f'</ul><h2 class="s">หยิบปีอื่นมาอ่าน</h2>{yn("../")}</div>{CALL}</main><script src="../../read.js" defer></script>'
        page(f'case/{y}',f'ฎีกาแรงงาน ปี {y} สรุป {len(v)} เรื่อง | คลังคำพิพากษาคดีแรงงาน',f'รวมคำพิพากษาศาลฎีกาและศาลอุทธรณ์คดีชำนัญพิเศษ คดีแรงงาน ปี {y} จำนวน {len(v)} เรื่อง พร้อมสรุปหลักกฎหมายและลิงก์เอกสารอ้างอิง',body,{"@context":"https://schema.org","@type":"CollectionPage","name":f"คำพิพากษาคดีแรงงาน ปี {y}","inLanguage":"th","url":f"{B}case/{y}/","publisher":ORG},css='../../page.css'); Y.append(f'case/{y}/')
    mx=math.sqrt(max(ct.values())); sp=lambda n,a,b:round(a+(b-a)*math.sqrt(n)/mx)
    shelf='<ul class="shelf">'+''.join(f'<li><a class="sp" href="{y}/" style="--c:{yc[y]};--w:{sp(ct[y],50,118)}px;--h:{sp(ct[y],176,300)}px" aria-label="ปี {y} มี {ct[y]} คดี"><b>{y}</b><span>{ct[y]}<br>คดี</span></a></li>' for y in ys)+'</ul>'
    pop='<ul class="t">'+''.join(f'<li><a style="--c:{GC[TP[t]["g"]]}" href="../topic/{t}/">{e(T(TP[t]))}<small>{len(TP[t]["c"])} คดี</small></a></li>' for t in POP if t in TP)+'</ul>'
    body=f'''{hd('../')}<header><div class="w"><h1><span>ฎีกาแรงงาน</span> <span>หยิบปีไหนมาอ่านก็ได้</span></h1><p>{len(C):,} คดีที่ศาลตัดสินแล้ว สรุปให้อ่านจบในหนึ่งนาที เล่มยิ่งหนา ปีนั้นยิ่งมีคดีมาก</p></div></header>
<main><div class="w">{shelf}</div>
<section class="guess" id="guess" hidden><div class="w"><h2>ลองเดาก่อน ศาลตัดสินอย่างไร</h2><p class="t" id="gf"></p><div class="an" id="ga" hidden></div><div><button type="button" class="go" id="gs">เฉลย ศาลว่าอย่างไร</button><button type="button" class="go s" id="gn">ขอเรื่องอื่น</button></div></div></section>
<div class="w"><h2 class="s">เลือกจากเรื่องที่เจออยู่</h2><p class="lead">ประเด็นที่ลูกจ้างและนายจ้างขึ้นศาลกันบ่อย</p>{pop}<p><a href="../topic/">ดูทุกประเด็น</a></p></div>{CALL}</main><script src="../read.js" defer></script>'''
    page('case','รวมฎีกาแรงงานเรียงตามปี | คลังคำพิพากษาคดีแรงงาน',f'รวมฎีกาแรงงานและคำพิพากษาศาลอุทธรณ์คดีชำนัญพิเศษ {len(C):,} เรื่อง เรียงตามปี พ.ศ. {min(ys)}–{max(ys)} อ่านสรุปได้ทุกเรื่องโดยไม่ต้องสมัครสมาชิก',body,{"@context":"https://schema.org","@type":"CollectionPage","name":"รวมคำพิพากษาคดีแรงงานเรียงตามปี","inLanguage":"th","url":B+'case/',"publisher":ORG},css='../page.css')
    return ['case/']+Y+U
