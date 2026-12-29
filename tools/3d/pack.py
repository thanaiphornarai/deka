from PIL import Image
B='/home/claude/b3d/'; O='/home/claude/deka/img/'
a=Image.open(B+'machine.png'); print(a.size,a.getbbox()); a.save(O+'3d-machine.webp',quality=86,method=6)
for k in('box','clock','pig'):
    a=Image.open(B+k+'.png'); b=a.getbbox(); print(k,a.size,b); a=a.crop(b); m=max(a.size); c=Image.new('RGBA',(m,m)); c.paste(a,((m-a.width)//2,m-a.height)); c.resize((260,260),Image.LANCZOS).save(O+f'3d-{k}.webp',quality=88,method=6)
s=Image.new('RGBA',(1536,128))
for i in range(12): s.paste(Image.open(B+f'coin{i:02d}.png'),(i*128,0))
s.save(O+'3d-coin.webp',quality=86,method=6)
