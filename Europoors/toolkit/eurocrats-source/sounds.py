from voices import VOICES
def vv(tx,sp,sl=1.0,ph=False):
    vs,v,ac,p=VOICES[sp]; w=K.create(tx,voice=voice(vs),speed=v/p*.8,is_phonemes=True)[0] if ph else say(tx,vs,v/p,ac)
    from scipy.signal import resample
    if p!=1: w=resample(w,int(len(w)/p))
    if sl!=1:
        sf.write('/tmp/st.wav',w,24000); subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/st.wav','-af',f'atempo={sl}','/tmp/st2.wav'],check=True); w,_=sf.read('/tmp/st2.wav')
    return resample_poly(w,2,1)
def layer(L_):
    n=max(int(o*SR)+len(w) for o,w,_ in L_); x=np.zeros((n,2))
    for k,(o,w,p) in enumerate(L_): i=int(o*SR); x[i:i+len(w),0]+=w*(1-p); x[i:i+len(w),1]+=w*p
    return x
def fade(w): n=len(w); e=np.minimum(1,np.minimum(np.arange(n)/(SR*.05),(n-np.arange(n))/(SR*.45))); return w*e
t=tt(2.8); f=62+26*np.sin(np.pi*np.minimum(1,t/2.8))**.6; ph=2*np.pi*np.cumsum(f)/SR; F['engine']=st((np.sign(np.sin(ph))*.12+np.sin(ph*2)*.16+bp(noise(2.8),80,500)*.18)*np.minimum(1,np.minimum(t/.15,(2.8-t)/.4)))
t=tt(.9); F['clink']=st(sum(np.sin(2*np.pi*f*t)*np.exp(-t/d)*a for f,d,a in ((2637,.25,.2),(4186,.18,.14),(5920,.1,.1),(7350,.05,.08))))
x=np.zeros(int(4*SR)); [x.__setitem__(slice(j,j+len(w)),x[j:j+len(w)]+w*(.5 if i%2 else .35)) for i in range(48) for j,w in [(int(i*.08*SR),bp(noise(.03),900,5000)*env(int(.03*SR),.001,.006))]]; q=tt(4); F['projector']=st((x+bp(noise(4),100,900)*.05)*np.minimum(1,(4-q)/1.2)*.8)
t=tt(.75); f=560+260*np.sin(np.pi*np.minimum(1,t/.5))-160*(t/.75); ph=2*np.pi*np.cumsum(f)/SR; F['meow']=st((np.sin(ph)*.3+np.sin(2*ph)*.2+np.sin(3*ph)*.12+np.sin(4*ph)*.06)*np.sin(np.pi*t/.75)**.6*.6)
t=tt(1.0); F['paint']=st(bp(noise(1.0),900,5200)*(.35+.65*np.abs(np.sin(2*np.pi*2.2*t)))*np.minimum(1,(1-t)/.1)*.35)
t=tt(.12); F['beep']=st(np.sin(2*np.pi*1960*t)*.16*np.minimum(1,(.12-t)/.01))
x=np.zeros(int(.9*SR)); r=random.Random(4)
for i in range(6): w=bp(noise(.04),1200,6500)*env(int(.04*SR),.001,.007); j=int((i*.13+r.uniform(0,.03))*SR); x[j:j+len(w)]+=w*r.uniform(.6,1)
F['keys']=st(x)
x=np.zeros(int(4*SR))
for i in range(8): w=bp(noise(.03),1800 if i%2 else 2400,6000)*env(int(.03*SR),.001,.006); j=int(i*.5*SR); x[j:j+len(w)]+=w*.8
F['clock']=st(x)
t=tt(2.2); F['snore']=st((bp(np.sign(np.sin(2*np.pi*np.cumsum(58+8*np.sin(2*np.pi*.9*t))/SR)),90,900)*np.clip(np.sin(2*np.pi*t/2.2*1),0,1)**.7*.35+bp(noise(2.2),1500,4000)*np.clip(-np.sin(2*np.pi*t/2.2),0,1)*.12))
F['steeldrum']=mm(lambda m:[m.n(114,p,i*.13,.4,90) for i,p in enumerate((72,76,79,84,79,84))],'steel')*.7
F['sting2']=mm(lambda m:[m.n(44,p,0,1.3,84) for p in (45,52,60,63)]+[m.n(47,33,0,1,80)],'sting2')*.7
F['carhorn']=mm(lambda m:[m.n(66,p,0,.72,112) for p in (65,69,72)]+[m.n(62,p,0,.72,112) for p in (53,57)],'chorn')*.9
F['train2']=F['train'][:int(1.7*SR)]*np.minimum(1,(1.7-tt(1.7))/.3)[:,None]; F['creak2']=F['creak'][:int(.45*SR)]*np.minimum(1,(.45-tt(.45))/.08)[:,None]

