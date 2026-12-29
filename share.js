(function(){var p=document.querySelector('.sh');if(!p)return;var u=location.href.split('#')[0],t=document.querySelector('h1').textContent,E=encodeURIComponent;
function add(n,h,c){var a=document.createElement(h?'a':'button');a.className='go b s';a.textContent=n;if(h){a.href=h;a.target='_blank';a.rel='noopener'}else{a.type='button';a.onclick=function(){c(a)}}p.appendChild(a)}
if(navigator.share)add('ส่งต่อ',0,function(){navigator.share({title:t,url:u}).catch(function(){})});
add('LINE','https://social-plugins.line.me/lineit/share?url='+E(u));add('Facebook','https://www.facebook.com/sharer/sharer.php?u='+E(u));
add('คัดลอกลิงก์',0,function(b){var ok=function(){b.textContent='คัดลอกแล้ว';setTimeout(function(){b.textContent='คัดลอกลิงก์'},2000)};if(navigator.clipboard)navigator.clipboard.writeText(t+' '+u).then(ok);else prompt('คัดลอกลิงก์นี้',u)})})();
