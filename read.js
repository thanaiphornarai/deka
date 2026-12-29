(function(){var D=document,$=function(i){return D.getElementById(i)};
// เลือกหมวดในหน้ารายปี
var B=[].slice.call(D.querySelectorAll('.chips button'));B.forEach(function(b){b.onclick=function(){B.forEach(function(x){x.setAttribute('aria-pressed',x==b)});var g=b.getAttribute('data-f');[].forEach.call(D.querySelectorAll('#ls>li'),function(l){l.hidden=!!g&&l.getAttribute('data-g')!=g})}});
var P=null,get=function(u,f){if(P)return f(P);fetch(u+'pick.json').then(function(r){return r.json()}).then(function(j){P=j;f(j)}).catch(function(){})};
// สุ่มเรื่องอื่น
[].forEach.call(D.querySelectorAll('[data-rnd]'),function(b){b.onclick=function(){var u=b.getAttribute('data-rnd');get(u,function(j){location.href=u+j[Math.floor(Math.random()*j.length)].s+'/'})}});
// ลองเดาก่อน
var G=$('guess');if(!G)return;var bag=[],cur,add=function(p,t,x,c){var e=D.createElement(t);if(c)e.className=c;e.textContent=x;p.appendChild(e);return e};
var show=function(){if(!bag.length)bag=P.slice().sort(function(){return Math.random()-.5});cur=bag.pop();G.style.setProperty('--c',cur.c);$('gf').textContent=cur.f;$('ga').hidden=true;$('gs').hidden=false};
get('',function(){show();G.hidden=false});$('gn').onclick=show;
$('gs').onclick=function(){var a=$('ga');a.textContent='';add(a,'p',cur.h);if(cur.r)add(a,'p','ผลคดี: '+cur.r,'r');var l=add(a,'a',cur.n);l.href=cur.s+'/';a.hidden=false;$('gs').hidden=true;$('gn').focus({preventScroll:true})};
})();
