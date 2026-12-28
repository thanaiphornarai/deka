import hashlib
t=open('new_detail11.html').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r("'<a href=\"'+U+'#'+x[0]+'\" target","'<a href=\"'+U+'topic/'+x[0]+'/\" target")
r("<a class=\"more\" href=\"'+U+'\" target","<a class=\"more\" href=\"'+U+'topic/\" target")
r("D.title=hm?'ทนายความคดีแรงงาน สระบุรี | '+O:","if(/service/.test(p))D.title='บริการทนายความคดีแรงงาน แพ่ง อาญา และปกครอง สระบุรี';var cn=D.createElement('link');cn.rel='canonical';cn.href='https://www.thanaiphorn.com'+(p=='/index.php'?'/':p)+location.search;D.head.appendChild(cn);D.title=hm?'ทนายความคดีแรงงาน สระบุรี | '+O:")
r("if(m&&hm)m.content=","if(!hm){var tx=[].map.call(D.querySelectorAll('.cbox_large p'),function(e){return e.textContent}).join(' ').split(/[^!-~ก-๛–]+/).join(' ').trim();if(tx.length>60){if(!m){m=D.createElement('meta');m.name='description';D.head.appendChild(m)}m.content=tx.slice(0,155)}}if(m&&hm)m.content=")
r('"areaServed": "TH"','"areaServed": "TH", "hasMap": "https://www.google.com/maps?cid=14666771875767498314", "geo": {"@type": "GeoCoordinates", "latitude": 14.5976201, "longitude": 100.9940484}')
s=t[t.index('<script>')+8:t.index('</script>')]
assert '\\' not in t and '`' not in t and '\n' not in t and '</' not in s
open('new_detail12.html','w').write(t); print(len(t),hashlib.sha256(t.encode()).hexdigest())
