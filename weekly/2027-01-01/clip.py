import glob,subprocess
from playwright.sync_api import sync_playwright
B='/home/claude/fb/';F=''
for fam,k in(('Anuphan','anuphan'),('Plex','ibm-plex-sans-thai-looped')):
    for s,u in(('thai','U+0E00-0E7F,U+200B-200D,U+25CC'),('latin','U+0000-00FF,U+2000-206F')):
        for w in(400,600,700):
            g=glob.glob(f'{B}f/*/package/files/{k}-{s}-{w}-normal.woff2')
            if g:F+=f"@font-face{{font-family:{fam};font-weight:{w};src:url({g[0]});unicode-range:{u}}}"
C=[('#FFE45C','เริ่มแล้ว 1 ม.ค. 2570','กองทุนสงเคราะห์<br>ลูกจ้าง','สลิปเงินเดือนมีรายการหักเพิ่ม<br>อีกหนึ่งบรรทัด','pig',5),
('#7FE7F5','หักเท่าไร','ลูกจ้าง 0.25%<br>นายจ้าง 0.25%','ค่าจ้าง 15,000 บาท<br>หัก 37.50 นายจ้างเติมให้อีก 37.50','machine',6.5),
('#C3ACFF','ใครต้องเข้า','กิจการที่มีลูกจ้าง<br>10 คนขึ้นไป','ยกเว้นนายจ้างที่จัดให้มี<br>กองทุนสำรองเลี้ยงชีพแล้ว<br>หรือจัดสงเคราะห์ตามกฎกระทรวง','',6.5),
('#FFC7A6','ได้คืนเมื่อไร','ออกจากงาน<br>รวมถึงลาออกเอง','ได้ส่วนที่เราถูกหัก<br>ส่วนที่นายจ้างสมทบ และดอกผล','box',6.5),
('#FF9BD8','อย่าสับสน','เงินก้อนนี้<br>ไม่ใช่ค่าชดเชย','ถ้าถูกเลิกจ้าง<br>และมีสิทธิได้ค่าชดเชย<br>ต้องได้ทั้งสองส่วน','',5.5),
('#FFE45C','อ่านต่อฉบับเต็มที่','<span style="font-size:112px">thanaiphorn.com</span>','สำนักงานทนายความ<br>และที่ปรึกษากฎหมาย<br>พรนารายณ์และเพื่อน<br>โทร 081-3424263','',6)]
CSS=F+'*{box-sizing:border-box;margin:0}body{color:#16133A;position:relative;overflow:hidden}main{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:200px 84px;gap:44px}b{font:700 56px/1.3 Anuphan;color:#B82612}h1{font:700 122px/1.26 Anuphan;letter-spacing:-1px}p{font:400 60px/1.5 Plex}img{width:620px;align-self:center}nav{position:absolute;top:110px;left:84px;right:84px;display:flex;gap:10px}u{flex:1;height:10px;border-radius:9px;background:#16133A}'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920})
    def shot(h,f,q=94):
        open('/tmp/c.html','w',encoding='utf8').write('<meta charset=utf8>'+h);g.goto('file:///tmp/c.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(300)
        print(f,g.evaluate("[...document.querySelectorAll('h1,p,b')].map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [Math.round(q.right),Math.round(q.bottom)]})"));g.screenshot(path=f,type='jpeg',quality=q)
    for i,(c,k,h,t,im,_) in enumerate(C):
        nav=''.join(f'<u style="opacity:{1 if n<=i else .22}"></u>' for n in range(len(C)))
        shot(f'<style>{CSS}body{{width:1080px;height:1920px;background:{c}}}</style><nav>{nav}</nav><main>'+(f'<b>{k}</b>' if k else '')+f'<h1>{h}</h1>'+(f'<div style="position:relative;align-self:center;height:620px"><img src="{B}{im}.png">'+('<span style="position:absolute;left:0;width:100%;top:402px;text-align:center;font:700 84px/1 Anuphan;color:#FFE45C">0.25%</span>' if im=='machine' else '')+'</div>' if im else '')+f'<p>{t}</p></main>',f's{i}.jpg')
    g.set_viewport_size({'width':1200,'height':800})
    shot(f'<style>{CSS}body{{width:1200px;height:800px;background:#FFE45C}}main{{padding:0 0 0 70px;gap:26px}}h1{{font-size:88px}}p{{font-size:44px}}img{{position:absolute;right:30px;top:170px;width:470px}}</style><main><h1>กองทุนสงเคราะห์<br>ลูกจ้าง เริ่มแล้ว<br>1 ม.ค. 2570</h1><p>หักเท่าไร ได้คืนเมื่อไร</p></main><img src="{B}pig.png">','cover.jpg',90)
    b.close()
a=['ffmpeg','-y','-v','error'];X=.4
for i in range(len(C)):a+=['-framerate','30','-i',f's{i}.jpg']
f=''.join(f"[{i}]format=yuv420p,loop=-1:1,trim=duration={c[5]+X},setpts=PTS-STARTPTS[v{i}];" for i,c in enumerate(C));o=0;l='v0'
for i in range(1,len(C)):o+=C[i-1][5];f+=f"[{l}][v{i}]xfade=transition=slideleft:duration={X}:offset={o}[x{i}];";l=f'x{i}'
T=sum(c[5] for c in C);a+=['-filter_complex',f.rstrip(';'),'-map',f'[{l}]','-t',str(T),'-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','clip.mp4'];subprocess.run(a,check=True);print('T',T)
from PIL import Image
S=Image.new('RGB',(270*6,480+360),'white')
for i in range(6):S.paste(Image.open(f's{i}.jpg').resize((270,480)),(270*i,0))
S.paste(Image.open('cover.jpg').resize((540,360)),(0,480));S.save('/tmp/cs.png')
