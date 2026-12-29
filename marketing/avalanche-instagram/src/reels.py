# Cuts the vertical reels. Run: python3 reels.py <masterclass.mp4>
import subprocess as sp,sys,os,tempfile
from concurrent.futures import ThreadPoolExecutor
V=sys.argv[1];os.chdir(os.path.dirname(os.path.abspath(__file__)));T=tempfile.mkdtemp();BG='0x070b0c'
ENC=['-r','24','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p','-threads','2']
def run(a): sp.run(['ffmpeg','-v','error','-y']+a,check=True)
def shot(o,d,layer,vid=None,x=0,w=549,y=0,pre='',img=None,iw=0,top=0,z=.07,feather=None):
    """vid: start second, crop x, crop width of the 1920x812 picture. img: still at width iw with a slow push-in."""
    lay=veil(*feather) if feather else 'layers/fade.png'
    if img:
        src=['-loop','1','-framerate','24','-t',str(d),'-i',img]
        # supersampled zoom so the push-in has no pixel jitter
        f=f"[0]scale={iw*2}:-2:flags=lanczos,zoompan=z='1+{z}*on/{int(d*24)}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={iw}x{iw*dims(img)[1]//dims(img)[0]//2*2}:fps=24,setsar=1[p]"
    else:
        src=['-ss',str(vid),'-t',str(d),'-i',V]
        f=f"[0]crop=1920:812:0:134{pre},crop={w}:812:{x}:0,scale=1080:-2:flags=lanczos,unsharp=5:5:.5,setsar=1[p]"
    run(src+['-loop','1','-framerate','24','-t',str(d),'-i',lay,'-loop','1','-framerate','24','-t',str(d),'-i',f'layers/{layer}.png' if layer else 'layers/fade.png',
     '-f','lavfi','-t',str(d),'-i',f'color={BG}:s=1080x1920:r=24','-filter_complex',
     f+f";[3][p]overlay=(W-w)/2:{top}[a];[a][1]overlay[b]"+(f";[2]format=rgba,fade=in:st=0.15:d=0.5:alpha=1[t];[b][t]overlay=0:'26*pow(max(0,1-(t-.15)/.7),3)'[c]" if layer else ";[b]null[c]")+";[c]noise=c0s=3:c0f=t,format=yuv420p[v]",
     '-map','[v]','-t',str(d)]+ENC+[o])
def veil(y0,y1):
    """Fade layer that also dissolves the hard top and bottom edge of a shot placed between y0 and y1."""
    from PIL import Image;import numpy as np
    y=np.arange(1920.);e=np.clip((y-y0)/150,0,1)*np.clip((y1-y)/260,0,1);e=e*e*(3-2*e)
    a=np.zeros((1920,1080,4),'u1');a[...,:3]=(7,11,12);a[...,3]=(255*(1-e)).astype('u1')[:,None]
    p=f'{T}/veil{y0}-{y1}.png';Image.fromarray(a).save(p);return p
def dims(p): return [int(v) for v in sp.check_output(['identify','-format','%w %h',p]).split()]
def end(o,d): run(['-loop','1','-framerate','24','-t',str(d),'-i','layers/end.png','-vf',f'fade=in:d=0.7:color={BG},format=yuv420p']+ENC+[o])
def build(name,shots,enddur):
    ps,cuts,t=[],[],0
    for i,s in enumerate(shots): ps.append((f'{T}/{name}{i}.mp4',s));cuts.append(t);t+=s['d']
    cuts.append(t);e=f'{T}/{name}end.mp4';total=t+enddur
    with ThreadPoolExecutor(2) as ex: list(ex.map(lambda q:shot(q[0],**q[1]),ps))
    end(e,enddur);open(f'{T}/{name}.txt','w').write(''.join(f"file '{p}'\n" for p in [q[0] for q in ps]+[e]))
    sp.run(['python3','music.py',str(total),','.join(map(str,cuts)),f'{T}/{name}.wav'],check=True)
    run(['-f','concat','-safe','0','-i',f'{T}/{name}.txt','-i',f'{T}/{name}.wav','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-t',str(total),f'../reels/{name}.mp4'])
    print(name,total)
b=2.5 # three beats at 72 bpm
R={'01-black-series':([dict(d=b,layer='a',vid=92.55,x=670),dict(d=b,layer='b',vid=9.2,x=672),dict(d=b,layer='c',img='p-008.jpg',iw=1440,top=20),
 dict(d=b,layer='d',img='p-009.jpg',iw=1440,top=120,feather=(120,1400)),dict(d=b,layer='e',img='p-010.jpg',iw=1440,top=60),dict(d=b,layer='f',vid=62.6,x=1200),
 dict(d=b,layer='g',vid=95.4,x=530),dict(d=b,layer='h',img='p-007.jpg',iw=1690,top=300,z=.05,feather=(300,1250))],2.5),
 # the mask shot is cropped at x=1395 to leave out a caption baked into the source; the veil hides its last letters
 '04-mask':([dict(d=b,layer='m1',vid=48.0,x=590),dict(d=b*1.5,layer='d',vid=38.6,x=515,w=880,top=260,feather=(300,1256)),dict(d=b,layer=None,vid=45.6,x=730)],2.5),
 '06-liquid-gold':([dict(d=b,layer='s1',vid=60.4,x=1240),dict(d=b,layer='s2',img='p-011.jpg',iw=1440,top=60),dict(d=b,layer=None,vid=63.1,x=1130),dict(d=b,layer='g',vid=68.0,x=670)],2.5)}
for n in sys.argv[2:] or R: build(n,*R[n])
