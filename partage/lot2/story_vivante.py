import sys, json, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
cfg=json.load(open(sys.argv[1])); out=sys.argv[2]
FD='../font/'; W,H=2160,3840; OW,OH=1080,1920
src=Image.open(cfg['photo']).convert('RGB'); k=W/src.width
phI=src.resize((W,round(src.height*k)),Image.LANCZOS); ph=np.asarray(phI).astype(np.float32)
PH=ph.shape[0]; pad=(H-PH)//2; F=200
clean=phI.crop((0,0,W,int(cfg['clean']*k)))
def strip(n,fv,fh):
    s=clean.resize((W,n),Image.LANCZOS)
    if fv: s=s.transpose(Image.FLIP_TOP_BOTTOM)
    if fh: s=s.transpose(Image.FLIP_LEFT_RIGHT)
    return np.asarray(s).astype(np.float32)
c=np.zeros((H,W,3),np.float32); c[0:pad+F]=strip(pad+F,False,True)
a=np.clip(np.arange(PH)/F,0,1)[:,None,None]; c[pad:pad+PH]=ph*a+c[pad:pad+PH]*(1-a)
yb=pad+PH-F; n=H-yb; b=np.clip(np.arange(n)/F,0,1)[:,None,None]; c[yb:H]=strip(n,True,False)*b+c[yb:H]*(1-b)
C=Image.fromarray(np.clip(c,0,255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=2,percent=40,threshold=2))
C.resize((540,960)).save(out+'_canvas.jpg')
P=lambda x,y:(x*k,y*k+pad)
G=(0x58,0x62,0x4B); GOLD=(0xD9,0xA0,0x40); CREAM=(0xFA,0xF1,0xE6)
F_=lambda n,w='600': ImageFont.truetype(FD+f'CG-{w}.ttf',n)
shots=[]
for s in cfg['shots']:
    cx,cy=P(*s['c']); shots.append((cx,cy,s['w'],s['w']/1.10,35,s['label'],F_(s.get('size',118))))
shots.append((W/2,H/2,W/1.12,W,126,None,None))
ease=lambda t:0.5-0.5*math.cos(math.pi*t)
def frame(cx,cy,w):
    h=w*OH/OW; x0=min(max(cx-w/2,0),W-w); y0=min(max(cy-h/2,0),H-h); s=w/OW
    return C.transform((OW,OH),Image.AFFINE,(s,0,x0,0,s,y0),resample=Image.BICUBIC)
def band(img,y,h,al,lines):
    ov=Image.new('RGBA',(OW,OH),(0,0,0,0)); d=ImageDraw.Draw(ov)
    d.rectangle((0,y,OW,y+h),fill=CREAM+(int(0.82*255*al),))
    for (ly,t,f,fill,aa) in lines:
        w=d.textlength(t,font=f); d.text(((OW-w)/2,ly),t,font=f,fill=fill+(int(255*aa),),anchor='lm')
    return Image.alpha_composite(img.convert('RGBA'),ov).convert('RGB')
f124,f80,f54=F_(124),F_(80),F_(54,'500')
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{OW}x{OH}','-r','30','-i','-',
   '-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','slow',out+'_raw.mp4'],stdin=subprocess.PIPE)
for (cx,cy,w0,w1,n,label,font) in shots:
    for i in range(n):
        t=i/(n-1); img=frame(cx,cy,w0+(w1-w0)*(ease(t) if label is None else t))
        if label:
            al=min(1,(i+1)/5); img=band(img,1440,190,al,[(1535+(1-al)*30,label,font,G,al)])
        else:
            ap=lambda st:max(0,min(1,(i-st)/7)); A=ap(4)
            if A>0: img=band(img,1380,400,A,[(1470+(1-A)*30,cfg['name'],f124,G,A),
                (1590+(1-ap(14))*30,cfg.get('price','9,90 € · lien en bio'),f80,GOLD,ap(14)),
                (1690+(1-ap(24))*30,cfg.get('last','Dernière commande : 17/12'),f54,G,ap(24))])
        p.stdin.write(img.tobytes())
p.stdin.close(); p.wait()
D=7.7
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out+'_raw.mp4','-ss','15.347','-t',str(D),'-i','../mus/summer-groove.mp3','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-af',f'afade=t=in:d=0.15,afade=t=out:st={D-0.6}:d=0.6','-shortest',out+'.mp4'],check=True)
fr=[]
for t in [0.6,1.8,3.0,4.2,6.5]:
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(t),'-i',out+'.mp4','-frames:v','1','-vf','scale=360:-1',f'{out}_f{t}.png'],check=True); fr.append(Image.open(f'{out}_f{t}.png'))
sh=Image.new('RGB',(360*5,640)); [sh.paste(f,(360*i,0)) for i,f in enumerate(fr)]; sh.save(out+'_contact.png')
