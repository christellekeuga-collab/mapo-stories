# usage: reel.py spec.json out.mp4 ; spec: {"clips":[[file,start,dur,text]], "end":[l1,l2,l3], "music":path, "mstart":s}
import sys,json,subprocess,os
from PIL import Image,ImageDraw,ImageFont
sp=json.load(open(sys.argv[1])); out=sys.argv[2]; T=os.path.dirname(out)+'/tmp_'+os.path.basename(out)
os.makedirs(T,exist_ok=True)
FD='/tmp/claude-0/-home-user-mapo-stories/0b61ba5f-1fcc-58fa-9ef9-22805ffef790/scratchpad/font/'
G=(0x58,0x62,0x4B);GOLD=(0xD9,0xA0,0x40);CREAM=(0xFA,0xF1,0xE6)
f=lambda n,w='600':ImageFont.truetype(FD+f'CG-{w}.ttf',n)
def band(text,path,size=86):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    lines=text.split('\n'); h=len(lines)*size*1.25+80; y0=1400
    d.rectangle((0,y0,1080,y0+h),fill=CREAM+(215,))
    for i,l in enumerate(lines): d.text((540,y0+40+size*0.62+i*size*1.25),l,font=f(size),fill=G,anchor='mm')
    im.save(path)
parts=[]
for i,(fn,st,du,tx) in enumerate(sp['clips']):
    o=f'{T}/c{i}.mp4'; vf='scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1'
    if tx:
        band(tx,f'{T}/b{i}.png')
        cmd=['ffmpeg','-y','-loglevel','error','-ss',str(st),'-t',str(du),'-i',fn,'-loop','1','-i',f'{T}/b{i}.png','-filter_complex',f'[0:v]{vf}[v];[1:v]format=rgba,fade=in:st=0.2:d=0.3:alpha=1[o];[v][o]overlay=shortest=1','-an','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-t',str(du),o]
    else:
        cmd=['ffmpeg','-y','-loglevel','error','-ss',str(st),'-t',str(du),'-i',fn,'-vf',vf,'-an','-c:v','libx264','-crf','20','-pix_fmt','yuv420p',o]
    subprocess.run(cmd,check=True); parts.append(o)
# end card
e=Image.new('RGB',(1080,1920),CREAM); d=ImageDraw.Draw(e); L=sp['end']
d.text((540,800),L[0],font=f(110),fill=G,anchor='mm'); d.text((540,960),L[1],font=f(84),fill=GOLD,anchor='mm'); d.text((540,1080),L[2],font=f(56,'500'),fill=G,anchor='mm')
e.save(f'{T}/end.png'); o=f'{T}/end.mp4'
subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-t','2.8','-i',f'{T}/end.png','-vf','fps=30,format=yuv420p,fade=in:d=0.3','-c:v','libx264','-crf','20',o],check=True); parts.append(o)
open(f'{T}/l.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{T}/l.txt','-c','copy',f'{T}/v.mp4'],check=True)
D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{T}/v.mp4']))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{T}/v.mp4','-ss',str(sp.get('mstart',0)),'-i',sp['music'],'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-af',f'afade=t=in:d=0.3,afade=t=out:st={D-0.8}:d=0.8','-t',str(D),'-movflags','+faststart',out],check=True)
print(out,D)
