import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
M,PH,OUT=sys.argv[1:4]
F="/usr/share/fonts/truetype/dejavu/"
f=lambda n,s: ImageFont.truetype(F+n,s)
src=Image.open(PH).convert("RGB"); sw,sh=src.size; k=sw/565
poch=src.crop((int(15*k),int(255*k),int(310*k),int(590*k)))
def sq(cx,cy,r): return (cx-r,cy-r,cx+r,cy+r)
crops={'tracteur':(157,0,697,540),'lapin':sq(397,385,200),'ourson':sq(345,495,260),'etoile':sq(352,480,185),'coeur':sq(345,502,190),'boule':sq(360,575,185)}
def piece(n,s):
    im=Image.open(f"{M}/{n}.png").convert("RGB").crop(crops[n]).resize((s,s))
    m=Image.new("L",(s,s),0); ImageDraw.Draw(m).rounded_rectangle((6,6,s-6,s-6),s//5,255)
    return im,m.filter(ImageFilter.GaussianBlur(6))
W,H=1600,2000
cv=Image.new("RGB",(W,H),(244,239,230)); d=ImageDraw.Draw(cv)
d.text((W//2,90),"Concept v2 — en pochon sisal",font=f("DejaVuSerif-Bold.ttf",56),fill=(60,45,30),anchor="mm")
d.text((W//2,150),"Ton vrai pochon (photo Peau nette) + photos réelles des figurines",font=f("DejaVuSans.ttf",26),fill=(110,95,80),anchor="mm")
def lot(y,names,title,sub,price):
    p=poch.copy(); p.thumbnail((560,640)); cv.paste(p,(120,y))
    s=230 if len(names)==3 else 190; x=760; gap=20
    per=3; 
    for i,n in enumerate(names):
        r,c=divmod(i,per); im,m=piece(n,s); cv.paste(im,(x+c*(s+gap),y+30+r*(s+gap)),m)
    ty=y+30+((len(names)-1)//per+1)*(s+gap)+20
    d.rounded_rectangle((x,ty,x+720,ty+200),16,fill=(196,160,115))
    d.ellipse((x+30,ty+85,x+60,ty+115),fill=(244,239,230))
    d.text((x+400,ty+45),"MÂPÔ · "+title,font=f("DejaVuSerif-Bold.ttf",36),fill=(50,38,25),anchor="mm")
    d.text((x+400,ty+100),sub,font=f("DejaVuSans.ttf",24),fill=(50,38,25),anchor="mm")
    d.text((x+400,ty+150),price,font=f("DejaVuSerif-Bold.ttf",44),fill=(50,38,25),anchor="mm")
lot(230,['tracteur','etoile','boule'],"Le Petit Garage","3 savons figurines + pochon","12 €")
lot(1020,['lapin','ourson','coeur','etoile','boule'],"La Ménagerie","5 savons figurines + pochon","19 €")
for i,t in enumerate(["Le pochon sert ensuite de porte-savon qui fait mousser et exfolie : rien ne se perd.",
 "Étiquette kraft attachée au cordon · au dos : INCI des gammes cochées + mentions de sécurité."]):
    d.text((W//2,1870+i*42),t,font=f("DejaVuSans.ttf",25),fill=(90,75,60),anchor="mm")
cv.save(OUT,quality=90)
