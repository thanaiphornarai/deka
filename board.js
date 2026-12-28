var bq=/[?&]qa=([^&]*)/.exec(location.search);
if(bq&&window.top==window){
var bd='https://www.thanaiphorn.com/boards/',bs=decodeURIComponent(bq[1]);if(!/^[a-z0-9=&;.]*$/i.test(bs))bs='';
document.title='กระดานถาม-ตอบปัญหากฎหมาย | สำนักงานทนายความพรนารายณ์และเพื่อน';
document.documentElement.style.overflow='hidden';
var bw=document.createElement('div');bw.className='ny-qa';bw.innerHTML='<div><a href="https://www.thanaiphorn.com/">‹ กลับหน้าเว็บสำนักงาน<'+'/a><a href="tel:0813424263">โทร 081-3424263<'+'/a><'+'/div>';
var bf=document.createElement('iframe');bf.title='กระดานถาม-ตอบปัญหากฎหมาย';
bf.onload=function(){try{var d=bf.contentDocument;d.documentElement.setAttribute('data-theme','light');
var st=d.createElement('style');st.textContent='.message-body,.message-body *{color:#1F2D3D!important;background:none!important;font-family:inherit!important;font-size:17px!important;line-height:1.8!important}.message-body a{color:#0B5CB5!important;text-decoration:underline}.message-body blockquote,.message-body blockquote *{color:#4A5A6C!important}#theme-toggle{display:none!important}';d.head.appendChild(st);
var re=/[[][/]?(font|size|color|b|i|u|tt|sub|sup|url|img|hr|quote)(=[^\]]*| [^\]]*)?[\]]/gi;
[].forEach.call(d.querySelectorAll('.message-body'),function(b){var w=d.createTreeWalker(b,4),n;while(n=w.nextNode()){if(n.data.indexOf('[')>-1)n.data=n.data.replace(re,'')}});
var u=bf.contentWindow.location;if(u.pathname.indexOf('/boards')==0){var k=u.pathname.indexOf('index.php')>0||u.pathname=='/boards/'?u.search.slice(1):'';if(k||u.pathname=='/boards/'||/index.php$/.test(u.pathname))history.replaceState(null,'','/?qa='+encodeURIComponent(k))}else location.href=u.href}catch(e){}};
bf.src=bd+'index.php'+(bs?'?'+bs:'');bw.appendChild(bf);document.body.appendChild(bw)}
else [].forEach.call(document.querySelectorAll('a[href*="/boards/index.php"],a[href^="boards/index.php"]'),function(a){var m=/[?](.*?)(#.*)?$/.exec(a.getAttribute('href'));a.href='https://www.thanaiphorn.com/?qa='+encodeURIComponent((m?m[1]:'').replace(/[.]msg[0-9]+/,''))});
