(function(){
var D=document,M=['มกราคม','กุมภาพันธ์','มีนาคม','เมษายน','พฤษภาคม','มิถุนายน','กรกฎาคม','สิงหาคม','กันยายน','ตุลาคม','พฤศจิกายน','ธันวาคม'],W=['อาทิตย์','จันทร์','อังคาร','พุธ','พฤหัสบดี','ศุกร์','เสาร์'];
var th=function(d){return 'วัน'+W[d.getDay()]+'ที่ '+d.getDate()+' '+M[d.getMonth()]+' '+(d.getFullYear()+543)},tm=function(d){return ' เวลา '+('0'+d.getHours()).slice(-2)+'.'+('0'+d.getMinutes()).slice(-2)+' น.'};
var add=function(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)},yr=function(d,n){var y=d.getFullYear()+n,m=d.getMonth();return add(new Date(y,m,Math.min(d.getDate(),new Date(y,m+1,0).getDate())),0)},h24=function(d){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+1,d.getHours(),d.getMinutes())};
/* วันหยุดที่ตรงกันทุกปี ไม่รวมวันพระใหญ่และวันหยุดชดเชย */
var HD='1-0,6-3,13-3,14-3,15-3,1-4,4-4,3-5,28-6,12-7,13-9,23-9,5-11,10-11,31-11'.split(','),V={},off=function(d){return d.getDay()%6===0||HD.indexOf(d.getDate()+'-'+d.getMonth())>-1},wd=function(d){while(off(d))d=add(d,1);return d};
var T={
 neg:['วันที่อีกฝ่ายได้รับข้อเรียกร้อง',0,function(d){var a=add(d,3),b=wd(a);return 'ต้องเริ่มเจรจาไม่เกิน '+th(a)+'\nถ้าไม่มีการเจรจาเลย ให้แจ้งพนักงานประนอมใน'+th(add(a,1))+' ก่อนเวลาเลิกงาน ห้ามแจ้งก่อนวันนั้น'+(b>a?'\nวันที่ 3 ตรงวันหยุด เพื่อความปลอดภัยให้แจ้งต่อเจ้าหน้าที่เวรในวันข้างต้น แล้วแจ้งซ้ำอีกฉบับใน'+th(add(b,1))+' ช่วงเช้า โดยเขียนว่าไม่สละผลของฉบับแรก':'')}],
 agr:['วันที่ลงชื่อในข้อตกลง',0,function(d){return 'เริ่มปิดประกาศไม่เกิน '+th(add(d,3))+'\nจดทะเบียนไม่เกิน '+th(add(d,15))+'\nถ้าไม่ได้เขียนวันสิ้นสุด ข้อตกลงใช้ 1 ปี กำหนดได้ยาวสุด 3 ปี'}],
 dis:['วันและเวลาที่เจรจาแล้วตกลงกันไม่ได้',1,function(d){return 'แจ้งพนักงานประนอมไม่เกิน '+th(h24(d))+tm(d)}],
 con:['วันที่พนักงานประนอมได้รับหนังสือ',0,function(d){var a=add(d,5),b=wd(a);V.end=b;if(V.str)V.str();return 'ครบกำหนดไกล่เกลี่ย '+th(a)+(b>a?'\nตรงวันหยุด เพื่อความปลอดภัยให้ถือว่าครบ '+th(b):'')+'\nถ้าแจ้งสองฉบับ ให้ใส่วันที่ของฉบับหลัง'}],
 str:['วันและเวลาที่พนักงานประนอมและอีกฝ่ายได้รับหนังสือครบ',1,function(d){var e=V.end;if(e&&d<add(e,1))return 'ยังเร็วไป ให้ส่งหนังสือตั้งแต่ '+th(add(e,1))+' เพราะต้องพ้นกำหนดไกล่เกลี่ยในขั้นที่ 6 ก่อน';return 'เริ่มได้ไม่ก่อน '+th(h24(d))+tm(d)+(off(d)?'\nวันที่ส่งตรงวันหยุด ควรส่งในวันและเวลาทำการ ให้ผู้มีอำนาจรับจริง':'')}]
},now=new Date();
[].forEach.call(D.querySelectorAll('.tm'),function(b,k){
 var t=T[b.dataset.t],op=function(a,b,f){for(var s='',i=a;i<=b;i++)s+='<option value="'+i+'">'+f(i)+'</option>';return s},Y=now.getFullYear();
 b.innerHTML='<label class="l" for="tm'+k+'">'+t[0]+'</label><div class="dt3"><select id="tm'+k+'">'+op(1,31,String)+'</select><select aria-label="เดือน">'+op(0,11,function(i){return M[i]})+'</select><select aria-label="ปี พ.ศ.">'+op(Y-1,Y+1,function(i){return i+543})+'</select>'+(t[1]?'<select aria-label="เวลา">'+op(0,47,function(i){return ('0'+(i>>1)).slice(-2)+(i%2?'.30':'.00')+' น.'})+'</select>':'')+'</div><output></output>';
 var s=b.querySelectorAll('select');s[0].value=now.getDate();s[1].value=now.getMonth();s[2].value=Y;if(t[1])s[3].value=30;
 var r=function(){var y=+s[2].value,m=+s[1].value,l=new Date(y,m+1,0).getDate(),d=Math.min(+s[0].value,l);s[0].value=d;b.querySelector('output').textContent=t[2](new Date(y,m,d,t[1]?+s[3].value>>1:0,t[1]?+s[3].value%2*30:0))};
 b.addEventListener('change',r);if(b.dataset.t=='str')V.str=r;r()});
