# ทำคลิปแนวตั้ง 1080x1920 จาก clip.json : python3 clip.py <โฟลเดอร์> ; ผลลัพธ์ clip.mp4 และภาพปก cover.jpg
import json,sys,subprocess,os
from playwright.sync_api import sync_playwright
d=sys.argv[1]; J=json.load(open(d+'/clip.json')); S=J['scenes']
C={'blue':('#0B66C6','#FFD84D','#fff','#fff'),'white':('#fff','#C93A18','#0B4F9E','#2B3B4E'),'green':('#0B7A55','#FFE48A','#fff','#fff'),'red':('#B8330F','#FFE48A','#fff','#fff')}
def page(s,i,w,h):
    b,k,hc,pc=C[s['bg']]; z=min(w,h)/1080
    body=(f"<h1>{s['h']}</h1>" if 'h' in s else '')+(''.join(f"<div class=li><i>{n+1}</i><span>{x}</span></div>" for n,x in enumerate(s.get('l',[]))))+(f"<p>{s['p']}</p>" if 'p' in s else '')
    src=f"<footer>{s['s']}</footer>" if 's' in s else ''
    bar=''.join(f"<u style='opacity:{1 if n<=i else .28}'></u>" for n in range(len(S))) if h>w else ''
    return f"""<meta charset=utf-8><link rel=stylesheet href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Thai+Looped:wght@400;500;700&display=swap">
<style>*{{box-sizing:border-box;margin:0}}body{{width:{w}px;height:{h}px;background:{b};font-family:'IBM Plex Sans Thai Looped';zoom:1;position:relative;overflow:hidden}}
main{{position:absolute;inset:0;padding:{(230 if h>w else 60)*z:.0f}px {84*z:.0f}px;display:flex;flex-direction:column;justify-content:center;gap:{40*z:.0f}px}}
nav{{position:absolute;top:110px;left:84px;right:84px;display:flex;gap:10px}}u{{flex:1;height:8px;border-radius:9px;background:{k}}}
b{{font-size:{54*z:.0f}px;color:{k};line-height:1.4}}h1{{font-size:{(112 if h>w else 104)*z:.0f}px;line-height:1.38;color:{hc};font-weight:700;text-wrap:balance}}
p{{font-size:{64*z:.0f}px;line-height:1.55;color:{pc};text-wrap:balance}}footer{{position:absolute;left:84px;right:84px;bottom:330px;font-size:36px;line-height:1.5;color:{pc};border-top:3px solid {k};padding-top:22px}}
.li{{display:flex;gap:30px;align-items:center;font-size:61px;line-height:1.4;font-weight:700;color:{hc}}}.li i{{flex:none;width:92px;height:92px;border-radius:50%;background:{k};color:#fff;font-style:normal;display:flex;align-items:center;justify-content:center}}</style>
{'' if h>w else "<style>main{left:210px!important;right:210px!important;padding:0!important;align-items:center;text-align:center}main{gap:22px!important}main b{font-size:46px!important}h1{font-size:106px!important;line-height:1.3!important}p{font-size:46px!important}</style>"}<nav>{bar}</nav><main><b>{s['k']}</b>{body}</main>{src}"""
with sync_playwright() as p:
    exe='/usr/bin/google-chrome'; b=p.chromium.launch(**({'executable_path':exe} if os.path.exists(exe) else {}),args=['--no-sandbox'])
    for i,s in enumerate(S):
        pg=b.new_page(viewport={'width':1080,'height':1920}); pg.set_content(page(s,i,1080,1920),wait_until='networkidle'); pg.evaluate('document.fonts.ready')
        r=pg.evaluate("(()=>{const m=document.querySelector('main'),f=document.querySelector('footer');const e=m.lastElementChild.getBoundingClientRect().bottom,t=m.firstElementChild.getBoundingClientRect().top;return [document.fonts.check('50px \"IBM Plex Sans Thai Looped\"'),m.scrollWidth<=1080,t>150,e<(f?f.getBoundingClientRect().top:1700)]})()"); print(i,r)
        pg.screenshot(path=f'{d}/s{i}.jpg',type='jpeg',quality=94); pg.close()
    pg=b.new_page(viewport={'width':1200,'height':800}); pg.set_content(page(S[0],0,1200,800),wait_until='networkidle'); pg.wait_for_timeout(300); pg.screenshot(path=f'{d}/cover.jpg',type='jpeg',quality=90); b.close()
if '--stills' in sys.argv: sys.exit()
a=['ffmpeg','-y','-v','error']; F=.4
for i,s in enumerate(S): a+=['-framerate','30','-i',f'{d}/s{i}.jpg']
f=''.join(f"[{i}]format=yuv420p,loop=-1:1,trim=duration={s['t']+F},setpts=PTS-STARTPTS[v{i}];" for i,s in enumerate(S)); o=0; last='v0'
for i in range(1,len(S)):
    o+=S[i-1]['t']; f+=f"[{last}][v{i}]xfade=transition=slideleft:duration={F}:offset={o}[x{i}];"; last=f'x{i}'
T=sum(s['t'] for s in S)
a+=['-f','lavfi','-t',str(T),'-i','anullsrc=r=44100:cl=stereo','-filter_complex',f.rstrip(';'),'-map',f'[{last}]','-map',f'{len(S)}:a','-t',str(T),'-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',f'{d}/tmp.mp4']
subprocess.run(a,check=True); os.replace(f'{d}/tmp.mp4',f'{d}/clip.mp4'); print('done',T)
