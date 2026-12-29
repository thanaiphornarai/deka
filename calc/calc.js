(function(R){
var DAY=864e5,mk=function(y,m,d){return Date.UTC(y,m,d)},P=function(t){var d=new Date(t);return [d.getUTCFullYear(),d.getUTCMonth(),d.getUTCDate()]};
var last=function(y,m){return new Date(Date.UTC(y,m+1,0)).getUTCDate()};
function addY(t,n){var p=P(t),d=Math.min(p[2],last(p[0]+n,p[1]));return mk(p[0]+n,p[1],d)}
// มาตรา 118: นับวันเริ่มงานและวันสุดท้ายรวมกัน
function sev(start,end){var x=end+DAY,n=Math.round((x-start)/DAY),T=[[20,400],[10,300],[6,240],[3,180],[1,90]];for(var i=0;i<T.length;i++)if(x>=addY(start,T[i][0]))return T[i][1];return n>=120?30:0}
function len(start,end){var x=end+DAY,y=0;while(addY(start,y+1)<=x)y++;var a=addY(start,y),m=0,p=P(a),nx=function(k){var yy=p[0]+Math.floor((p[1]+k)/12),mm=(p[1]+k)%12;return mk(yy,mm,Math.min(p[2],last(yy,mm)))};while(nx(m+1)<=x)m++;return [y,m,Math.round((x-nx(m))/DAY)]}
// กำหนดจ่ายค่าจ้าง: days = วันที่จ่ายในเดือน (31 = สิ้นเดือน)
function pay(from,days,strict){var p=P(from),y=p[0],m=p[1];for(var k=0;k<4;k++){for(var i=0;i<days.length;i++){var t=mk(y,m,Math.min(days[i],last(y,m)));if(strict?t>from:t>=from)return t}m++;if(m>11){m=0;y++}}}
// มาตรา 17 วรรคสอง และ 17/1
function notice(told,end,days){var a=pay(told,days,false),b=pay(a,days,true);return b>end?{to:b,from:end+DAY,days:Math.round((b-end)/DAY)}:null}
function wage(from,to,type,w,wd){if(type=='d')return Math.round((to-from)/DAY+1)*w*wd/7;var s=0,t=from;while(t<=to){var p=P(t),e=mk(p[0],p[1],last(p[0],p[1])),z=Math.min(e,to),n=Math.round((z-t)/DAY)+1;s+=n==last(p[0],p[1])?w:Math.min(w,n*w/30);t=z+DAY}return s}
function ot(type,w,h,a,b,c){var r=type=='m'?w/(30*h):w/h;return {r:r,a:a*r*1.5,b:b*r*(type=='m'?1:2),c:c*r*3}}
// บำนาญชราภาพ: กฎกระทรวงการจ่ายประโยชน์ทดแทนในกรณีชราภาพ พ.ศ. 2569 ข้อ 3, 4, 7, 16, 17 (เดือน = ปี พ.ศ.*12 + เดือน 0-11)
function cap(t){var y=Math.floor(t/12);return y<=2568?15000:y<=2571?17500:y<=2574?20000:23000}
function care(rows,t0,g){var W={};rows.forEach(function(r){var n=r.b-r.a;for(var t=r.a;t<=r.b;t++){var w=r.s==39?4800:Math.min(cap(t),Math.max(1650,r.w1+(n?(r.w2-r.w1)*(t-r.a)/n:0)));if(!(t in W)||r.s==33)W[t]=w}});
var K=Object.keys(W).map(Number).sort(function(a,b){return a-b}),m=K.length;if(!m||m<180)return {m:m};
var Rf=function(t){return Math.pow(1+g,(t-t0)/12)},p=0,i,av=0,cp=0;K.forEach(function(t){p+=W[t]/Rf(t)});p/=m;for(i=1;i<=60;i++){av+=Rf(t0-i)/60;cp+=cap(t0-i)/60}
var base=Math.min(cp,p*av),rate=20+.125*(m-180),nw=Math.max(720,base*rate/100),L=K.slice(-60),ob=0;L.forEach(function(t){ob+=W[t]/L.length});
var or=20+1.5*Math.floor((m-180)/12),old=Math.max(720,ob*or/100),S=2570*12+8,k=Math.floor((t0-S)/12),mix=t0<S?1:k<5?1-k*.2:0,bl=mix*old+(1-mix)*nw;
return {m:m,base:base,rate:rate,nw:nw,ob:ob,or:or,old:old,mix:mix,bl:bl,before:t0<S,pay:mix>0?Math.max(nw,bl):nw}}
R.LC={mk:mk,sev:sev,len:len,pay:pay,notice:notice,wage:wage,ot:ot,P:P,DAY:DAY,care:care,cap:cap}
})(typeof window=='undefined'?globalThis:window);
if(typeof document!='undefined')(function(){
var $=function(i){return document.getElementById(i)},L=window.LC,M=['ม.ค.','ก.พ.','มี.ค.','เม.ย.','พ.ค.','มิ.ย.','ก.ค.','ส.ค.','ก.ย.','ต.ค.','พ.ย.','ธ.ค.'],now=new Date(),Y=now.getFullYear(),em=document.documentElement.classList.contains('em');
var N=function(n,d){return n.toLocaleString('th-TH',{minimumFractionDigits:d||0,maximumFractionDigits:d||0})},D=function(t){var p=L.P(t);return p[2]+' '+M[p[1]]+' '+(p[0]+543)};
var opt=function(a,s){return a.map(function(x){return '<option value="'+x[0]+'"'+(x[0]===s?' selected':'')+'>'+x[1]+'</option>'}).join('')},MO=M.map(function(m,i){return [i,m]}),yr=function(a,b,k){var y=[];for(var i=b;i>=a;i--)y.push([i,i+k]);return y};
function dt(id,lab,y0,y1,v){var d=[];for(var i=1;i<32;i++)d.push([i,i]);$(id).innerHTML='<select aria-label="'+lab+' วันที่">'+opt(d,v[2])+'</select><select aria-label="'+lab+' เดือน">'+opt(MO,v[1])+'</select><select aria-label="'+lab+' ปี พ.ศ.">'+opt(yr(y0,y1,543),v[0])+'</select>'}
function gd(id){var s=$(id).querySelectorAll('select'),d=+s[0].value,m=+s[1].value,y=+s[2].value,t=L.mk(y,m,d);return L.P(t)[1]==m?t:null}
var t=[Y,now.getMonth(),now.getDate()];dt('d1','เริ่มงาน',Y-50,Y,[Y-5,0,1]);dt('d2','วันสุดท้าย',Y-12,Y+1,t);dt('d3','วันที่ได้รับแจ้ง',Y-12,Y+1,t);
var num=function(e){e=typeof e=='string'?$(e):e;return Math.max(0,parseFloat(String(e.value).replace(/,/g,''))||0)},rad=function(n){return document.querySelector('input[name='+n+']:checked').value};
var row=function(a,b,c){return '<div class="rr"><div><b>'+a+'</b><small>'+b+'</small></div><strong>'+c+'</strong></div>'};
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches,last={},ttl={},cur='out',mini=function(){var x=ttl[cur];if(x){$('mini').innerHTML='<span>'+x[0]+'</span><b>'+x[1]+'</b>';scn(x[0],x[2],x[3])}},
scn=function(a,v,d){var t=v==null?'– – –':N(v),e=$('scn');e.innerHTML='<span>'+a+'</span><b style="--n:'+Math.max(5,t.length)+'">'+t+'</b>'+(d?'<em>'+d+'</em>':'')};
function slip(id,head,rows,lab,val,note,df){ttl[id]=[lab,N(val)+' บาท',val,df?df.replace(/<[^>]+>/g,''):''];mini();if(id==cur&&last[id]!=null&&last[id]!=val)rain(9,1);var o=$(id);o.innerHTML='<p class="sh1">'+head+'</p>'+rows+'<div class="tot"><span>'+lab+'</span><strong><b>'+N(val)+'</b> บาท</strong>'+(df||'')+(note?'<small>'+note+'</small>':'')+'</div>';
var f=last[id]||0;last[id]=val;run(id,f,val,420)}
function run(id,f,val,ms){var b=$(id).querySelector('.tot b');if(!b||still||f==val||document.hidden)return;var s=null,st=function(ts){s=s||ts;var k=Math.min(1,(ts-s)/ms);var z=N(f+(val-f)*(1-Math.pow(1-k,3))),q=id==cur&&$('scn').querySelector('b');b.textContent=z;if(q)q.textContent=z;if(k<1&&last[id]==val)requestAnimationFrame(st)};requestAnimationFrame(st)}
// เหรียญ 3 มิติ (ภาพหมุน 12 เฟรม เรนเดอร์ไว้แล้ว)
var cv=$('coins'),cx=cv&&cv.getContext('2d'),CI=new Image(),CO=[],on=0,tm=0;CI.src='../img/3d-coin.webp';
function rain(n,soft){if(cur=='out3'&&LS){clearTimeout(tm);return}if(still||!cx||!CI.complete||!CI.naturalWidth||document.hidden)return;if(soft){clearTimeout(tm);tm=setTimeout(function(){rain(n)},260);return}
var r=$('mc').getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;var x=r.left+r.width/2,y=r.top+r.height*.12,k=r.width/520;
for(var i=0;i<n&&CO.length<90;i++){var a=(Math.random()-.5)*2;CO.push({x:x+a*r.width*.12,y:y,vx:a*(5+Math.random()*7)*k,vy:-(9+Math.random()*12)*Math.sqrt(k),f:Math.random()*12,s:(.35+Math.random()*.5)*(Math.random()<.5?-1:1),z:(38+Math.random()*44)*Math.max(.62,k),t:-i*1.1,b:0})}
if(!on){on=1;requestAnimationFrame(fly)}}
function fly(){var d=Math.min(2,devicePixelRatio||1),W=innerWidth,H=innerHeight;if(cv.width!=W*d||cv.height!=H*d){cv.width=W*d;cv.height=H*d}cx.setTransform(d,0,0,d,0,0);cx.clearRect(0,0,W,H);
CO=CO.filter(function(c){if(++c.t<0)return 1;c.vy+=.62;c.x+=c.vx;c.y+=c.vy;c.f=(c.f+c.s+12)%12;if(c.y>H-c.z*.5&&c.vy>0&&c.b<2){c.b++;c.y=H-c.z*.5;c.vy*=-.42;c.vx*=.7}cx.drawImage(CI,Math.floor(c.f)*128,0,128,128,c.x-c.z/2,c.y-c.z/2,c.z,c.z);return c.y<H+80});
if(CO.length)requestAnimationFrame(fly);else{on=0;cx.clearRect(0,0,W,H)}}
CI.onload=function(){setTimeout(function(){rain(16)},500)};
$('push').onclick=function(){var v=(ttl[cur]||[])[2],m=$('mc'),p=$('prt'),w=innerWidth<941;if(w)$('rig').scrollIntoView({behavior:still?'auto':'smooth',block:'start'});
if(v==null)return;[m,p].forEach(function(e){e.classList.remove('go3');void e.offsetWidth;e.classList.add('go3')});if(navigator.vibrate)try{navigator.vibrate([30,40,60])}catch(e){}
setTimeout(function(){rain(Math.min(64,16+Math.round(v/2500)));run(cur,0,v,1100)},w?420:120)};
if(!still&&matchMedia('(hover:hover)').matches)$('rig').parentNode.addEventListener('pointermove',function(e){var r=$('mc').getBoundingClientRect(),x=(e.clientX-r.left-r.width/2)/innerWidth,y=(e.clientY-r.top-r.height/2)/innerHeight;$('mc').style.setProperty('--rx',(-y*9).toFixed(2)+'deg');$('mc').style.setProperty('--ry',(x*16).toFixed(2)+'deg')});
var msg=function(id,x){ttl[id]=['ยังคำนวณไม่ได้','–',null];mini();$(id).innerHTML='<p class="sh1">สลิปคำนวณ</p><p class="ms">'+x+'</p>';last[id]=0};
function go(){var ty=rad('ty'),nt=rad('nt');$('wdrow').hidden=ty!='d';$('d3row').hidden=nt!='1';$('pdrow').hidden=$('pay').value!='d';$('wl').textContent=ty=='d'?'ค่าจ้างวันละ (บาท)':'ค่าจ้างเดือนละ (บาท)';
var s=gd('d1'),e=gd('d2'),w=num('w'),n=nt=='1'?gd('d3'):e,err=s==null||e==null||n==null?'วันที่ที่เลือกไม่มีอยู่จริง เลือกวันใหม่อีกครั้ง':e<s?'วันสุดท้ายที่ทำงานต้องไม่มาก่อนวันเริ่มงาน':n>e?'วันที่ได้รับแจ้งต้องไม่หลังวันสุดท้ายที่ทำงาน':!w?'ใส่ค่าจ้างของท่าน แล้วตัวเลขจะขึ้นตรงนี้':'';
var v=err?-1:L.sev(s,e);[].forEach.call(document.querySelectorAll('.st'),function(x){x.classList.toggle('on',+x.getAttribute('data-d')==v)});
if(err)return msg('out',err);
var day=ty=='d'?w:w/30,k=L.len(s,e),pd={m:[31],h:[15,31],d:[Math.min(31,Math.max(1,num('pday')||25))]}[$('pay').value],q=L.notice(n,e,pd),qa=q?L.wage(q.from,q.to,ty,w,Math.min(7,num('wd')||6)):0,va=num('vac')*day,tot=v*day+qa+va;
slip('out','ทำงานมา '+([k[0]?k[0]+' ปี':'',k[1]?k[1]+' เดือน':'',k[2]?k[2]+' วัน':''].filter(Boolean).join(' ')||'0 วัน')+'<br>ค่าจ้างวันละ '+N(day,2)+' บาท',
row('ค่าชดเชย',v?'ค่าจ้าง '+v+' วัน (มาตรา 118)':'ทำงานไม่ครบ 120 วัน (มาตรา 118)',N(v*day,2))+row('ค่าบอกกล่าวล่วงหน้า',q?D(q.from)+' ถึง '+D(q.to)+' (มาตรา 17/1)':'แจ้งล่วงหน้าครบแล้ว (มาตรา 17)',N(qa,2))+(va?row('วันหยุดพักผ่อนค้าง',num('vac')+' วัน (มาตรา 67)',N(va,2)):''),
'รวมที่ควรได้ประมาณ',tot,'ยังไม่รวมค่าจ้างค้าง ดอกเบี้ย และค่าเสียหายจากการเลิกจ้างไม่เป็นธรรม')}
function go2(){var mo=rad('t2')=='m',w=num('w2'),r=L.ot(rad('t2'),w,num('hh')||8,num('oa'),num('ob'),num('oc'));$('w2l').textContent=mo?'ค่าจ้างเดือนละ (บาท)':'ค่าจ้างวันละ (บาท)';if(!w)return msg('out2','ใส่ค่าจ้างของท่าน แล้วตัวเลขจะขึ้นตรงนี้');
slip('out2','ค่าจ้างชั่วโมงละ '+N(r.r,2)+' บาท',row('โอทีวันทำงาน',num('oa')+' ชม. × 1.5 เท่า (มาตรา 61)',N(r.a,2))+row('ทำงานวันหยุด',num('ob')+' ชม. × '+(mo?'อีก 1 เท่า':'2 เท่า')+' (มาตรา 62)',N(r.b,2))+row('โอทีวันหยุด',num('oc')+' ชม. × 3 เท่า (มาตรา 63)',N(r.c,2)),'รวมที่ควรได้',r.a+r.b+r.c)}
// บำนาญ
function my(c,lab,v,y0,y1){return '<span class="my '+c+'"><select aria-label="'+lab+' เดือน">'+opt(MO,v%12)+'</select><select aria-label="'+lab+' ปี พ.ศ.">'+opt(yr(y0,y1,0),Math.floor(v/12))+'</select></span>'}
var gm=function(e){var s=e.querySelectorAll('select');return +s[1].value*12+ +s[0].value};
function addR(r){var d=document.createElement('div');d.className='pr';d.innerHTML='<div class="seg"><label><input type="radio" value="33"><span>มาตรา 33</span></label><label><input type="radio" value="39"><span>มาตรา 39</span></label></div><button type="button" class="rm" aria-label="ลบช่วงนี้">ลบ</button><div><span class="lb">ส่งตั้งแต่</span>'+my('a','ส่งตั้งแต่',r.a,2541,2600)+'</div><div><span class="lb">ถึง</span>'+my('b','ส่งถึง',r.b,2541,2600)+'</div><div class="wg"><label>ค่าจ้างแรก<input type="text" inputmode="decimal" class="w1" value="'+r.w1+'"></label></div><div class="wg"><label>ค่าจ้างสุดท้าย<input type="text" inputmode="decimal" class="w2" value="'+r.w2+'"></label></div>';
var id='s'+Math.random().toString(36).slice(2);[].forEach.call(d.querySelectorAll('input[type=radio]'),function(x){x.name=id;x.checked=+x.value==r.s});d.querySelector('.rm').onclick=function(){d.remove();go3()};$('rows').appendChild(d)}
// เทียบกับสูตรเดิม: ใช้ค่าต่ำสุด-สูงสุดของช่วงสมมติด้วย จะได้ไม่ฟันธงเมื่อยังไม่แน่
var LS=0,cmpT='';
function cmp(c,lo,hi){var d=Math.round(c.pay)-Math.round(c.old),a=[lo,hi].map(function(x){return Math.round(x.pay)-Math.round(c.old)}).sort(function(x,y){return x-y}),un=a[0]<0&&a[1]>0,ab=N(Math.abs(d)),h,l;LS=d<0;
h=d<0?'เทียบสูตรเดิม ท่านได้น้อยลงเดือนละ '+ab+' บาท':d>0?'เทียบสูตรเดิม ท่านได้เพิ่มเดือนละ '+ab+' บาท':'เทียบสูตรเดิม ท่านได้เท่าเดิม';
l=d<0?'คิดเป็นปีละ '+N(-d*12)+' บาท ถ้ารับบำนาญ 20 ปี ต่างกันราว '+N(-d*240)+' บาท':d>0?'คิดเป็นปีละ '+N(d*12)+' บาท':c.mix==1?'คนที่เริ่มรับก่อน 1 กันยายน 2571 ได้ไม่ต่ำกว่าสูตรเดิมทุกคน':'สูตรใหม่ไม่ทำให้ท่านได้น้อยลง';
if(d<0)l+=c.mix>0?' ตัวเลขนี้รวมสูตรผสมช่วงเปลี่ยนผ่านให้แล้ว ถ้าไม่มีสูตรผสมจะได้เพียง '+N(c.nw)+' บาท':' ท่านเริ่มรับหลังพ้นช่วงเปลี่ยนผ่าน 5 ปีแล้ว จึงไม่มีสูตรผสมช่วย';
if(un)l+=' แต่ผลยังพลิกได้ ตั้งแต่น้อยลง '+N(-a[0])+' ถึงเพิ่มขึ้น '+N(a[1])+' บาท ขึ้นกับค่าจ้างเฉลี่ยจริงที่ สปส. จะประกาศ';else if(a[1]-a[0]>1)l+=' ('+(a[1]<=0?'น้อยลง '+N(-a[1])+' ถึง '+N(-a[0]):'เพิ่มขึ้น '+N(Math.max(0,a[0]))+' ถึง '+N(a[1]))+' บาท ขึ้นกับค่าจ้างเฉลี่ยจริงที่ สปส. จะประกาศ)';
$('ch').textContent=h;$('cl').textContent=l;$('ct').hidden=a[0]>=0;var mx=Math.max(c.old,c.pay);
$('cb').innerHTML=[['สูตรเดิม',c.old,'#8FBFFF'],['ที่จะได้ (ประมาณ)',c.pay,d<0?'#FF8E72':'#FFE022']].map(function(x){return '<div class="bx" style="--c:'+x[2]+';--v:'+(x[1]/mx*100).toFixed(1)+'%"><i></i><b>'+N(x[1])+'</b><span>'+x[0]+'</span></div>'}).join('');
cmpT='บำนาญประกันสังคมสูตร CARE ของฉัน: สูตรเดิม '+N(c.old)+' บาท จะได้ประมาณ '+N(c.pay)+' บาทต่อเดือน '+(d<0?'น้อยลงเดือนละ '+ab+' บาท':d>0?'เพิ่มขึ้นเดือนละ '+ab+' บาท':'เท่าเดิม')+' (ตัวเลขประมาณ) ลองคิดของตัวเองที่ '+location.href.split('#')[0]+'#care';
return '<p class="df'+(d<0?' lo':'')+'">'+(d<0?'น้อยกว่าสูตรเดิม '+ab+' บาท':d>0?'มากกว่าสูตรเดิม '+ab+' บาท':'เท่ากับสูตรเดิม')+'</p>'}
$('cc').onclick=function(){var b=this,ok=function(){b.textContent='คัดลอกแล้ว วางในแชตได้เลย';setTimeout(function(){b.textContent='คัดลอกผลไปบอกต่อ'},2500)};if(navigator.clipboard)navigator.clipboard.writeText(cmpT).then(ok,function(){prompt('คัดลอกข้อความนี้',cmpT)});else prompt('คัดลอกข้อความนี้',cmpT)};
function go3(){LS=0;$('cmp').classList.add('na');var R=[].map.call(document.querySelectorAll('.pr'),function(d){var s=+d.querySelector('input:checked').value;[].forEach.call(d.querySelectorAll('.wg'),function(x){x.hidden=s==39});return {a:gm(d.querySelector('.a')),b:gm(d.querySelector('.b')),s:s,w1:num(d.querySelector('.w1')),w2:num(d.querySelector('.w2'))}}),t0=gm($('pen')),g=num('gr')/100;
[].forEach.call(document.querySelectorAll('.rm'),function(b){b.hidden=R.length<2});
var bad=R.some(function(r){return r.b<r.a})?'เดือนที่เริ่มส่งต้องไม่หลังเดือนที่ส่งครั้งสุดท้าย':R.some(function(r){return r.a<2541*12+11})?'เงินสมทบชราภาพเริ่มเก็บเดือนธันวาคม 2541 เลือกเดือนเริ่มส่งใหม่':R.some(function(r){return r.b>=t0})?'เดือนที่เริ่มรับบำนาญต้องอยู่หลังเดือนที่ส่งครั้งสุดท้าย':'';if(bad)return msg('out3',bad);
var c=L.care(R,t0,g);if(c.m<180)return msg('out3','ส่งเงินสมทบ '+c.m+' เดือน ยังไม่ครบ 180 เดือน กรณีนี้ได้เป็นบำเหน็จ (เงินก้อนครั้งเดียว) ไม่ใช่บำนาญรายเดือน');
var lo=L.care(R,t0,Math.max(0,g-.01)),hi=L.care(R,t0,g+.01),pr=[lo.pay,hi.pay].sort(function(a,b){return a-b}),pc=Math.round(c.mix*100),df=cmp(c,lo,hi);$('cmp').classList.remove('na');
slip('out3','ส่งเงินสมทบ '+c.m+' เดือน ('+Math.floor(c.m/12)+' ปี'+(c.m%12?' '+c.m%12+' เดือน':'')+')',row('สูตรเดิม','ร้อยละ '+N(c.or,1)+' ของ '+N(c.ob)+' บาท (เฉลี่ย 60 เดือนท้าย)',N(c.old))+row('สูตร CARE','ร้อยละ '+N(c.rate,3)+' ของ '+N(c.base)+' บาท (ตลอดชีวิตการทำงาน)',N(c.nw))+(c.before?row('ผู้รับบำนาญก่อน 1 ก.ย. 2570','ได้จำนวนที่มากกว่า ไม่ลดลงจากเดิม',N(c.pay)):c.mix>0?row('สูตรผสมช่วงเปลี่ยนผ่าน','เดิมร้อยละ '+pc+' ใหม่ร้อยละ '+(100-pc)+' เทียบแล้วได้จำนวนที่มากกว่า',N(c.bl)):''),
'บำนาญต่อเดือนประมาณ',c.pay,(Math.round(pr[1]-pr[0])>1?'อาจอยู่ระหว่าง '+N(pr[0])+' ถึง '+N(pr[1])+' บาท ':'')+'เพราะ สปส. ยังไม่ประกาศค่าจ้างเฉลี่ยทั้งระบบ',df)}
$('pen').innerHTML=my('','เริ่มรับบำนาญ',2572*12,2557,2600);addR({a:2550*12,b:2565*12+11,s:33,w1:'9,000',w2:'15,000'});addR({a:2566*12,b:2571*12+11,s:39,w1:'15,000',w2:'15,000'});
$('addr').onclick=function(){var p=document.querySelectorAll('.pr'),b=gm(p[p.length-1].querySelector('.b'))+1;addR({a:b,b:b+11,s:33,w1:'15,000',w2:'15,000'});if(b+11>=gm($('pen'))){var q=$('pen').querySelectorAll('select');q[0].value=(b+12)%12;q[1].value=Math.floor((b+12)/12)}go3()};
[['f1',go],['f2',go2],['f3',go3]].forEach(function(x){['input','change'].forEach(function(v){$(x[0]).addEventListener(v,x[1])});$(x[0]).addEventListener('submit',function(e){e.preventDefault()});x[1]()});
// แฟ้ม
var see=function(){var r=$('mc').getBoundingClientRect(),q=$('prt').getBoundingClientRect();$('mini').classList.toggle('off',r.bottom>r.height*.35||q.top<innerHeight-80)};window.addEventListener('scroll',see,{passive:true});$('mini').onclick=function(e){e.preventDefault();var y=$('rig').getBoundingClientRect().top+scrollY-10;window.scrollTo({top:y,behavior:still?'auto':'smooth'})};
var T=[].slice.call(document.querySelectorAll('[role=tab]')),K=['sev','ot','care'];
function tab(i,f){T.forEach(function(b,k){var on=k==i;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;$('p-'+K[k]).hidden=!on;$(['out','out2','out3'][k]).hidden=!on;[].forEach.call(document.querySelectorAll('.for-'+K[k]),function(x){x.hidden=!on})});document.body.setAttribute('data-t',K[i]);cur=['out','out2','out3'][i];mini();see();if(f!=null)rain(10);if(f)T[i].focus();if(!em)try{history.replaceState(null,'',i?'#'+K[i]:location.pathname+location.search)}catch(e){}}
T.forEach(function(b,i){b.onclick=function(){tab(i,0)};b.onkeydown=function(e){var d=e.key=='ArrowRight'?1:e.key=='ArrowLeft'?2:0;if(d){e.preventDefault();tab((i+d)%3,1)}}});tab(Math.max(0,K.indexOf(location.hash.slice(1))));window.addEventListener('hashchange',function(){var i=K.indexOf(location.hash.slice(1));if(i>=0)tab(i)});
if(em&&parent!=window){var hs=0,ph=function(){var h=Math.ceil(document.querySelector('main').getBoundingClientRect().height)+2;if(h!=hs){hs=h;parent.postMessage({deka:h},'*')}};if(window.ResizeObserver)new ResizeObserver(ph).observe(document.querySelector('main'));setInterval(ph,700);ph();[].forEach.call(document.querySelectorAll('a[href]:not([href^="tel"])'),function(a){a.target='_blank'})}
})();
