# Builds ../preview.html: the whole profile in one file, for the owner to review.
import json,base64,subprocess as sp,glob,os,io
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=json.load(open('posts.json'));b=lambda x:base64.b64encode(x).decode()
def im(p,w,q=82,crop=None):
    i=Image.open(p).convert('RGB')
    if crop: i=i.crop(crop)
    i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS);o=io.BytesIO();i.save(o,'JPEG',quality=q,optimize=True);return 'data:image/jpeg;base64,'+b(o.getvalue())
def vid(p):
    t='/tmp/_pv_%d.mp4'%os.getpid();sp.run(['ffmpeg','-v','error','-y','-i',p,'-vf','scale=608:1080','-c:v','libx264','-crf','26','-preset','medium','-c:a','aac','-b:a','128k','-movflags','+faststart',t],check=True)
    r='data:video/mp4;base64,'+b(open(t,'rb').read());os.remove(t);return r
for p in D['posts']:
    i=p['id']
    if p['type']=='reel':
        c=f'../reels/{i}-cover.jpg';p['thumb']=im(c,400,84,(0,240,1080,1680));p['poster']=im(c,608);p['video']=vid(f'../reels/{i}.mp4')
    else:
        fs=sorted(glob.glob(f'../posts/{i}*.jpg'));p['thumb']=im(fs[0],400,84,(34,0,1046,1350));p['media']=[im(f,860) for f in fs]
P=D['profile'];P['pic']=im('../profile/profile-picture.jpg',300);P['hl']=[[im(f'../profile/highlight-{k}.jpg',200,84,(0,420,1080,1500)),n] for k,n in P['highlights']]
f=lambda n:b(open('fonts/'+n,'rb').read())
h=open('preview.template.html').read().replace('/*DATA*/',json.dumps(D,ensure_ascii=False).replace('</','<\\/')).replace('@@S',f('noto-serif-display-latin-500-normal.woff2')).replace('@@E','data:image/png;base64,'+b(open('emblem.png','rb').read()))
open('../preview.html','w').write(h);print(round(len(h)/1e6,1),'MB')
