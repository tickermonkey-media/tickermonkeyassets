"""Vertical 1080x1920 version of approved scenes: redrawn at full size, never cropped from the finished video.
python3 ../vert.py NAME sheet | render"""
import sys,os; sys.path.insert(0,os.getcwd()); import cairo,re,subprocess
import scenes as SC, core; from core import *; from props import tag as tag0
VW,VH,BAND=1080,1920,360; PH_=VH-BAND; S=PH_/1080; HALF=VW/2/S
class V: x=960; keys=None; L=None
class VC(cairo.Context):
    def identity_matrix(s): super().identity_matrix(); s.translate(VW/2-V.x*S,0); s.scale(S,S)
def key(t):
    k=V.keys[0]
    for q in V.keys:
        if t>=q[0]: k=q
    return k
def cam(s,g,name,cx=960,cy=540,z=1.0,shake=0,t=0):
    q=key(V.t); wx=q[1]
    if len(q)>2 and q[2]: z=q[2]; cx=wx
    if len(q)>3: cy=q[3]
    if callable(wx): wx=wx(V.t)
    if len(q)>2 and q[2]: cx=wx
    cx=max(960/z,min(1920-960/z,cx)); cy=max(540/z,min(1080-540/z,cy))
    V.x=max(HALF,min(1920-HALF,960+(wx-cx)*z)); a,lv=getbg(name,z*S*.8); k=z/lv*S
    M=np.array([[k,0,VW/2+(960-cx*z-V.x)*S],[0,k,(540-cy*z)*S]],np.float32); g.sf.flush()
    cv2.warpAffine(a,M,(VW,PH_),dst=g.arr,flags=cv2.INTER_AREA if k<.7 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    g.sf.mark_dirty(); g.c.identity_matrix(); g.c.translate(960-cx*z,540-cy*z); g.c.scale(z,z)
core.Lx.cam=cam; on0=core.Lx.on; core.Lx.on=lambda s,sp,t: 0 if t>s.D-.02 else on0(s,sp,t)
PK={}
def tag(g,x,y,t,col='#ffffff',bg='#d9483b',size=64,k=1,r=0,f='Lilita One'):
    if k<=0: return
    pk=PK.get(t,0); PK[t]=k
    if k<pk and k<.99 and V.t-key(V.t)[0]<.35: return          # no leftover label after a cut
    if any(n==V.L.name and t==q and V.t>f(V.L) for n,q,f in HIDE): return
    if V.L.name=='mi_street' and t=='RENT': y-=22
    if V.L.name=='mi_street' and '000' in t: size*=.7; y-=18+(y>400)*22
    m=g.c.get_matrix(); sc=(m.xx**2+m.yx**2)**.5; w=(g.tw(t,f,size)+size*.9)*sc; lim=VW-70
    if w>lim: size*=lim/w; w=lim
    px,py=g.c.user_to_device(x,y); px=min(VW-35-w/2,max(35+w/2,px)); py=max(py,40+size*.72*sc); x,y=g.c.device_to_user(px,py); tag0(g,x,y,t,col,bg,size,k,r,f)
SC.tag=tag
def wrap(x,n=21):
    ws=x.split(); 
    if len(x)<=n: return [x]
    b=min(range(1,len(ws)),key=lambda i:abs(len(' '.join(ws[:i]))-len(x)/2)+(4 if ws[i-1].lower() in SMALL else 0)) if len(ws)>1 else 0
    return [' '.join(ws[:b]),' '.join(ws[b:])] if b else [x]
exec(open('../shorts.py').read())
def vframe(c,name,T):
    """c.g is the full 1080x1920 page, c.p the picture under the band"""
    J=SHORTS[name]; seq=c.seq
    for sh,a,b in seq:
        if T<b or sh is seq[-1][0]: break
    t=T-a; V.t=t; L=Lx(sh); L.name=sh['name']; V.L=L; V.keys=J['view'][sh['name']](L); V.x=960; g=c.p; g.lw=5; g.c.identity_matrix(); SH[sh['name']](g,t,L); g.sf.flush()
    c.pg.arr[BAND:]=g.arr; p=c.pg; p.sf.mark_dirty(); p.c.identity_matrix(); p.lw=5
    # captions, above the YouTube buttons
    TT=sh['t0']+t
    for a_,b_,x,sp in CAPS:
        if a_-.03<=TT<b_-.03 and t<L.D:
            k=.92+.08*eo((TT-a_+.03)/.1); ls=wrap(x); s=min([84]+[84*960/p.tw(l,'Lilita One',84) for l in ls]); cy_=next((y for n,f0,f1,y in CAPY if n==L.name and f0(L)<=t<f1(L)),1430); p.at(540,cy_-(len(ls)-1)*s*.55,k)
            for i,l in enumerate(ls): p.txt(l,0,i*s*1.1+5,s,(0,0,0,.4),'Lilita One',ow=24,oc=(0,0,0,.3)); 
            for i,l in enumerate(ls): p.txt(l,0,i*s*1.1,s,COL.get(sp,'#ffe0b0'),'Lilita One',ow=20,oc=(.07,.05,.1))
            p.rest(); break
    p.txt('@genevainvestor',VW-36,BAND+44,34,(1,1,1,.95),'Nunito Black',al=1,ow=7,oc=(.07,.05,.1,.65))
    # band
    p.c.save(); p.c.rectangle(0,0,VW,BAND); p.c.clip(); star_burst(p,540,230,1200,T*.6,'#1f3fa8','#2b50c4'); u=T-c.flip
    ls=J['hook'] if u<0 else J['end']; k=(1+.07*max(0,1-T*4) if u<0 else back(cl(u/.3)))
    for i,l in enumerate(ls):
        s=min(118,118*980/p.tw(l,'Luckiest Guy',118)); y=(172,288)[i]; p.at(540,y,k,None,-.018)
        for q in range(8,0,-2): p.txt(l,q,q+5,s,'#0f1c50','Luckiest Guy')
        col='#ffd21f' if i==(1 if u<0 else 0) else '#ffffff'; p.txt(l,0,0,s,col,'Luckiest Guy',ow=s*.13); p.txt(l,0,0,s,col,'Luckiest Guy'); p.rest()
    p.c.restore(); p.rect(0,BAND-5,VW,10,INK); p.sf.flush(); return sh['name'],t
class Cx: pass
def ctx(name):
    J=SHORTS[name]; c=Cx(); c.pg=G(VW,VH); c.p=G(VW,PH_); c.p.c=VC(c.p.sf); c.p.c.set_line_join(cairo.LINE_JOIN_ROUND); c.p.c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.seq=[]; a=0
    for n in J['scenes']: sh=next(s for s in TL if s['name']==n); d=round((sh['t1']-sh['t0'])*30)/30; c.seq.append((sh,a,a+d)); a+=d
    sh,a0,_=c.seq[-1]; c.flip=a0+sh['lines'][-1]['e']-sh['t0']+.75; c.D=c.flip+1.6; return c
if __name__=='__main__':
    name,mode=sys.argv[1:3]; c=ctx(name)
    if mode=='sheet':
        ims=[]; st=float(sys.argv[3]) if len(sys.argv)>3 else 1.5
        ts=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else np.arange(.3,c.D,st)
        for T in ts: n,t=vframe(c,name,T); im=cv2.resize(c.pg.arr[:,:,:3],(270,480),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{n} {t:.1f}',(4,474),0,.42,(0,0,255),1); ims.append(im)
        while len(ims)%8: ims.append(ims[0]*0)
        cv2.imwrite(f'../{name}.png',cv2.vconcat([cv2.hconcat(ims[i:i+8]) for i in range(0,len(ims),8)])); print(name,round(c.D,1))
    else:
        out=f'../{J}' if (J:=SHORTS[name]['file']) else 0; N=int(c.D*30); rgb=np.empty((VH,VW,3),np.uint8)
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{VW}x{VH}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'../{name}_v.mp4'],stdin=subprocess.PIPE)
        for n in range(N): vframe(c,name,n/30+1e-4); cv2.cvtColor(c.pg.arr,cv2.COLOR_BGRA2RGB,dst=rgb); p.stdin.write(rgb.tobytes())
        p.stdin.close(); assert p.wait()==0
        m,sr=sf.read('mix.wav'); fx,_=sf.read('stem_fx.wav'); o=np.zeros((int(N/30*sr),2))
        for sh,a,b in c.seq:
            i=int(a*sr); w=m[int(sh['t0']*sr):int(sh['t0']*sr)+int((b-a)*sr)+1]; w=w[:len(o)-i]; o[i:i+len(w)]=w
        e=int(c.seq[-1][2]*sr); f=int(.12*sr); o[max(0,e-f):e]*=np.linspace(1,0,min(f,e))[:,None]; o[:240]*=np.linspace(0,1,240)[:,None]
        q=next(s for s in TL if s['name']==SHORTS[name]['pop'][0]); i0=int((q['t0']+SHORTS[name]['pop'][1])*sr); w=fx[i0:i0+int(.3*sr)]*2.2; i=int(c.flip*sr); w=w[:len(o)-i]; o[i:i+len(w)]+=w
        sf.write(f'../{name}.wav',np.clip(o,-.98,.98),sr); subprocess.run(['ffmpeg','-y','-v','error','-i',f'../{name}_v.mp4','-i',f'../{name}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True); print(out,N/30)
