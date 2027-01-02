import sys, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
M=sys.argv[1]; OUT=sys.argv[2]
F="/usr/share/fonts/truetype/dejavu/"
def font(n,s): return ImageFont.truetype(F+n,s)
crops={'tracteur':(157,0,697,540),'lapin':(197,185,597,585),'ourson':(85,235,605,755),'etoile':(167,295,537,665),'coeur':(155,312,535,692),'boule':(175,390,545,760)}
def piece(n,w,h):
    im=Image.open(f"{M}/{n}.png").convert("RGB").crop(crops[n])
    im=ImageOps.fit(im,(w,h),centering=(.5,.5))
    m=Image.new("L",(w,h),0); ImageDraw.Draw(m).rounded_rectangle((6,6,w-6,h-6),w//5,255)
    m=m.filter(ImageFilter.GaussianBlur(6)); return im,m
random.seed(3)
W,H=1600,2000
cv=Image.new("RGB",(W,H),(244,239,230)); d=ImageDraw.Draw(cv)
def kraft(w,h):
    b=Image.new("RGB",(w,h),(196,160,115)); px=b.load()
    for _ in range(w*h//6):
        x,y=random.randrange(w),random.randrange(h); v=random.randint(-14,14)
        r,g,bb=px[x,y]; px[x,y]=(r+v,g+v,bb+v)
    return b.filter(ImageFilter.GaussianBlur(.6))
def tissue(w,h):
    t=Image.new("RGB",(w,h),(150,180,140)); dd=ImageDraw.Draw(t)
    for _ in range(60):
        x=random.randrange(-50,w); y=random.randrange(-50,h)
        dd.line((x,y,x+random.randint(40,200),y+random.randint(-60,60)),fill=(175,200,165),width=random.randint(2,6))
    return t.filter(ImageFilter.GaussianBlur(3))
def box(x,y,w,h,names,title,sub,price):
    sh=Image.new("L",(w+60,h+60),0); ImageDraw.Draw(sh).rounded_rectangle((30,30,w+30,h+30),18,140)
    cv.paste((120,100,80),(x-14,y+6),sh.filter(ImageFilter.GaussianBlur(18)))
    k=kraft(w,h); cv.paste(k,(x,y))
    wx,wy,ww,wh=x+40,y+40,w-80,h-250
    cv.paste(tissue(ww,wh),(wx,wy))
    n=len(names); gap=18; cw=(ww-gap*(n+1))//n
    for i,nm in enumerate(names):
        cx=wx+gap+i*(cw+gap); cy=wy+gap; ch=wh-2*gap
        d.rounded_rectangle((cx,cy,cx+cw,cy+ch),10,fill=(205,172,128),outline=(160,128,90),width=3)
        s=min(cw,ch)-30; im,m=piece(nm,s,s); cv.paste(im,(cx+(cw-s)//2,cy+(ch-s)//2),m)
    d.rectangle((wx,wy,wx+ww,wy+wh),outline=(120,95,65),width=5)
    # label band
    by=y+h-190
    d.rectangle((x,by,x+w,by+150),fill=(250,246,238))
    d.text((x+w//2,by+40),"MÂPÔ",font=font("DejaVuSerif-Bold.ttf",44),fill=(60,45,30),anchor="mm")
    d.text((x+w//2,by+88),title,font=font("DejaVuSerif.ttf",34),fill=(60,45,30),anchor="mm")
    d.text((x+w//2,by+126),sub,font=font("DejaVuSans.ttf",22),fill=(110,95,80),anchor="mm")
    # price tag
    tx,ty=x+w-150,y-40
    d.ellipse((tx,ty,tx+170,ty+170),fill=(60,45,30))
    d.text((tx+85,ty+85),price,font=font("DejaVuSerif-Bold.ttf",50),fill=(250,246,238),anchor="mm")
d.text((W//2,90),"Concept coffrets figurines — v1",font=font("DejaVuSerif-Bold.ttf",56),fill=(60,45,30),anchor="mm")
d.text((W//2,150),"Photos réelles de tes pièces · boîte kraft à fenêtre + papier de soie vert (à adapter à tes boîtes)",font=font("DejaVuSans.ttf",26),fill=(110,95,80),anchor="mm")
box(150,260,1300,700,['tracteur','etoile','boule'],"Le Petit Garage","3 savons figurines · pièces uniques","12 €")
box(150,1080,1300,700,['lapin','ourson','coeur','etoile','boule'],"La Ménagerie","5 savons figurines · pièces uniques","19 €")
foot=["Au dos : liste INCI de chaque gamme, cases cochées selon le contenu (règl. 1223/2009).",
"Savon – ne pas avaler. Ne convient pas aux enfants de moins de 3 ans. Utiliser sous la surveillance d'un adulte."]
for i,t in enumerate(foot): d.text((W//2,1860+i*40),t,font=font("DejaVuSans.ttf",24),fill=(90,75,60),anchor="mm")
cv.save(OUT,quality=90)
