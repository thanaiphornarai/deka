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
R.LC={mk:mk,sev:sev,len:len,pay:pay,notice:notice,wage:wage,ot:ot,P:P,DAY:DAY}
})(typeof window=='undefined'?globalThis:window);
if(typeof document!='undefined')(function(){
var $=function(i){return document.getElementById(i)},L=window.LC,M=['ม.ค.','ก.พ.','มี.ค.','เม.ย.','พ.ค.','มิ.ย.','ก.ค.','ส.ค.','ก.ย.','ต.ค.','พ.ย.','ธ.ค.'],now=new Date(),Y=now.getFullYear();
var B=function(n){return n.toLocaleString('th-TH',{minimumFractionDigits:2,maximumFractionDigits:2})+' บาท'},D=function(t){var p=L.P(t);return p[2]+' '+M[p[1]]+' '+(p[0]+543)};
function dt(id,lab,y0,y1,v){var o=function(a,s){return a.map(function(x){return '<option value="'+x[0]+'"'+(x[0]===s?' selected':'')+'>'+x[1]+'</option>'}).join('')},d=[],y=[];for(var i=1;i<32;i++)d.push([i,i]);for(i=y1;i>=y0;i--)y.push([i,i+543]);
$(id).innerHTML='<select aria-label="'+lab+' วันที่">'+o(d,v[2])+'</select><select aria-label="'+lab+' เดือน">'+o(M.map(function(m,i){return [i,m]}),v[1])+'</select><select aria-label="'+lab+' ปี พ.ศ.">'+o(y,v[0])+'</select>'}
function gd(id){var s=$(id).querySelectorAll('select'),d=+s[0].value,m=+s[1].value,y=+s[2].value,t=L.mk(y,m,d);return L.P(t)[1]==m?t:null}
var t=[Y,now.getMonth(),now.getDate()];dt('d1','เริ่มงาน',Y-50,Y,[Y-3,0,1]);dt('d2','วันสุดท้าย',Y-12,Y+1,t);dt('d3','วันที่ได้รับแจ้ง',Y-12,Y+1,t);
var num=function(i){return Math.max(0,parseFloat(String($(i).value).replace(/,/g,''))||0)},rad=function(n){return document.querySelector('input[name='+n+']:checked').value};
function sync(){$('wdrow').hidden=rad('ty')!='d';$('d3row').hidden=rad('nt')!='1';$('wl').textContent=rad('ty')=='d'?'ค่าจ้างวันละ (บาท)':'ค่าจ้างเดือนละ (บาท)'}
function row(a,b,c){return '<div class="rr"><div><b>'+a+'</b><small>'+b+'</small></div><strong>'+c+'</strong></div>'}
function go(){sync();var s=gd('d1'),e=gd('d2'),w=num('w'),ty=rad('ty'),o=$('out');
var n=rad('nt')=='1'?gd('d3'):e,err=s==null||e==null||n==null?'วันที่ที่เลือกไม่มีอยู่จริง กรุณาตรวจอีกครั้ง':e<s?'วันสุดท้ายต้องไม่มาก่อนวันเริ่มงาน':n>e?'วันที่ได้รับแจ้งต้องไม่หลังวันสุดท้ายที่ทำงาน':!w?'กรอกค่าจ้างเพื่อดูผลคำนวณ':'';
if(err){o.innerHTML='<p class="m">'+err+'</p>';return}
var day=ty=='d'?w:w/30,v=L.sev(s,e),k=L.len(s,e),pd={m:[31],h:[15,31],d:[Math.min(31,Math.max(1,num('pday')||25))]}[$('pay').value],q=L.notice(n,e,pd),qa=q?L.wage(q.from,q.to,ty,w,Math.min(7,num('wd')||6)):0,va=num('vac')*day,tot=v*day+qa+va;
$('pdrow').hidden=$('pay').value!='d';
o.innerHTML='<p class="m">อายุงาน '+[k[0]?k[0]+' ปี':'',k[1]?k[1]+' เดือน':'',k[2]?k[2]+' วัน':''].filter(Boolean).join(' ')+' · ค่าจ้างวันละ '+B(day)+'</p>'+
row('ค่าชดเชย',v?'ค่าจ้างอัตราสุดท้าย '+v+' วัน ตามมาตรา 118':'ทำงานไม่ครบ 120 วัน จึงไม่มีค่าชดเชยตามมาตรา 118',B(v*day))+
row('สินจ้างแทนการบอกกล่าวล่วงหน้า',q?'ค่าจ้างตั้งแต่ '+D(q.from)+' ถึง '+D(q.to)+' ตามมาตรา 17 และ 17/1':'แจ้งล่วงหน้าครบตามมาตรา 17 แล้ว',B(qa))+
(va?row('ค่าจ้างวันหยุดพักผ่อนประจำปี',num('vac')+' วัน ตามมาตรา 67',B(va)):'')+
'<div class="rr sum"><div><b>รวมโดยประมาณ</b><small>ยังไม่รวมค่าจ้างค้างจ่าย ดอกเบี้ย และค่าเสียหายจากการเลิกจ้างไม่เป็นธรรม</small></div><strong>'+B(tot)+'</strong></div>'}
function go2(){var h=num('hh')||8,r=L.ot(document.querySelector('input[name=t2]:checked').value,num('w2'),h,num('oa'),num('ob'),num('oc')),mo=document.querySelector('input[name=t2]:checked').value=='m';$('w2l').textContent=mo?'ค่าจ้างเดือนละ (บาท)':'ค่าจ้างวันละ (บาท)';
$('out2').innerHTML=num('w2')?'<p class="m">ค่าจ้างชั่วโมงละ '+B(r.r)+'</p>'+row('ล่วงเวลาในวันทำงาน','1.5 เท่า ตามมาตรา 61',B(r.a))+row('ทำงานในวันหยุด',(mo?'จ่ายเพิ่มอีก 1 เท่า':'2 เท่า')+' ตามมาตรา 62',B(r.b))+row('ล่วงเวลาในวันหยุด','3 เท่า ตามมาตรา 63',B(r.c))+'<div class="rr sum"><div><b>รวม</b></div><strong>'+B(r.a+r.b+r.c)+'</strong></div>':'<p class="m">กรอกค่าจ้างเพื่อดูผลคำนวณ</p>'}
$('f1').addEventListener('input',go);$('f1').addEventListener('change',go);$('f2').addEventListener('input',go2);$('f2').addEventListener('change',go2);[ 'f1','f2'].forEach(function(f){$(f).addEventListener('submit',function(e){e.preventDefault()})});go();go2();if(document.documentElement.className=='em'&&parent!=window){var hs=0,ph=function(){var h=Math.ceil(document.querySelector('main').getBoundingClientRect().height)+2;if(h!=hs){hs=h;parent.postMessage({deka:h},'*')}};if(window.ResizeObserver)new ResizeObserver(ph).observe(document.querySelector('main'));setInterval(ph,700);ph()}})();