# ---- Eurocrats
t=tt(1.7); F['jet']=st((bp(noise(1.7),180,1500)*.5+np.sin(2*np.pi*np.cumsum(420+160*np.sin(np.pi*t/1.7))/SR)*.04)*np.sin(np.pi*t/1.7)**1.2*.7)
t=tt(7.2); F['quake']=st(bp(noise(7.2),30,170)*(.7+.3*np.sin(2*np.pi*1.7*t))*np.minimum(1,(7.2-t)/.6)*.55)
def many(tx,sps,spread=.09,seed=3):
    r=random.Random(seed); return layer([(r.uniform(0,spread),vv(tx,sp),r.uniform(.15,.85)) for sp in sps])
F['crowdno']=many("NO!",('PA','CL','LU','AH','JO','BO','MA'))*.55
q=[many(tx,sps,.5,i) for i,(tx,sps) in enumerate((("Enough! Enough!",('PA','AH')),("No more! No more!",('LU','JO')),("Shame! Shame!",('CL','BO'))))]; n=int(1.9*SR); x=np.zeros((n,2)); 
for i,w in enumerate(q): j=int(i*.12*SR); w=w[:n-j]; x[j:j+len(w)]+=w
F['crowdfx']=x*np.minimum(1,(1.9-tt(1.9))/.4)[:,None]*.26
t=tt(1.6); w=bp(noise(1.6),500,3800)*(.6+.4*np.abs(np.sin(2*np.pi*9*t)))*np.minimum(1,np.minimum(t/.25,(1.6-t)/.7)); F['crowdfx2']=st(w*.45)
F['carhorn2']=mm(lambda m:[m.n(66,p,x_,.16,104) for x_ in (0,.22) for p in (65,69,72)],'chorn2')*.55
t=tt(1.1); e=np.where(t<.25,np.sin(np.pi*np.minimum(1,t/.25)),np.where((t>.35)&(t<1.1),np.sin(np.pi*np.clip((t-.35)/.75,0,1))**.5,0)); F['toot']=st((sum(np.sin(2*np.pi*f*t) for f in (622,740,932))*.09+bp(noise(1.1),1500,5000)*.05)*e)
x=np.zeros(int(.7*SR)); r=random.Random(9)
for i in range(5): d=.08; t=tt(d); w=np.sin(2*np.pi*np.cumsum(r.uniform(2800,3900)+r.uniform(-12000,12000)*t)/SR)*np.sin(np.pi*t/d); j=int(i*.12*SR); x[j:j+len(w)]+=w*.16
F['chirp']=st(x)
t=tt(1.35); F['winch']=st((np.sign(np.sin(2*np.pi*(74+16*t)*t))*.07+bp(noise(1.35),900,2600)*(np.sin(2*np.pi*17*t)>.4)*.25)*np.minimum(1,(1.35-t)/.1))
F['gavel1']=F['gavel'][:int(.2*SR)]; F['rainshort']=F['rainfx'][:int(3.2*SR)]*np.minimum(1,(3.2-tt(3.2))/.12)[:,None]*1.3
F['kidshort']=F['kids'][:int(1.7*SR)]*np.minimum(1,(1.7-tt(1.7))/.2)[:,None]
x=np.zeros(int(.7*SR)); 
for i in range(2):
    for k in range(4): t=tt(.03); w=np.sin(2*np.pi*4300*t)*np.sin(np.pi*t/.03)*.12; j=int((i*.34+k*.045)*SR); x[j:j+len(w)]+=w
F['crickets']=st(x)
F['gasp']=many("Oh!",('CL','PA','BO'),.05,5)*.3
F['scratch2']=F['scratch']; F['snore2']=F['snore'][:int(1.7*SR)]*np.minimum(1,(1.7-tt(1.7))/.2)[:,None]
F['doorshut']=np.concatenate([F['creak'][:int(.4*SR)]*.8,st((np.sin(2*np.pi*90*tt(.3))+bp(noise(.3),150,1200)*.7)*np.exp(-tt(.3)/.05)*.8)])