var I=function(x){return D.getElementById(x)},N=function(x){return Math.max(0,Math.floor(+I(x).value||0))},f=function(n){return n.toLocaleString('en-US')};
var chk=function(){var a=N('tot'),r=Math.min(N('rel'),a),m=Math.min(N('mem'),a),z=Math.max(N('all'),m),u=Math.ceil(a/5),l=Math.ceil(r*.15-1e-9),R=[];
 if(!a){I('rs').innerHTML='<p>ใส่จำนวนลูกจ้างทั้งหมดก่อน</p>';return}
 R.push([m>=u,m>=u?'ยื่นได้':'ยังไม่ครบ','ยื่นในนามสหภาพ ต้องมีสมาชิกอย่างน้อย '+f(u)+' คน (1 ใน 5)'+(m>=u?' ตอนนี้เกินมา '+f(m-u)+' คน ต้องรักษาไว้จนจบเรื่อง':' ขาดอีก '+f(u-m)+' คน')]);
 if(r)R.push([1,f(l)+' คน','ถ้าลูกจ้างยื่นเองโดยไม่ผ่านสหภาพ ต้องมีลายมือชื่ออย่างน้อยเท่านี้ (ร้อยละ 15 ของผู้ที่เกี่ยวข้อง)']);
 if(z)R.push([1,f(Math.floor(z/2)+1)+' เสียง','คะแนนลับขั้นต่ำ ถ้าจะมีมตินัดหยุดงาน (เกินกึ่งหนึ่งของสมาชิกสหภาพทั้งหมด)']);
 R.push(a>=50?[1,'มีได้','ตั้งคณะกรรมการลูกจ้างได้ เพราะมีลูกจ้างตั้งแต่ 50 คน'+(m*2>a?' สมาชิกเกินกึ่งหนึ่ง สหภาพแต่งตั้งได้ทั้งคณะ':m*5>a?' สมาชิกเกิน 1 ใน 5 สหภาพแต่งตั้งได้มากกว่าอีกฝ่าย 1 คน':'')]:[0,'ยังไม่ได้','คณะกรรมการลูกจ้างต้องมีลูกจ้างตั้งแต่ 50 คน']);
 I('rs').innerHTML=R.map(function(x){return '<div class="'+(x[0]===true?'ok':x[0]?'':'no')+'"><b>'+x[1]+'</b><span>'+x[2]+'</span></div>'}).join('')};
['tot','rel','mem','all'].forEach(function(x){I(x).addEventListener('input',chk)});chk();
})();
