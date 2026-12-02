import sys
from PIL import Image, ImageDraw, ImageFilter
D,P=sys.argv[1],sys.argv[2]
k=Image.open(D+'/p01.jpg').convert('RGB')
tit=Image.new('RGBA',(1404,528),(0,0,0,0)); tit.paste(k.crop((2088,408,3090,730)),(0,0)); tit.paste(k.crop((2088,730,3492,936)),(0,322)); sub=k.crop((2088,948,3648,1056)); latas=k.crop((2112,1152,3600,2040)); foto=k.crop((264,610,1872,2004)); logo=k.crop((720,144,1428,564))
selo=Image.open(P+'/selo-proteina.png')
def fundo(w,h):
    g=Image.new('RGB',(w,h)); d=ImageDraw.Draw(g)
    for y in range(h):
        t=y/h; c=(int(92-48*t),int(3-3*t),int(9-7*t)); d.line((0,y,w,y),fill=c)
    return g
def suave(im,r):
    from PIL import ImageChops
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rectangle((r,r,im.width-r,im.height-r),fill=255); m=m.filter(ImageFilter.GaussianBlur(r/2))
    o=im.convert('RGBA'); o.putalpha(ImageChops.multiply(o.getchannel('A'),m)); return o
def cola(base,im,x,y,w,r=0):
    im=im.copy(); s=w/im.width; im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    if r: im=suave(im,r)
    if im.mode=='RGBA': base.paste(im,(x,y),im)
    else: base.paste(im,(x,y))
    return im.height
def faixa(c): ImageDraw.Draw(c).rectangle((0,c.height-int(c.height*.05),c.width,c.height),fill=(225,37,27))
# capa de palete: face 120 x 100
c=fundo(1440,1200); cola(c,logo,60,60,420); cola(c,selo,1150,50,240); cola(c,tit,520,70,820,18); cola(c,sub,520,400,820,10)
cola(c,foto,60,520,560,24); cola(c,latas,650,560,740,24); faixa(c); c.save(P+'/arte-capa-palete.jpg',quality=88)
# display de linha: 60 x 160
c=fundo(720,1920); cola(c,logo,90,60,540); cola(c,selo,250,440,220); cola(c,tit,30,690,660,18); cola(c,sub,30,960,660,10); cola(c,latas,30,1180,660,24); faixa(c); c.save(P+'/arte-display.jpg',quality=88)
# balcão: frente 70 x 95
c=fundo(1120,1520); cola(c,logo,300,50,520); cola(c,foto,120,420,880,28); cola(c,tit,60,1140,700,18); cola(c,selo,800,1150,260); c.save(P+'/arte-balcao.jpg',quality=88)
# wobbler Ø16
W=800; c=Image.new('RGBA',(W,W),(0,0,0,0)); m=Image.new('L',(W,W),0); ImageDraw.Draw(m).ellipse((0,0,W,W),fill=255)
f=fundo(W,W).convert('RGBA'); cola(f,selo,90,90,620); c.paste(f,(0,0),m); c.save(P+'/arte-wobbler.png')
# stopper 18 x 30
c=fundo(720,1200); cola(c,logo,110,60,500); cola(c,tit,30,470,660,18); cola(c,sub,30,760,660,10); faixa(c); c.save(P+'/arte-stopper.jpg',quality=88)
sh=Image.new('RGB',(1600,700),(240,240,240)); x=10
for f in ['arte-capa-palete.jpg','arte-display.jpg','arte-balcao.jpg','arte-wobbler.png','arte-stopper.jpg']:
    im=Image.open(P+'/'+f).convert('RGBA'); im.thumbnail((360,680)); sh.paste(im,(x,10),im); x+=im.width+12
sh.save(sys.argv[3] if len(sys.argv)>3 else 'ap_artes.jpg',quality=82)
