"""Eurocrats scenes."""
from core import *
from cast3 import *
G_,R_,K_='#2f8f6b','#d9483b','#2b2b33'; BLUE='#1f3fa8'; YEL='#ffd21f'
def big(g,x,y,l,size,k=1,r=-.03):
    g.at(x,y,k,None,r)
    for i in range(10,0,-2): g.txt(l,i,i+6,size,'#0f1c50','Luckiest Guy')
    g.txt(l,0,0,size,YEL,'Luckiest Guy',ow=size*.09); g.txt(l,0,0,size,YEL,'Luckiest Guy'); g.rest()
def confetti(g,t,n=44): [g.rect((i*397+math.sin(t*3+i)*30)%W,((i*251)+t*640)%1100-20,16,24,['#d9483b','#ffcf3a','#4f86c0','#58b368'][i%4]) for i in range(n)]
def stampmark(g,x,y,l,t,a,c=R_,size=130,r=-.14):
    if t>a: k=1+.8*max(0,1-(t-a)/.14); g.at(x,y,k,None,r); w=g.tw(l,'Luckiest Guy',size)+70; g.rr(-w/2,-size*.66,w,size*1.32,18,(1,1,1,.82),14,ink=C(c)); g.txt(l,0,4,size,c,'Luckiest Guy'); g.rest()
@shot
def title(g,t,L):
    w=L.s[1]-.05; c=L.s[2]-.1; star_burst(g,960,430,1500,t,'#1f3fa8','#2b50c4')
    for i in range(12): a=i/12*6.283+t*.15; star5(g,960+math.cos(a)*860,290+math.sin(a)*262,34,rot=t*.5)
    for i,ch in enumerate((JC,CAT,ALS,AUG,FAU)): char(g,ch,250+i*355,1235,1.12,1,t,0,gs(t,[(0,'hip'),(w+i*.05,['chin','chest','up','hip','think'][i]),(c+i*.04,['open','wave','open','up','wave'][i])]),mo(t,[(0,'smile'),(w,'grin')]),seed=i,noleg=True)
    big(g,960,262,'THE EUROCRATS',206,1+.05*max(0,1-t*4)*(t>0)); tag(g,960,440,"THE GENIUSES SHAPING EUROPE'S FUTURE",BLUE,'#fff',54,1+.12*math.sin(cl((t-w-.1)/.3)*math.pi),.015)
@fx('title')
def _(L): return [(.02,'boom'),(L.s[1]+.05,'stamp'),(L.s[2]-.1,'fanfare2')]
# ------------------------------------------------------------- maps
CITY=dict(FR=(2.35,47.2),NL=(5.0,52.2),ATH=(23.2,38.6),ROM=(12.6,41.9),LIS=(-8.9,38.9))
ME,MS,MG=(5.5,46.2,52),(1.5,43.0,50),(14.5,45.0,46)
B['map_s3']=lambda g: mapbg(g,MS); B['map_g3']=lambda g: mapbg(g,MG)
def mapshot(a,b,label,col,m=ME,bgn='map_eu'):
    def f(g,t,L):
        pa=proj(*CITY[a],m) if a else proj(-4.5,44.2,m); pb=proj(*CITY[b],m); e=max(.9,L.e[0]*.7); k=ease((t-.1)/e)
        L.cam(g,bgn,lerp(pa[0],pb[0],k),lerp(pa[1],pb[1],k)-60,lerp(1.35,1.75,ease(t/L.D)))
        cx,cy=(pa[0]+pb[0])/2,min(pa[1],pb[1])-120; q=lambda u:((1-u)**2*pa[0]+2*u*(1-u)*cx+u*u*pb[0],(1-u)**2*pa[1]+2*u*(1-u)*cy+u*u*pb[1])
        for i in range(int(k*26)): g.ln([q(i/26),q((i+.5)/26)],'#ffffff',7)
        if a: pin(g,*pa,.8,'#7a7a88')
        if k>.93: pin(g,*pb,1.2*P(t,.1+e*.78),col)
        if k<.99: x,y=q(k); x2,_y=q(min(1,k+.02)); jet(g,x,y-10,.34,1 if x2>=x else -1,t)
        L.ui(g); tag(g,500 if b=='NL' else 960,190,label,'#fff',col,110,pop(t,max(.6,L.e[0]*.55)),-.025)
    return f
for n,a in (('map1',(None,'FR','FRANCE','#2f4170')),('map2',('FR','NL','NETHERLANDS','#f08a24')),('map3',('NL','ATH','ATHENS','#3f7fc0',MG,'map_g3')),('map4',('ATH','ROM','ROME',G_,MG,'map_g3')),('map5',('ROM','LIS','LISBON',R_,MS,'map_s3'))):
    SH[n]=mapshot(*a); SFX[n]=lambda L:[(0,"jet"),(max(.6,L.e[0]*.55),'pop')]
# ------------------------------------------------------------- cards
def card(ch,name,rows,col,sp,pose='hip',mood='smile',kw={},late=None):
    def f(g,t,L):
        star_burst(g,560,560,1500,t,col,lt(col,.12)); a=L.s[0]-.15; ps=gs(t,[(0,'down'),(.4,'hip'),(a,pose)])
        k2=dict(kw)
        if late and t>a: k2.update(late)
        char(g,ch,470,1010,1.35,1,t,L.on(sp,t),ps,mo(t,[(0,'smile'),(a,mood)]),seed=2,look=(0,0) if t>a else (.6,-.2),**k2)
        k=eo((t-.05)/.3); g.at(lerp(1100,0,k),0); g.rr(868,170,900,600,30,(0,0,0,.25),0); g.rr(850,150,900,600,30,'#fffaf0',8); g.rr(850,150,900,150,30,dk(col,.3),8); g.txt(name,1300,228,92,'#fff')
        for i,(p,q_,c) in enumerate(rows):
            y=385+i*138; q=pop(t,.35+i*.4)
            if q>0: g.txt(p,900,y,46,'#7a7a88',al=0); g.at(1700,y,q); g.txt(q_,0,0,min(62,62*430/max(1,g.tw(q_,'Lilita One',62))),c,al=1); g.rest()
            if i<2: g.ln([(900,y+68),(1700,y+68)],'#e4dccb',4)
        g.rest()
    return f
SH['card1']=card(JC,'JEAN CLAUDE',[('Companies run','1',K_),('Companies bankrupted','1',R_),('Computers used','0',R_)],'#7a6ac0','FR','open','smile')
SH['card2']=card(CAT,'CATHERINE',[('Countries rescued','15',G_),('Countries bankrupt','15',R_),('Inflation target','missed',R_)],'#3f9a86','CL','chest','grin')
SH['card3']=card(ALS,'ALEXANDROS',[('Laws voted','4,000',G_),('Laws read','0',R_),('Tan','excellent',K_)],'#4a90c8','PD','up','grin')
SH['card4']=card(AUG,'AUGUSTO',[('Family history','do not ask',R_),('Opinions','imported',K_),('Coincidences','214',R_)],'#8a9a5a','BO',((-84,112),(66,-28)),'grin',late=dict(pf=recv()))
for i in range(1,5): SFX[f'card{i}']=lambda L:[(0,'whoosh')]+[(.35+i*.4,'clack') for i in range(3)]
# ------------------------------------------------------------- 1 JEAN CLAUDE
def sheet_(g,x,y,a): paper(g,x+8,y-34,1.25,.12)
@shot
def jc_ai(g,t,L):
    b=L.s[1]-.15; c=L.s[2]-.2; z,cx=(1.0,960) if t<b else (1.35,1090) if t<c else (1.6,900); L.cam(g,'bxl',cx,540 if z==1 else 610 if t<c else 640,z)
    u=ease((t-L.s[2]+.1)/.5); poke=math.sin((t-L.s[2])*7)*14*(t>L.s[2]+.4)
    char(g,JC,720,985,1.15,1,t,L.on('FR',t),gs(t,[(0,'clasp'),(.6,'open'),(1.6,'chest'),(b,'hip'),(c,((-84,112),(118,26))),(c+.5,((-84,112),(138,48)))]) if t<c+.7 else ((-84,112),(138+poke,48)),mo(t,[(0,'smile'),(1.4,'grin'),(b,'flat')]),look=(0,0) if t<b else (.8,.2),brow=1.0 if t>b else .2,pf=sheet_ if t>c else None,seed=2)
    x,ph,wk=walk(t,L.e[0]-1.1,L.e[0]+.35,2060,1130,1.08); t>L.e[0]-1.1 and char(g,ASI,x,985,1.08,-1,t,L.on('LU',t),((-60,70),(70,58)),mo(t,[(0,'smile'),(c+.9,'flat'),(L.e[2]-.2,'wavy')]),walk=ph,wk=wk,pf=lap,look=(.6,-.1),lid=.0,brow=.4,seed=5)
    L.ui(g)
    if t<b: tag(g,430,190,'JEAN CLAUDE','#fff','#7a5ab0',96,pop(t,.45,b-.1),-.04); tag(g,1450,210,'AGE: 86','#fff',K_,76,pop(t,L.seg(0,1)+.4,b-.1),.03); t>L.seg(0,1)+1.7 and tag(g,1450,350,'HEAD OF A.I.','#fff',R_,76,pop(t,L.seg(0,1)+1.8,b-.1),.02)
@fx('jc_ai')
def _(L): return [(.45,'pop'),(L.seg(0,1)+.4,'pop'),(L.seg(0,1)+1.8,'womp'),(L.e[0]-1.1,'steps2'),(L.s[1]-.1,'robo'),(L.s[2]+.2,'flutter')]
def factory(g,x,y,s,c='#c87a5a',smoke=0):
    g.at(x,y,s); [g.ell(117+math.sin(smoke*2+i)*8,-300-((smoke*70+i*50)%200),22+((smoke*70+i*50)%200)*.12,20+((smoke*70+i*50)%200)*.1,(1,1,1,.8),0) for i in range(4)] if smoke else None
    g.rr(100,-270,34,140,2,dk(c,.12),5); g.rr(-190,-130,380,130,3,c,5); g.poly([(-190,-130),(-190,-190),(-64,-130),(-64,-190),(62,-130),(62,-190),(190,-130)],c,5); [g.rr(q,-90,56,40,2,'#ffe9a8',4) for q in (-150,-56,36,120)]; g.rest()
def boomworks(g,x,y,c,col,t,a):
    u=t-a
    if u<0 or u>1.1: return
    r=eo(u/.7)*150; f=max(0,1-u/1.1); [g.ell(x+math.cos(i*.524)*r,y+math.sin(i*.524)*r+u*u*60,9*f+2,9*f+2,col,0) for i in range(12)]; [g.ell(x+math.cos(i*.785+.3)*r*.55,y+math.sin(i*.785+.3)*r*.55+u*u*60,7*f+2,7*f+2,'#fff6b0',0) for i in range(8)]
@shot
def jc_boom(g,t,L):
    b=L.s[1]-.35; m=L.seg(0,1); z,cx,cy=(1.0,960,540) if t<b else (1.3,1130,620) if t<L.s[2]-.12 else (1.6,1290,640) if t<L.s[3]-.2 else (1.7,870,640); L.cam(g,'boom',cx,cy,z)
    for i,(x,c) in enumerate(((210,'#6aa0c0'),(620,'#d8a040'),(1040,'#7ab070'))): factory(g,x,826,1.02,c,t+i)
    if m<t<b: [coin(g,210+i%3*415+math.sin(i*2.1)*110,560-((t-m)*260+i*77)%420,26) for i in range(12)]; [boomworks(g,(330,900,620,1180,240,1000)[i],(230,180,300,250,200,280)[i],None,['#d9483b','#4f86c0','#ffcf3a','#58b368'][i%4],t,m+.3+i*.42) for i in range(6)]
    factory(g,1560,826,1.25,'#b5733f',0); g.at(1560,556); g.rr(-190,-46,380,84,8,'#fff8e4',6); g.txt('JEAN CLAUDE',0,-4,50,R_); g.rest()
    if t>b-.25: k=min(1,(t-b+.25)/.3); flame(g,1420,700,1.0*k,t); flame(g,1610,690,1.35*k,t+1); flame(g,1760,760,1.0*k,t+2)
    char(g,JCY,870,1000,1.12,1,t,L.on('FR',t),gs(t,[(0,'hip'),(.8,'open'),(m,'up'),(b,'hip'),(L.s[1],((-84,112),(120,40))),(L.s[3]-.1,'shrug'),(L.s[3]+.8,'chest')]),mo(t,[(0,'smile'),(m,'grin'),(b,'flat'),(L.s[3],'smile')]),look=(0,0) if t<L.s[2]-.1 or t>L.s[3]-.2 else (.7,0),brow=.3,seed=2)
    x,ph,wk=walk(t,b-1.0,b+.35,2080,1290,1.1); t>b-1.0 and char(g,WOR,x,1000,1.1,-1,t,L.on('BO',t),'up' if ph is not None else gs(t,[(0,'up'),(L.s[2]-.1,'shrug')]),mo(t,[(0,'o'),(L.s[2]-.1,'teeth')]),walk=ph,wk=wk,look=(.6,0),brow=1.3,sweat=1,seed=5)
    L.ui(g)
    if t<b: tag(g,400,170,'THE 1970s','#fff','#8a3f1e',100,pop(t,.35,m+.1),-.04)
@fx('jc_boom')
def _(L): m=L.seg(0,1); b=L.s[1]-.35; return [(.35,'pop'),(m,'fireworks'),(m+.2,'coin'),(m+1.0,'coin'),(m+1.8,'coin'),(b-.25,'crash'),(b+.1,'fire'),(b+1.4,'fire'),(L.s[3]+1.3,'fire')]
def ballot(g,x,y,a): paper(g,x+8,y-24,.9,.1,3)
@shot
def jc_calling(g,t,L):
    a=L.s[1]-.15; c=L.s[2]-.25; u=L.seg(1,1)-.1
    if t<a:
        L.cam(g,'boom',960,560,1.12); [factory(g,x,826,1.02,cc,t+i) for i,(x,cc) in enumerate(((210,'#6aa0c0'),(980,'#d8a040'),(1660,'#7ab070')))]
        char(g,JCY,760,1000,1.15,1,t,0,gs(t,[(0,'chin'),(.9,((-84,112),(66,-120))),(L.seg(0,1)-.1,((-84,112),(152,-6))),(L.seg(0,1)+.7,((-84,112),(140,40))),(L.seg(0,1)+1.1,((-84,112),(152,-10)))]),mo(t,[(0,'flat'),(.9,'grin')]),kf='point' if t>.9 else 'open',look=(0,-.6) if t<.9 else (.5,0),brow=.7,seed=2)
        char(g,WOR,1280,1000,1.08,-1,t,0,gs(t,[(0,'hip'),(L.seg(0,1)+.3,'chin')]),mo(t,[(0,'smile'),(L.seg(0,1)+.2,'flat')]),look=(.6,0),ang=.5 if t>L.seg(0,1)+.2 else 0,seed=5); char(g,dict(WOR,n='WO2',tc='#8a4a6a',hat=None,hair='bald',hc='#6a4a3a'),1570,1000,1.04,-1,t,0,gs(t,[(0,'down'),(L.seg(0,1)+.5,'shrug')]),mo(t,[(0,'smile'),(L.seg(0,1)+.3,'wavy')]),look=(.6,0),seed=7)
        if .85<t<1.7: k=P(t,.85); g.at(880,300,k); g.ell(0,0,46,50,'#fff2a8',6); g.rr(-20,42,40,26,4,'#8a90a0',5); ray(g,0,0,70,t,8,'#fff6b0'); g.rest()
        L.ui(g); return
    z,cx,cy=(1.0,960,540) if t<u else (1.5,1330,640); L.cam(g,'village',cx,cy,z)
    g.rr(140,860,760,230,6,'#a8743f',7); g.rr(110,836,820,40,6,'#c98f5a',7); g.rr(190,884,660,120,4,'#fffaf0',5); g.txt('JEAN CLAUDE FOR MAYOR',520,944,54,'#2f4170')
    for i in range(4): k=pop(t,a+.35+i*.24); k>0 and (g.at(240+i*186,250,k),g.rr(-76,-96,152,192,6,'#fffaf0',6),g.txt(str(1976+i*6),0,-52,48,K_),g.ln([(-38,-2),(38,66)],R_,16),g.ln([(38,-2),(-38,66)],R_,16),g.rest())
    char(g,JCY,520,846,1.05,1,t,0,gs(t,[(a,'up'),(a+.9,'open'),(u,'down')]),mo(t,[(a,'grin'),(a+1.0,'wavy'),(u,'sad')]),look=(0,0) if t<u else (.8,.2),seed=2)
    char(g,WIF,1190,1000,1.08,1,t,L.on('CA',t),gs(t,[(a,((-72,157),(96,30))),(u,((-60,96),(96,30))),(c,'clasp')]),mo(t,[(a,'smile'),(u,'grin')]),look=(-.6,-.2) if t<u-.3 else (.9,-.3),pf=ballot if t<u+.6 else None,brow=.6,lid=.2 if t>c else 0,seed=4)
    char(g,RIV,1520,1000,1.12,-1 if t>u-.4 else 1,t,0,gs(t,[(a,'hip'),(u+.3,'wave')]),mo(t,[(a,'smile'),(u+.3,'grin')]),look=(.4,0),seed=6); 
    if t>u: [ (lambda q:g.blob([(q[0],q[1]+22),(q[0]-22,q[1]-4),(q[0]-12,q[1]-20),(q[0],q[1]-8),(q[0]+12,q[1]-20),(q[0]+22,q[1]-4)],'#e86a9a',4))((1330+math.sin(t*2+i*2)*30+i*24,560-((t*90+i*60)%180))) for i in range(3)]
    L.ui(g)
@fx('jc_calling')
def _(L): a=L.s[1]-.15; return [(.85,'ding'),(L.seg(0,1)+.2,'buzz')]+[(a+.35+i*.24,'stamp') for i in range(4)]+[(L.seg(1,1)+.2,'harp')]
def stamper(g,x,y,a): stampo(g,x+4,y+30,.9)
@shot
def jc_office(g,t,L):
    m=L.seg(0,1); h=m+1.75; p=L.s[1]-.15; q=L.s[2]-.2; r=L.s[3]-.2
    if t<m-.1:
        L.cam(g,'lot',1180,560,1.2); x,ph,wk=walk(t,.1,2.4,300,1080,1.1); char(g,dict(JC,hair='bald'),x,960,1.0,1,t,0,'down' if ph is not None else 'up','grin',walk=ph,wk=wk,pn=lambda g,x,y,a:suitcase(g,x,y+118,.8,'#8a5a34'),seed=2); k=pop(t,.5,2.4); k and tag(g,1180,330,'COZY JOB THIS WAY →' if 0 else 'COZY JOB','#fff',G_,80,k,-.03); L.ui(g); return
    if p<t<q: z,cx,cy=1.75,1370,700
    else: z,cx,cy=(1.0,960,540) if t<p else (1.2,1060,600) if t<r else (1.45,860,640)
    L.cam(g,'bxl',cx,cy,z); oldpc(g,1340,955,1.12); cobweb(g,1204,742,.8); cobweb(g,1206,956,.9,1,-1.57); plant(g,1330,722,1.0) if 0 else None
    sq=lambda a:max(0,1-abs(t-a)/.14)*70; hy=lambda: 40+sq(m+.95)+sq(h+.95)
    char(g,JC,700,985,1.15,1,t,L.on('FR',t),((-60,96),(96,hy())) if t<p else gs(t,[(p,'clasp'),(r,((-150,-62),(96,64))),(L.e[3]+.1,'clasp')]),mo(t,[(0,'flat'),(m+1.0,'grin'),(m+1.7,'flat'),(h+1.0,'grin'),(p,'smile')]),pf=stamper if t<p else None,look=(.4,.5) if t<p else (.7,-.1) if t<r else (-.5,0),kn='point' if r<t<L.e[3]+.1 else 'open',brow=.4,seed=2)
    x,ph,wk=walk(t,q-.9,q+.25,2060,1120,1.08); t>q-.9 and char(g,ASI,x,985,1.08,-1,t,L.on('LU',t),((-72,157),(98,4)),mo(t,[(0,'smile'),(L.e[3]-.3,'flat')]),walk=ph,wk=wk,pf=lambda g,x,y,a:phone2(g,x+6,y-22,1.1,.1),look=(.6,-.1),seed=5)
    desk(g,400,850,700,300,'#8a5a34'); stack(g,500,842,20,150,3,0,t); 
    if t<p: 
        for a0,l in ((m,'U.S. TECH'),(h,'A.I.')):
            if a0-.1<t<a0+1.72: k=back((t-a0+.1)/.25); g.at(880,846,k); g.rr(-130,-10,260,16,2,'#fff',5); g.rest()
        L.ui(g)
        for a0,l in ((m,'U.S. TECH'),(h,'A.I.')):
            if a0-.1<t<(a0+1.72 if a0==m else p): k=back((t-a0+.1)/.25); g.at(1500,330,k,None,.04); g.rr(-250,-190,500,380,8,'#fffaf0',8); g.txt(l,0,-100,84,K_); [g.ln([(-190,-20+i*44),(190-(i%2)*80,-20+i*44)],'#c8c0b0',8) for i in range(4)]; stampmark(g,0,50,'NON!',t,a0+.95,R_,120); g.rest()
        return
    L.ui(g)
    if p<t<q: tag(g,960,170,'SINCE 2004','#fff',K_,84,pop(t,p+.3,q-.1),-.02)
@fx('jc_office')
def _(L): m=L.seg(0,1); h=m+1.75; return [(.1,'steps2'),(.5,'pop'),(m-.05,'whoosh'),(m+.95,'stamp'),(h-.05,'whoosh'),(h+.95,'stamp'),(L.s[1]+.15,'creak2'),(L.s[2]-.9,'steps2'),(L.s[2]-.25,'ding'),(L.e[3]+.05,'flutter')]
@shot
def jc_future(g,t,L):
    b=L.s[1]-.35; z,cx,cy=(1.0,960,540) if t<b else (1.75,700,600); L.cam(g,'bxl',cx,cy,z); k=eo((t-.15)/.6); g.at(1290,470)
    g.rr(-330,-270,660,540*k+20,6,'#cfe4f4',7); g.c.save(); g.c.new_path(); g.c.rectangle(-326,-266,652,540*k+12); g.c.clip(); g.txt('EUROPE 2076',0,-206,86,'#1f3a8a'); [g.ln([(-300,-150+i*44),(300,-150+i*44)],(1,1,1,.8),3) for i in range(9)]
    [g.rr(-280+i*116,200-h,84,h,2,None,5,ink=C('#1f3a8a')) for i,h in enumerate((150,230,190,280,120))]; [g.ln([(-300,200),(300,200)],'#1f3a8a',6)]; g.txt('(no computers)',0,240,40,'#1f3a8a'); g.c.restore(); [g.rr(-350,q-14,700,28,12,'#a8743f',6) for q in (-270,-250+540*k+20)]; g.rest()
    char(g,JC,700,985,1.15,1,t,L.on('FR',t),gs(t,[(0,'hip'),(.6,((-84,112),(150,-20))),(L.seg(0,1)-.1,'up'),(b,'clasp'),(L.s[1]+.5,'open')]),mo(t,[(0,'smile'),(.8,'grin'),(b,'smile'),(L.e[1]-.2,'grin')]),look=(.8,-.2) if t<L.seg(0,1) else (0,0),brow=.4,seed=2); L.ui(g)
    if t>L.s[1]+1.0: tag(g,1400,300,'136','#fff',R_,170,pop(t,L.s[1]+1.0),.04)
@fx('jc_future')
def _(L): return [(.15,'flutter'),(L.seg(0,1),'harp'),(L.s[1]+1.0,'pop')]
# ------------------------------------------------------------- 2 CATHERINE
def wallet(c): return lambda g,x,y,a:(g.rr(x-44,y-46,92,66,8,c,5),g.ln([(x-44,y-22),(x+48,y-22)],w=4),g.rr(x-30,y-66,60,24,2,'#8fd08a',4))
def pockets(g,x,y,s,f): [g.blob([(x+q*f*s,y),(x+(q-22)*f*s,y+34*s),(x+(q-4)*f*s,y+58*s),(x+(q+16)*f*s,y+34*s)],'#fff',4) for q in (-46,58)]
@shot
def ca_imf(g,t,L):
    m=L.seg(0,1)-.05; a=L.s[1]-.15; b=L.s[2]-.15; c=L.s[3]-.12; d=L.s[4]-.2
    if t<a:
        z=1.0 if t<m else 1.35; L.cam(g,'imf',960 if t<m else 1010,540 if t<m else 600,z)
        char(g,CAT,820,985,1.15,1,t,0,gs(t,[(0,'open'),(.9,((-84,112),(120,16))),(m,((-84,112),(126,20))),(m+.55,'chest')]),mo(t,[(0,'smile'),(.8,'grin')]),pf=wallet('#8a5a34') if .85<t<m+.55 else None,look=(0,0),seed=3)
        x=1240; char(g,MINS[0],x,985,1.1,-1,t,0,gs(t,[(0,'down'),(m+.1,((-72,157),(128,30))),(m+.7,'shrug')]),mo(t,[(0,'smile'),(m,'o'),(m+.7,'sad')]),look=(.7,0),brow=1.0 if t>m else 0,seed=5); L.ui(g)
        if t<m: tag(g,430,200,'CATHERINE','#fff','#2f7f6a',98,pop(t,.45,m-.1),-.04)
        return
    z,cx,cy=(1.0,960,540) if t<b else (1.55,870,600) if t<c else (1.6,420,600) if t<d else (1.0,960,540); L.cam(g,'imf',cx,cy,z)
    char(g,CAT,400,985,1.12,1,t,L.on('CL',t),gs(t,[(a,'hip'),(a+1.2,'open'),(L.s[1]+2.6,'chest'),(b,'hip'),(c,'open'),(d,'chest')]),mo(t,[(a,'smile'),(c,'grin')]),look=(0,0) if t<b else (.7,0),seed=3)
    for i in range(5):
        x,ph,wk=walk(t,L.s[1]+1.7+i*.16,L.s[1]+3.7+i*.16,2080+i*90,850+i*236,1.0); 
        if t<L.s[1]+1.7+i*.16: continue
        hand_=[psign(['ONE','TWO','SIX','NINE','LAST'][i])] ; ps='down' if ph is not None else gs(t,[(0,'down'),(b if i==0 else d+.05*i,'shrug' if i else 'open')]); char(g,MINS[i],x,985,1.0,-1,t,L.on('PA',t) if i==0 else 0,ps,mo(t,[(0,'wavy'),(d,'sad')]),walk=ph,wk=wk,look=(.6,0),brow=.8,seed=i); ph is None and pockets(g,x,985-MINS[i].get('leg',150)-16,1.0,-1)
    L.ui(g)
    if t<b: tag(g,960,190,'15 COUNTRIES','#fff',K_,92,pop(t,L.s[1]+3.0,b-.1),-.02)
    if t>d: stampmark(g,1300,330,'ALL BANKRUPT',t,L.s[4]+.45,R_,120,-.06)
@fx('ca_imf')
def _(L): return [(.45,'pop'),(.9,'pop'),(L.seg(0,1)+.45,'coin'),(L.s[1]+1.7,'steps'),(L.s[1]+3.0,'pop'),(L.s[4]+.45,'stamp'),(L.s[4]+.6,'womp')]
def cheque(g,x,y,a): g.at(x+236,y-10,1,None,-.05); g.rr(-250,-110,430,210,6,'#e4f4e0',7); g.txt('TAXPAYERS PAY:',-226,-66,38,'#2f6f4a',al=0); g.txt('€ BILLIONS',-36,8,76,K_); g.ln([(-40,66),(150,66)],w=4); g.blob([(-10,62),(20,40),(50,66),(90,44),(130,60)],None,4,close=False); g.rest()
def ribbon_(g,x,y): g.blob([(x,y),(x-54,y-44),(x-66,y+4)],R_,5); g.blob([(x,y),(x+54,y-44),(x+66,y+4)],R_,5); g.ell(x,y,13,13,R_,5)
@shot
def ca_ngo(g,t,L):
    a=L.s[1]-.15; m=L.seg(1,1)-.1; b=L.s[2]-.15; c=L.s[3]-.12
    if t<a:
        L.cam(g,'imf',960,560,1.12); char(g,CAT,760,985,1.15,1,t,0,gs(t,[(0,((-84,112),(110,60))),(L.seg(0,1)+1.6,((-110,-60),(110,60)))]),'grin',seed=3,pf=cheque); L.ui(g); tag(g,960,170,'CHARITY','#fff',G_,96,pop(t,.5,a-.1),-.03); return
    z,cx,cy=(1.0,960,540) if t<b else (1.75,560,740) if t<c else (1.4,1240,620); L.cam(g,'savanna',cx,cy,z)
    for i,(x,y,cc) in enumerate(((1080,860,'#f4f4f4'),(1560,850,'#2f5a4a'),(1330,1000,'#c8b48c'),(1790,1010,'#4a5a7a'))):
        k=cl((t-m-.0-i*.18)/.5); k>0 and (rover(g,lerp(2400+i*100,x,eo(k)),y,.86,cc,-1))
    if t>m+.5: [char(g,ch,x,1000,1.0,-1,t,L.on('RE',t) if i==0 else 0,gs(t,[(0,'down'),(m+1.0+i*.1,'up' if i else 'hip'),(b,'hip'),(c,'chin' if i==0 else 'hip')]),mo(t,[(0,'grin'),(c,'flat')]),walk=None,look=(.6,0),seed=5+i) for i,(ch,x) in enumerate(((DIR,lerp(1950,1010,ease((t-m-.5)/.6))),(DIR2,lerp(2150,1180,ease((t-m-.6)/.6)))))]
    well(g,330,960,.95); char(g,KID,610,1000,1.3,1 if t>c-.2 or t<b else 1,t,L.on('KI',t),gs(t,[(a,((-44,96),(50,96))),(m,((-44,96),(50,96))),(b,((-90,20),(60,70)))]),mo(t,[(a,'smile'),(m+.4,'o'),(b,'flat')]),look=(-.7,0) if t<m else (.8,-.2),pn=lambda g,x,y,a:(g.poly([(x-24,y+16),(x+24,y+16),(x+18,y+62),(x-18,y+62)],'#8a90a0',4),g.ln([(x-22,y+16),(x,y-6),(x+22,y+16)],w=4)) if t<b else None,seed=4,brow=.6)
    L.ui(g)
@fx('ca_ngo')
def _(L): m=L.seg(1,1); return [(.5,'pop'),(L.seg(0,1)+.4,'coin'),(L.seg(0,1)+1.0,'coin'),(L.s[1]-.1,'birds'),(m-.1,'engine'),(m+.9,'carhorn2'),(L.e[3]+.02,'wind2')]
@shot
def ca_bank(g,t,L):
    m=L.seg(0,1); b=L.s[1]-.15; c=L.s[2]-.15; e=L.seg(2,1)-.1
    HITS=[(m+2.0,1420,560,.5),(c+.45,1560,200,.2),(c+.85,1740,640,.3),(c+1.2,1120,170,.1),(e+.35,790,190,.0),(e+.75,1290,640,.6),(e+1.15,310,360,.2)]
    z,cx,cy=(1.0,960,540) if t<m+.1 or t>c else (1.25,1180,470) if t<b else (1.55,650,600); L.cam(g,'ecb',cx,cy,z)
    fr=.18
    thr=[h[0]-fr for h in HITS]; near=min((t-h for h in thr if t>=h),default=9); wind=any(0<h-t<.3 for h in thr)
    ps=((-84,112),(80,-30)) if wind else ((-84,112),(150,-20)) if near<.25 else None
    char(g,CAT,620,985,1.15,1,t,L.on('CL',t),ps or gs(t,[(0,'open'),(m,((-84,112),(100,20))),(b,'chin'),(L.s[1]+.4,'open'),(c,((-84,112),(100,20)))]),mo(t,[(0,'smile'),(b,'wavy'),(c,'flat'),(e,'teeth')]),look=(.8,-.2) if t<b or t>c else (0,0),brow=1.0 if t>b else .2,sweat=t>c,seed=3,pf=(lambda g,x,y,a:dart(g,x+30,y-8,.8,3.14)) if (m-.2<t<b or c<t) and near>.2 else None)
    for h,x,y,a in HITS:
        if t>h: q=math.exp(-(t-h)*9)*math.sin((t-h)*70)*.3; dart(g,x,y,1.0,2.6+a+q)
        elif t>h-fr: u=1-(h-t)/fr; dart(g,lerp(760,x,u),lerp(620,y,u)-math.sin(u*3.14)*60,1.0,2.9)
    L.ui(g)
@fx('ca_bank')
def _(L):
    m=L.seg(0,1); c=L.s[2]-.15; e=L.seg(2,1)-.1; H_=[m+2.0,c+.45,c+.85,c+1.2,e+.35,e+.75,e+1.15]; return [(.3,'fanfare2'),(m,'ding')]+[x for i,h in enumerate(H_) for x in ((h-.2,'whoosh'),(h,'window' if i in(6,) else 'boing' if i in(2,4) else 'clack'))]
@shot
def ca_exit(g,t,L):
    sh=6 if t<L.s[1]+.2 else 2.5; b=L.s[1]-.12; c=L.s[2]-.12; d=L.s[3]-.2; z,cx=(1.1,960) if t<b else (1.5,640) if t<c else (1.5,1200) if t<d else (1.25,760); L.cam(g,'ecb',cx,560 if z<1.2 else 600,z,sh,t)
    P_=[(1000,40),(960,150),(1030,240),(980,350),(1050,460),(1000,600)]; n=2+int(4*cl(t/2.2)); g.ln(P_[:n],INK,9); n>3 and g.ln([(1030,240),(1120,300),(1150,380)],INK,7); n>4 and g.ln([(980,350),(900,420),(880,520)],INK,7)
    out=t>L.e[3]+.05; x=620-max(0,t-L.e[3]-.05)*760; dn=t>=d-.02
    char(g,dict(CAT,shades=1,glasses=None,hat=KLH) if dn else CAT,x,985,1.15,-1 if out else 1,t,L.on('CL',t),'down' if out else gs(t,[(0,'chin'),(b,'cheer'),(L.s[1]+1.0,'chest'),(d,((-72,157),(110,14))),(L.s[3]+.5,((-72,157),(140,40)))]),mo(t,[(0,'flat'),(b,'o'),(d,'grin')]),walk=t*11 if out else None,look=(.7,0) if not out else (0,0),brow=1.2 if b<t<d else .3,seed=3,pn=(lambda g,x,y,a:suitcase(g,x,y+118,.95,R_)) if dn else None)
    xx,ph,wk=walk(t,-.3,.7,1700,1190,1.1); char(g,ASI,xx,985,1.08,-1,t,L.on('LU',t),'up' if ph is not None or t<c-.4 else gs(t,[(0,'up'),(c,'shrug'),(d+.6,'plead')]),mo(t,[(0,'teeth'),(d+.6,'o')]),walk=ph,wk=wk,look=(.6,0),brow=1.4,sweat=1,seed=5)
    g.rect(0,0,W,H,(1,.1,.1,.10+.10*math.sin(t*9))); r=R(int(t*12)); [g.rect(r.random()*W,((i*173+t*900)%1200)-60,9,9,(.8,.8,.82,.9)) for i in range(26)]; L.ui(g)
@fx('ca_exit')
def _(L): return [(0,'quake'),(0,'alarm'),(1.9,'alarm'),(L.s[3]-.2,'boing'),(L.e[3]+.05,'steps2')]
# ------------------------------------------------------------- 3 ALEXANDROS
CROWD=[MEG,TIA,DAU,dict(TIA,n='T2',hair='bald',tc='#4f86c0'),INT,dict(DAU,n='D2',hc='#2a1c20',tc='#f08a24')]
def crowd(g,t,up,talk): 
    for i,(ch,x,l) in enumerate(((CROWD[1],200,'ENOUGH'),(CROWD[2],470,'NO CUTS'),(CROWD[3],1230,None),(CROWD[4],1500,'NEIN' if 0 else 'NO WAY'),(CROWD[5],1760,'STOP'))): char(g,ch,x,950-(i%2)*20,.94,1 if x<900 else -1,t,talk*.7,((-74,146),(120,-60+math.sin(t*9+i)*16)),'teeth' if up else 'flat',seed=i,ang=.7,pf=psign(l,['#1f3fa8',R_,G_,K_][i%4],230,112,58) if l else None)
@shot
def al_protest(g,t,L):
    m=L.seg(0,1); c=m+1.75
    if t<c:
        L.cam(g,'super70',960,560,1.1); q=t>m+.2; char(g,ALC,900,985,1.12,1,t,0,gs(t,[(0,((10,58),(118,34))),(.8,((34,40),(122,58))),(1.3,((10,58),(118,34))),(m,'up')]),mo(t,[(0,'smile'),(m+.1,'o')]),look=(.5,.4) if t<m else (0,0),brow=1.2 if q else .2,seed=1); g.rr(420,850,1100,320,6,'#3f7fc0',7); g.rr(390,816,1160,48,6,'#f8f0dc',7); till(g,1180,822,1.05)
        if t<m: [g.rr(448+((i*150+t*95)%560),752,44,66,8,['#d9483b','#58b368','#f3c93a','#4f86c0'][i],5) for i in range(4)]
        if q: g.rect(-40,-40,W+80,H+80,(.08,.08,.18,.42)); k=cl((t-m-.2)/.25)
        L.ui(g); t<m and tag(g,960,190,'ALEXANDROS','#fff','#3f7fc0',98,pop(t,.45,m-.1),-.03); stampmark(g,960,430,'CRISIS',t,m+.25,R_,210); return
    n1=L.s[2]-.1; k1=L.s[1]-.15; k2=L.s[3]-.15; n2=L.s[4]-.1; nz=(n1<=t<k2) or t>=n2; z,cx,cy=(1.0,960,540) if t<k1 else (1.5,640,600) if t<n1 or k2<=t<n2 else (1.6,960,520); L.cam(g,'athens',cx,cy,z); crowd(g,t,t>k1,L.on('PD',t))
    char(g,MEG,610,1000,1.1,1,t,L.on('KI',t),gs(t,[(0,((-72,157),(96,-10)))]),'teeth',pf=mega,ang=.6,look=(.4,0),seed=9)
    j=abs(math.sin(t*8))*16 if nz else 0; char(g,ALX,960,1010-j,1.2,1,t,L.on('PD',t),((-114,-90 if nz else 40),(124,-50)),'teeth',ang=.9,pf=psign('NO',R_,300,150,120),seed=1); L.ui(g)
@fx('al_protest')
def _(L): m=L.seg(0,1); return [(.45,'pop'),(.8,'beep'),(1.5,'beep'),(m+.25,'stamp'),(m+.3,'sting2'),(m+1.75,'crowdfx'),(L.s[2]-.05,'crowdno'),(L.s[4]-.05,'crowdno')]
@shot
def al_council(g,t,L):
    f=L.seg(0,1)-.1; b=L.s[1]-.15; c=L.s[2]-.45; z,cx,cy=(1.0,960,540) if t<b else (1.5,1330,580) if t<c else (1.3,790,480); L.cam(g,'council',cx,cy,z)
    char(g,ALS,560,985,1.15,1,t,L.on('PD',t),gs(t,[(0,'open'),(1.8,((-60,96),(92,50))),(c,((-60,96),(58,14)))]),mo(t,[(0,'grin'),(c,'smile')]),pf=frappe if t<c else None,look=(0,0) if t<b else (.7,0) if t<c else (.6,-.9),brow=.7,seed=1)
    char(g,MINS[1],990,975,1.02,-1,t,0,'clasp',mo(t,[(0,'smile'),(L.e[2]-.1,'flat')]),look=(.6,0),seed=4); char(g,MAYR,1330,975,1.08,-1,t,L.on('MU',t),gs(t,[(0,'clasp'),(b,((-60,96),(130,40))),(L.e[1]+.1,'clasp')]),mo(t,[(0,'smile'),(L.e[2]-.2,'flat')]),look=(.6,0),seed=6); char(g,MINS[4],1640,975,1.02,-1,t,0,'clasp',mo(t,[(0,'flat')]),look=(.6,0),seed=7)
    g.rr(330,860,1500,330,8,'#8a5a34',7); g.rr(290,830,1580,46,8,'#a8743f',7); [paper(g,x,822,.9,.3+1.2*0,3) if 0 else g.rr(x-60,812,120,16,2,'#fff',4) for x in (940,1160,1400,1620)]; 
    if t<b: g.at(1390,856) ; g.rest()
    if t>c+.35: k=P(t,c+.35); [g.ell(x,y,r_,r_*.9,'#fff',5) for x,y,r_ in ((800,430,12),(850,400,20))]; g.at(1040,270,k); g.blob([(-230,10),(-200,-110),(-60,-150),(100,-150),(220,-90),(236,30),(170,130),(10,150),(-150,130)],'#fff',7); budgie(g,0,-14,1.15,t); g.rest()
    L.ui(g)
    if f<t<b: tag(g,960,210,'1 MEETING','#fff',R_,96,pop(t,f+.1),-.03)
@fx('al_council')
def _(L): return [(.2,'gavel'),(L.seg(0,1),'pop'),(L.s[2]-.1,'pop'),(L.s[2]+.25,'chirp'),(L.e[2]+.1,'chirp')]
@shot
def al_park(g,t,L):
    m=L.seg(0,1); land=m+1.35; a=L.s[1]-.15; b=L.s[2]-.15; c=L.s[3]-.25
    if t<a:
        z,cx,cy=(1.55,700,560) if t<m-.1 else (1.0,960,540); L.cam(g,'lot',cx,cy,z); y=lerp(690,1000,ease((t-m-.3)/1.0)) if t>m-.1 else 900+math.sin(t*2)*6; hang=t<land; sw=math.sin(t*2.4)*.05 if hang else 0; x=700
        g.at(x,y-1200,1); g.rest()
        if t<land+.5: up=0 if hang else (t-land)*900; g.ln([(x+math.sin(sw)*-800,-60),(x-8,y-318-up)],INK,16); g.ln([(x+math.sin(sw)*-800,-60),(x-8,y-318-up)],'#8a90a0',8); g.at(x-8,y-318-up); g.ln([(0,0),(0,34),(-20,50),(-34,34)],INK,18,True); g.ln([(0,0),(0,34),(-20,50),(-34,34)],'#f3c93a',9,True); g.rest()
        char(g,ALS,x,y,1.12,1,t,0,gs(t,[(0,'shrug'),(1.4,((-60,96),(58,14))),(m-.1,'open'),(land+.1,'hip')]),mo(t,[(0,'smile'),(m,'grin')]),rot=sw,look=(0,0) if t<land else (.7,-.2),seed=1); L.ui(g)
        if t>land: tag(g,1000,200,'PARKED','#fff','#1f5fc8',110,pop(t,land+.1),-.03)
        return
    z,cx,cy=(1.0,960,540) if t<b else (1.5,1130,600) if t<c else (1.65,790,580); L.cam(g,'parl',cx,cy,z)
    vt=lambda i:((-74,146),(100,-110 if math.sin((t-a)*7.5-1.2)>0 else 30)) if a+.5<t<b-.2 else None
    for i,(ch,x) in enumerate(((MINS[2],180),(MINS[3],450),(MINS[0],1440),(MINS[1],1710))): char(g,ch,x,1000,1.0,1 if x<900 else -1,t,0,vt(i) or 'clasp','flat',seed=i,look=(.3,0))
    char(g,ALS,790,1010,1.12,1,t,L.on('PD',t),vt(9) or gs(t,[(0,'clasp'),(c,'chest'),(L.s[3]+.4,'shrug')]),mo(t,[(0,'grin'),(c,'o'),(L.s[3]+.3,'smile')]),look=(0,0) if t<b else (.8,0),lid=.45 if a<t<b else 0,brow=1.0 if t>c else .2,seed=1); char(g,COL,1130,1000,1.06,-1,t,L.on('CA',t),vt(3) or gs(t,[(0,'clasp'),(b,((-60,96),(106,30))),(c+.9,'chin')]),mo(t,[(0,'smile'),(c+.6,'flat')]),look=(.7,0),pf=sheet_ if b<t<c+.9 else None,seed=6)
    P_=[(q*20-20,872+((q*20-980)/200)**2*2.2) for q in range(0,100,4)]; g.poly(P_+[(1960,1100),(-20,1100)],'#b9804f',7); [stack(g,x,874,n,110,x) for x,n in ((960,18),(320,6),(1580,7))]; [g.rr(x-8,820,16,50,4,'#2b2b33',3) or g.ell(x,812,15,17,'#4a4f5c',4) for x in (600,1290)]; L.ui(g)
@fx('al_park')
def _(L): m=L.seg(0,1); a=L.s[1]-.15; return [(.1,'creak2'),(m,'winch'),(m+1.35,'boom'),(m+1.45,'pop'),(a,'whoosh')]+[(a+.75+i*.838,'gavel1') for i in range(3)]+[(L.s[3]-.25,'boing')]
def bpass(g,x,y,k):
    if k<=0: return
    g.at(x,y,k,None,-.05); g.rr(-330+10,-150+12,660,300,20,(0,0,0,.3),0); g.rr(-330,-150,660,300,20,'#fff',8); g.rr(-330,-150,660,76,20,'#3f7fc0',8); g.txt('BRUSSELS   ATHENS',-10,-110,48,'#fff'); g.txt('PASSENGER: ALEXANDROS',-290,-30,38,K_,al=0); g.txt('PAID BY:',-290,70,54,'#7a7a88',al=0); g.txt('YOU',110,68,110,R_); g.rest()
@shot
def al_beach(g,t,L):
    m=L.seg(0,1)-.1; a=L.s[1]-.15; b=L.s[2]-.15; d=L.s[4]-.05
    if t<m:
        L.cam(g,'rainstop',900,600,1.2); char(g,ALS,860,985,1.12,1,t,0,gs(t,[(0,'hug'),(1.0,((-60,60),(96,54)))]),mo(t,[(0,'teeth'),(1.2,'sad')]),look=(0,-.5),brow=.8,seed=1); L.ui(g); [g.ln([((i*137+t*300)%2000,(i*89+t*1500)%1150),((i*137+t*300)%2000+10,(i*89+t*1500)%1150+44)],(.75,.88,1,.75),4) for i in range(90)]; return
    z,cx,cy=(1.0,960,540) if t<b else (1.35,960,640) if t<d else (1.5,840,660); L.cam(g,'greek',cx,cy,z); umbrella(g,480,1030,1.55,'#3f8fd0'); hh=gs(t,[(0,((-60,96),(110,14))),(L.s[2]+.6,((-60,96),(110,-116))),(d+.5,((-60,96),(110,14)))])
    ch=dict(ALS,shorts=True,pc='#f3c93a',shades=1); char_=lambda: chill(g,ch,780,1030,t,1.12,0,hh,mo(t,[(0,'smile'),(L.s[2]+.6,'grin')]),R_,look=(.3,0),pf=beer if t>d+.45 or t<b-.0 and 0 else None,seed=1); char_()
    x,ph,wk=walk(t,L.s[3]-1.0,L.s[3]+.1,2080,1230,1.05); t>L.s[3]-1.0 and char(g,dict(FAW,n='WTR',hair='side',hc='#2a2024',must='#2a2024',skin='#cf9468'),x,1000,1.06,-1,t,L.on('PB',t),'down' if ph is not None else gs(t,[(0,((-72,157),(120,20))),(d+.5,'up')]),'grin',walk=ph,wk=wk,look=(.6,.1),pf=beer if t<d+.45 else None,seed=5)
    L.ui(g); a<t<b and bpass(g,1370,330,P(t,a)); stampmark(g,560,230,'APPROVED!',t,L.s[4]+.05,G_,160,-.07)
@fx('al_beach')
def _(L): m=L.seg(0,1)-.1; return [(0,'rainshort'),(m,'waves'),(m+.02,'steeldrum'),(L.s[1]-.1,'pop'),(L.s[1]+1.0,'coin'),(L.s[2]+.6,'ding'),(L.s[3]-1.0,'steps2'),(L.s[4]+.05,'stamp'),(L.s[4]+.15,'gavel')]
# ------------------------------------------------------------- 4 AUGUSTO
@shot
def au_family(g,t,L):
    a,b,c,d,e,f=[L.s[i]-.15 for i in range(1,7)]; f-=.4; z,cx,cy=(1.0,960,540) if t<a else (1.2,860,560) if t<b else (1.7,820,560) if t<c else (1.2,860,560) if t<d else (1.7,820,560) if t<e else (1.2,860,560) if t<f else (1.75,820,570); L.cam(g,'salotto',cx,cy,z)
    # toy train on the floor
    if t<d: [ (g.at(980+(t-L.s[2]-.2)*300-i*118,862,1.0),g.rr(-50,-54,100,40,6,['#3a3a44','#8a2a2a','#2f5a4a'][i],5),(g.rr(-46,-88,40,38,4,'#5a5a68',5),g.rr(20,-84,18,32,3,'#3a3a44',5)) if i==0 else None,[g.ell(q,-10,13,13,'#c8ccd4',4) for q in (-28,28)],g.rest()) for i in range(3)]
    look=(0,0)
    if t>f: look=(math.sin((t-f)*5)*1.1 if t<L.s[6] else 0,0)
    elif b<t<b+.5 or d<t<d+.5: look=(-.8,-.1)
    char(g,AUG,820,985,1.15,1,t,L.on('BO',t),gs(t,[(0,'hip'),(.6,'open'),(L.seg(0,1),'chest'),(a,'hip'),(b,'clasp'),(d,'clasp'),(L.s[4]+.6,((-84,112),(120,40))),(e,'clasp'),(f,((-60,60),(58,14)))]),mo(t,[(0,'smile'),(L.seg(0,1),'grin'),(a+.8,'wavy'),(d,'flat'),(f,'wavy')]),look=look,brow=0 if t<a else .9,sweat=t>a+.5,seed=4)
    L.ui(g); t<a and tag(g,1100,210,'AUGUSTO','#fff','#5a7a3a',104,pop(t,.45,a-.15),-.04) if 0 else (tag(g,820,200,'AUGUSTO','#fff','#5a7a3a',104,pop(t,.45,a-.15),-.04) if t<a else None)
@fx('au_family')
def _(L): return [(.45,'pop'),(L.s[2]+.1,'toot'),(L.s[4]-.2,'gulp'),(L.s[6]-.55,'creak2')]
@shot
def au_party(g,t,L):
    m=L.seg(0,1); b=L.s[1]-.2; k=ease((t-b)/.55); z=lerp(1.95,1.0,k); L.cam(g,'palazzo',960,lerp(497,540,k),z); 
    bn=back((t-.2)/.4); g.at(960,330,1); g.rest()
    # fresh banner hides the old facade until the camera pulls back
    g.rr(430,150,1060,700,10,'#58c0a8',7) if k<=.02 else None
    if k<=.02: star_=[g.poly([(960,400),(960+math.cos(i*.524+t*.1)*700,400+math.sin(i*.524+t*.1)*700),(960+math.cos(i*.524+.26+t*.1)*700,400+math.sin(i*.524+.26+t*.1)*700)],(1,1,1,.16),0) for i in range(12)]
    g.c.save(); g.c.new_path(); g.c.rectangle(0,-200,W,890); g.c.clip()
    char(g,AUG,960,800,.98,1,t,0,gs(t,[(0,((6,44),(140,30))),(m,'cheer'),(b,'cheer')]),'grin',seed=4); g.c.restore()
    balcfront(g); q=P(t,m-.05) if t>m-.05 else 0
    if q>0: g.at(960,646,q*.86); g.rr(-250,-62,500,124,16,'#fff',7); g.ell(-170,0,44,44,R_,6); g.txt('NEW',-170,2,40,'#fff'); g.txt('FRESH ITALY',50,2,58,G_); g.rest()
    for i,(x,y) in enumerate(((660,250),(720,330),(1200,330),(1260,250))): yy=y+math.sin(t*2+i)*10; g.ln([(x,yy+50),(x+6,yy+230)],w=4); g.ell(x,yy,42,52,['#d9483b','#fff','#58b368','#ffcf3a'][i],5)
    if k>.0: [folk(g,60+i*106,1120+(i%3)*24,.92,i) for i in range(18)]
    L.ui(g); k<.02 and confetti(g,t,26)
@fx('au_party')
def _(L): return [(.05,'fanfare'),(L.seg(0,1)-.05,'pop'),(L.s[1]-.2,'whoosh'),(L.s[1]+.15,'boom'),(L.s[1]+.15,'crowdfx2')]
def ruspaper(g,x,y,a):
    g.at(x+92,y-58,1,None,.03); g.rr(-92,-120,184,226,4,'#fff',6); [g.txt(l,0,-84+i*42,31,'#2f4170','Nunito Black') for i,l in enumerate(('Я ЗА МИР','И ГАЗ','И ЕЩЁ ГАЗ','СПАСИБО','ЖДУ ЧЕК'))]; g.rest()
@shot
def au_speech(g,t,L):
    m=L.seg(0,1); b=L.s[1]-.15; c=L.s[2]-.15; d=L.s[3]-.3; z,cx,cy=(1.0,960,540) if t<b else (1.5,800,580) if t<c else (1.3,1080,580) if t<d else (1.65,800,570); L.cam(g,'parl',cx,cy,z)
    char(g,AUG,700,1010,1.15,1,t,L.on('BO',t),gs(t,[(0,'open'),(m,'up'),(b,((-84,112),(116,40))),(L.s[1]+.8,((14,66),(116,40))),(c,((-84,112),(116,40)))]),mo(t,[(0,'smile'),(m,'grin'),(c,'flat'),(L.s[3]-.05,'smile')]),look=(0,0) if t<c else (.8,0) if t<d else (0,0),sweat=t>c,brow=.9 if t>c else .3,pf=ruspaper if t>b else None,seed=4)
    t>b and char(g,COL,1330,1000,1.08,-1,t,L.on('CA',t),gs(t,[(0,'clasp'),(c,'point'),(d+1.2,'chin')]),mo(t,[(0,'smile'),(c-.3,'flat')]),kf='point' if c<t<d+1.2 else 'open',look=(.8,0),brow=.8,seed=6)
    if m-.1<t<b: k=P(t,m-.1); eumap(g,1300,900,1.5*k)
    P_=[(q*20-20,896+((q*20-980)/200)**2*2.0) for q in range(0,100,4)]; g.poly(P_+[(1960,1100),(-20,1100)],'#b9804f',7); g.rr(980,846,16,54,4,'#2b2b33',3); g.ell(988,836,16,18,'#4a4f5c',4); L.ui(g)
    if t<m-.1: tag(g,1330,540,'PEACE PLAN','#fff',G_,96,pop(t,L.s[0]+1.9,m-.2),.03)
@fx('au_speech')
def _(L): m=L.seg(0,1); return [(L.s[0]+1.9,'pop'),(m-.1,'tada'),(L.s[1]-.1,'flutter'),(L.s[3]-.3,'gulp')]
@shot
def au_phone(g,t,L):
    a=L.s[0]-.15; b=L.s[1]-.3; c=L.s[2]-.15; z,cx,cy=(1.25,980,620) if t<a else (1.5,800,580) if t<b else (1.85,780,540) if t<c else (1.2,900,570); L.cam(g,'augoff',cx,cy,z); up=t>a; rg=math.sin(t*60)*.05 if not up else 0
    char(g,AUG,780,985,1.15,1,t,L.on('BO',t),gs(t,[(0,'hip'),(a-.12,((-84,112),(66,-28))),(b,((-84,112),(66,-28)))]),mo(t,[(0,'smile'),(a,'grin'),(b,'teeth'),(L.s[1],'wavy'),(c+.3,'smile')]),look=(.8,.3) if t<a else (.4,0) if t<b else (0,0),brow=.4 if t<b else 1.3,sweat=t>b,pf=recv() if up else None,seed=4)
    desk(g,520,860,980,300,'#6a4326'); g.at(1200,852,1,None,rg); rphone(g,0,0,1.25,R_,not up); g.rest(); not up and [g.ln([(1200+q*110,700),(1200+q*150,660)],R_,10) for q in (-1,1)]; g.rr(640,800,20,60,3,'#c8ccd8',4); g.ln([(650,804),(650,700)],w=6); g.rr(652,700,90,56,2,'#fff',4); [g.rect(654,719+i*18-18+1,86,18,cc) for i,cc in enumerate(('#ffffff','#2f5fb8','#d9483b'))]; g.rr(652,700,90,56,2,None,4)
    L.ui(g)
@fx('au_phone')
def _(L): return [(0,'ring'),(L.s[0]-.15,'clack'),(L.s[1]-.3,'scratch2'),(L.s[2]+.6,'womp')]
# ------------------------------------------------------------- 5 FAUSTO
def bfast(g,x,y,a): g.ell(x+10,y-12,92,14,'#c8ccd8',5); g.rr(x-46,y-54,44,40,8,'#fff',5); g.blob([(x+10,y-18),(x+30,y-48),(x+66,y-46),(x+78,y-18)],'#e0a040',5)
@shot
def fa_jobs(g,t,L):
    a=L.s[1]-.15; m=L.seg(1,1)-.1; c=L.s[2]-.15; d=c+1.05
    if t<a:
        L.cam(g,'ptown',960,540,1.0); char(g,FAU,700,985,1.15,1,t,0,gs(t,[(0,'wave'),(1.0,'open'),(2.0,((-84,112),(66,14)))]),mo(t,[(0,'grin'),(2.2,'smile')]),look=(0,0) if t<2.2 else (.9,-.4),seed=2)
        g.ln([(1330,1000),(1330,330)],INK,34); g.ln([(1330,1000),(1330,330)],'#a8743f',22)
        for i,(l,cc,q) in enumerate((('WAITER',R_,2.5),('CLEANER','#3f7fc0',2.9))): k=pop(t,q); k>0 and (g.at(1330,430+i*170,k,None,-.03 if i else .03),g.poly([(-210,-64),(210,-64),(280,0),(210,64),(-210,64)],cc,7),g.txt(l,10,2,84,'#fff'),g.rest())
        L.ui(g); tag(g,430,200,'FAUSTO, 20','#fff','#f08a24',96,pop(t,.45,a-.15),-.04); return
    if t<m:
        L.cam(g,'cafe',960,600,1.15); table(g,1010,790,360,210,'#fff'); g.rr(1170,884,300,24,6,'#8a5a34',5); char(g,TOU,1310,960,1.1,-1,t,0,((26,112),(100,60)),'grin',sit=True,look=(.4,.2),seed=6); x,ph,wk=walk(t,a,a+.9,300,820,1.1); char(g,FAW,x,985,1.1,1,t,0,((-72,157),(120,30)),'smile',walk=ph,wk=wk,pf=bfast,seed=2); L.ui(g); return
    z,cx,cy=(1.0,960,540) if t<c else (1.6,620,580) if t<d else (1.15,1060,560); L.cam(g,'flatbnb',cx,cy,z)
    char(g,dict(TOU,shades=1),1450,915,1.1,-1,t,0,gs(t,[(0,((26,112),(110,14))),(d,((26,112),(120,-86)))]),'grin',sit=True,look=(.4,0),seed=6,pf=None); mx=0 if t>c else math.sin((t-m)*7)*36
    char(g,FAU,620+mx*.4,985,1.12,1,t,L.on('JO',t),((10+mx*.6,60),(80+mx*.6,96)) if t<c else gs(t,[(0,((10,60),(80,96))),(d,((10,60),(130,20)))]),mo(t,[(0,'smile'),(c,'flat')]),look=(.2,.4) if t<c else (0,0) if t<d else (.7,0),brow=.5,pn=mop,seed=2)
    L.ui(g)
@fx('fa_jobs')
def _(L): m=L.seg(1,1); return [(.45,'pop'),(2.5,'clack'),(2.9,'clack'),(L.s[1]-.1,'steps2'),(m,'squeak'),(m+.8,'squeak'),(L.e[2]-.6,'boing')]
@shot
def fa_home(g,t,L):
    m=L.seg(0,1)-.1; o=L.s[1]-.45; c=L.s[2]-.2
    if t<m:
        L.cam(g,'ptown',960,560,1.1); g.rr(860,330,760,560,8,'#fff4dc',8); g.rr(860,330,760,100,8,G_,8); g.txt('TO RENT',1240,382,76,'#fff'); [ (g.rr(900+i*236,470,206,300,4,'#fff',6),house(g,1003+i*236,640,.62,['#f8e0c0','#cfe4f0','#f4c8b8'][i],R_,i%2),g.txt(p,1003+i*236,720,40,R_)) for i,p in enumerate(('1,900 €','2,400 €','SOLD'))]
        char(g,FAU,620,985,1.15,1,t,0,gs(t,[(0,((-84,112),(66,14))),(1.3,((-72,157),(82,153)))]),mo(t,[(0,'smile'),(1.2,'sad')]),look=(.9,-.2),brow=.8,seed=2); L.ui(g); return
    z,cx,cy=(1.0,960,540) if t<o else (1.4,1080,620) if t<c else (1.6,420,580); L.cam(g,'kidroom',cx,cy,z)
    # door on the left, he looks in
    g.rr(170,250,330,570,6,'#fff',7); g.rect(196,276,278,540,'#5a4a5a'); char(g,FAU,345,985 if 0 else 830,.98,1,t,0,gs(t,[(0,((-72,157),(96,60))),(o+.5,'up'),(L.e[1]-.4,'down')]),mo(t,[(0,'smile'),(o+.2,'o'),(c,'flat')]),look=(.8,0) if t<c else (0,0),brow=1.0 if t>o else .4,lid=.35 if t>c else 0,seed=2)
    # the tourist sits up in the bed
    u=back((t-o)/.3) if t>o else 0; g.c.save(); g.c.new_path(); g.c.rectangle(0,0,W,775); g.c.clip(); char(g,dict(TOU,hat=None,shades=None,top='tee',tc='#f4f4f4'),1330,lerp(1030,930,u),1.05,-1,t,L.on('SU',t),gs(t,[(0,'down'),(o+.1,'hip'),(L.s[1]-.05,((-60,96),(140,0))),(L.e[1]+.1,'hip')]),mo(t,[(0,'flat'),(o,'teeth')]),noleg=True,look=(.6,0),ang=.8,kf='point' if L.s[1]-.05<t<L.e[1]+.1 else 'open',lid=1 if t<o else 0,seed=6); g.c.restore()
    g.blob([(640,790),(650,690),(900,676),(1150,690),(1380,660 if t>o else 640),(1500,690),(1520,790)],'#3f7fc0',7); [g.ell(720+i*130,738+(i%2)*20,16,16,'#ffd21f',0) for i in range(6)]
    if t<o: [g.txt('z',1180+k*50,520-k*56-((t*40+k*20)%50),66+k*14,'#fff',ow=8) for k in range(3)]
    L.ui(g)
@fx('fa_home')
def _(L): m=L.seg(0,1); o=L.s[1]-.45; return [(L.seg(0,0)+1.0,'womp'),(m-.05,'creak'),(m+.2,'snore2'),(o,'boing'),(L.e[2]+.05,'doorshut')]
@shot
def fa_dream(g,t,L):
    m=L.seg(0,1); f=m+1.55; a=L.s[1]-.15; n=L.seg(1,1)-.1; b=L.s[2]-.15; c=L.s[3]-.2
    if t<a:
        z,cx,cy=(1.0,960,540) if t<m-.1 else (1.0,960,540) if t<f else (1.45,1170,520); L.cam(g,'fausroom',cx,cy,z)
        if m-.1<t<f:
            L.cam(g,'ptown',960,560,1.15); u=(t-m)*1.4; [char(g,kid(*q),x+math.sin(t*3+i)*30,985,1.15,1 if i!=2 else -1,t,0,'up' if i%2 else 'open','grin',seed=i,walk=t*12+i,wk=.7) for i,(q,x) in enumerate(((('#dfa77c','messy','#3a2620','#d9483b','#ffffff'),560),(('#f0c19a','short','#d8a850','#2f8f6b','#2b2b33'),960),(('#c98c60','curly','#241a1c','#4f86c0','#ffffff'),1360)))]; bx=560+800*abs(math.sin(u*1.3)); by=900-abs(math.sin(u*4))*260; g.ell(bx,by,44,44,'#fff',6); [g.ell(bx+math.cos(k*1.257+t*5)*24,by+math.sin(k*1.257+t*5)*24,9,9,INK,0) for k in range(5)]; g.ell(bx,by,10,10,INK,0); L.ui(g); return
        char(g,FAU,860,985,1.15,1,t,0,gs(t,[(0,'open'),(.8,'chest'),(f,'plead'),(f+1.2,((22,56),(150,-20)))]),mo(t,[(0,'smile'),(f,'grin')]),look=(.0,-.5) if t<f else (.9,-.4),brow=.8,seed=2)
        if t>f: [star5(g,1310+math.cos(i*1.05+t)*260,360+math.sin(i*1.05+t)*320,14+6*math.sin(t*6+i),'#fff2a8',3) for i in range(6)]
        L.ui(g); return
    if t<b:
        k=ease((t-n)/.5); L.cam(g,'lot',lerp(1180,1420,k),lerp(520,450,k),lerp(1.35,2.1,k)); 
        for j in range(6):
            for i in range(8):
                x,y=1420-296+i*76,800-540+j*88
                if (i,j)==(4,2):
                    q=P(t,n+.45) if t>n+.45 else 0; g.rr(x,y,56,62,3,'#2b2b33' if q<=0 else '#ffe9a8',4)
                    if q>0: g.c.save(); g.c.new_path(); g.c.rectangle(x+2,y+2,52,58); g.c.clip(); char(g,FAS,x+22,y+118+20*(1-q),.27,1,t,0,'up','grin',noleg=True,seed=2); g.c.restore(); g.rr(x,y,56,62,3,None,4)
                elif (i*5+j*3)%7!=3: folk_=g.c.save(); g.c.new_path(); g.c.rectangle(x+2,y+2,52,58); g.c.clip(); folk(g,x+28,y+92,.36,i*3+j*5); g.c.restore()
        L.ui(g); t<n and tag(g,620,300,'33,000','#fff',K_,130,pop(t,L.s[1]+.2,n-.1),-.03); t>n+.4 and tag(g,560,300,'33,001','#fff',G_,140,pop(t,n+.45),-.03); return
    if t<c:
        z=lerp(1.35,1.0,ease((t-b)/1.3)); L.cam(g,'queue',lerp(700,960,ease((t-b)/1.3)),lerp(700,540,ease((t-b)/1.3)),z)
        pts=[(1560,700),(1440,728),(1240,752),(1000,790),(720,850),(480,930),(300,1040),(120,1180)]; Q=[]
        for i in range(64): u=(i/63)**1.0*(len(pts)-1); k=min(len(pts)-2,int(u)); w=u-k; Q.append((lerp(pts[k][0],pts[k+1][0],w),lerp(pts[k][1],pts[k+1][1],w)))
        for i,(x,y) in enumerate(Q): folk(g,x+math.sin(t*2+i)*3,y,.13+(y-690)/480*.86,i)
        char(g,FAU,640,1130,1.0,1,t,0,'hip','smile',look=(.7,-.3),seed=2,noleg=False) if 0 else None
        L.ui(g); tag(g,960,190,'170,000 PEOPLE','#fff',R_,120,pop(t,L.s[2]+.7),-.02); return
    L.cam(g,'queue',900,560,1.0) if 0 else L.cam(g,'fields' if 0 else 'queue',760,700,1.5); [folk(g,x,1010+(i%2)*16,.98,i+3) for i,x in enumerate((420,560,1010,1150))]
    char(g,FAU,780,1040,1.1,1,t,L.on('JO',t),((-84,112),(140,-4)),'grin',pf=pen,look=(.3,-.2),seed=2); q=(t-c-.3); 0<q<.6 and ray(g,960,640,50+q*60,t,8,'#fff6b0'); L.ui(g)
@fx('fa_dream')
def _(L): m=L.seg(0,1); f=m+1.55; n=L.seg(1,1)-.1; return [(.3,'shimmer'),(m,'kidshort'),(f,'choir2'),(L.s[1]+.2,'pop'),(n+.45,'pop'),(n+.5,'tada'),(L.s[2]+.7,'boom'),(L.s[3]+.1,'shimmer')]
# ------------------------------------------------------------- FINALE
def jury(g,t,L,ps={},md={},lk=(.7,0),desk_=True):
    for i,(ch,sp,x) in enumerate(((JC,'FR',950),(CAT,'CL',1210),(ALS,'PD',1475),(AUG,'BO',1745))): char(g,ch,x,1000,.98,-1,t,L.on(sp,t),ps.get(i,'clasp'),md.get(i,'smile'),look=lk if not isinstance(lk,dict) else lk.get(i,(.7,0)),seed=i,brow=.3)
    if desk_: g.rr(800,884,1090,300,8,'#8a5a34',7); g.rr(770,856,1150,42,8,'#a8743f',7); [g.rr(x-70,900,140,44,4,'#fff',4) or g.txt(n,x,923,28,K_) for n,x in (('JEAN CLAUDE',950),('CATHERINE',1210),('ALEXANDROS',1475),('AUGUSTO',1745))] if 0 else [ (g.rr(x-98,912,196,56,4,'#fff',5),g.txt(n,x,942,30,K_)) for n,x in (('JEAN CLAUDE',950),('CATHERINE',1210),('ALEXANDROS',1475),('AUGUSTO',1745))]
@shot
def fi_panel(g,t,L):
    s=[q-.15 for q in L.s]; s[6]-=.05; cams=[(0,1.0,960,540),(s[1],1.5,470,600),(L.s[1]+2.75,1.0,960,540),(s[2],1.75,950,600),(s[3],1.7,1210,600),(s[4],1.6,470,600),(s[5],1.7,1475,600),(s[6],1.7,1720,600),(L.e[6]+.12,1.0,960,540)]; z,cx,cy=[c[1:] for c in cams if t>=c[0]][-1]; L.cam(g,'juryr',cx,cy,z)
    x,ph,wk=walk(t,.1,1.5,-160,440,1.12); char(g,FAS,x,985,1.15,1,t,L.on('JO',t),'down' if ph is not None else gs(t,[(0,'hip'),(s[1],'open'),(L.s[1]+1.2,'chest'),(L.s[1]+2.4,'up'),(L.e[1]+.2,'clasp'),(s[4],'stop'),(L.e[4]+.2,'clasp'),(L.s[6]+.8,'down')]),mo(t,[(0,'smile'),(s[1],'grin'),(s[2],'smile'),(s[5],'wavy'),(L.s[6]+.8,'sad')]),walk=ph,wk=wk,look=(.6,0),brow=.4,seed=2)
    jury(g,t,L,{0:gs(t,[(0,'clasp'),(s[2],((-60,96),(56,8)))]),1:gs(t,[(0,'clasp'),(s[3],((-60,96),(120,40))),(L.e[3]+.2,'chin')]),2:gs(t,[(0,'clasp'),(s[5],((-60,96),(112,30))),(L.e[5]+.2,'clasp')]),3:gs(t,[(0,'clasp'),(s[6],((-60,96),(130,10)))])},{0:mo(t,[(0,'smile'),(L.e[1]-.4,'o'),(s[3],'flat')]),1:mo(t,[(0,'smile'),(s[4]+.5,'flat')]),2:mo(t,[(0,'smile'),(s[4]+.4,'o'),(s[5],'wavy')]),3:mo(t,[(0,'smile'),(s[4]+.4,'flat')])}); L.ui(g)
@fx('fi_panel')
def _(L): return [(.1,'steps2'),(L.e[1]+.1,'crickets'),(L.s[2]+.1,'boing'),(L.s[4]+.6,'gasp'),(L.e[6]+.1,'womp')]
def scis(g,x,y,a): [g.ln([(x,y),(x+66,y+q)],INK,14) for q in (-16,16)]; [g.ln([(x,y),(x+66,y+q)],'#c8ccd8',7) for q in (-16,16)]; [g.ell(x-16,y+q,14,11,None,7,0) for q in (-16,16)]
@shot
def fi_cafe(g,t,L):
    m=L.seg(0,1)-.1; c=L.s[1]-.25; cut=1.5; L.cam(g,'fcafe',960,560 if t<m else 580,1.0 if t<m else 1.12 if t<c else lerp(1.12,1.0,ease((t-c)/.6)))
    if t<c:
        ch=FAW; char(g,ch,760 if t<m else 640,985,1.12,1,t,0,gs(t,[(0,((-72,157),(116,70))),(cut+.1,'cheer')]) if t<m else ((-84,112),(96,70+math.sin(t*16)*16)),mo(t,[(0,'grin'),(m+.6,'flat'),(m+1.5,'teeth')]),pf=scis if t<cut+.1 else pen if t>m else None,look=(.4,.3) if t>m else (0,0),sweat=t>m+1.0,seed=2)
        if t<cut: g.ln([(440,900),(1420,900)],INK,30); g.ln([(440,900),(1420,900)],R_,20); ribbon_(g,1160,900)
        elif t<m: u=t-cut; [g.ln([(x0,900),(x0+s_*lerp(300,120,cl(u*3)),lerp(900,1000,cl(u*3)))],R_,20) for x0,s_ in ((440,1),(1420,-1))]
        if t<m and t>cut: confetti(g,t-cut,36)
        if t>m: n=int(64*cl((t-m-.1)/(c-m-.3))); table(g,820,880,420,130,'#c98a4a'); stack(g,1030,868,n,230,4,0,t)
    else:
        g.rect(480,480,420,250,'#8a6a4a'); g.rect(1040,470,220,360,'#8a6a4a'); [ (g.at(*q),g.rr(-w/2,-24,w,48,2,'#c99a62',5),[g.ell(e*(w/2-20),0,5,5,INK,0) for e in (-1,1)],g.rest()) for q,w in (((690,560,1,None,.06),460),((690,650,1,None,-.05),470),((1150,560,1,None,-.08),270),((1150,690,1,None,.05),280))]; cobweb(g,422,256,1.4); cobweb(g,1418,256,1.4,1,1.57); g.blob([(420,832),(440,780),(456,820),(480,770),(494,832)],'#5a9a4a',5)
        char(g,FAU,1560,985,1.1,-1,t,0,gs(t,[(0,'down'),(L.s[1]+.9,'chin')]),mo(t,[(0,'sad'),(L.s[1]+1.1,'smile')]),look=(.5,0),seed=2)
    L.ui(g); t>c and stampmark(g,900,430,'BANKRUPT',t,L.s[1]+.15,R_,190,-.08)
@fx('fi_cafe')
def _(L): m=L.seg(0,1); return [(1.5,'clack'),(1.55,'tada'),(m,'flutter'),(m+.8,'flutter'),(m+1.5,'flutter'),(L.s[1]-.25,'crash'),(L.s[1]+.15,'stamp'),(L.s[1]+.9,'ding')]
def ph_(g,x,y,a): phone(g,x+4,y-20,.15,1.3)
@shot
def fi_call(g,t,L):
    b=L.s[1]-.2; c=L.s[2]-.35
    if t<c:
        k=eo((t-b)/.25) if t>b else 0; L.cam(g,'fcafe',1150 if t>b else 960,600,1.25); g.rect(480,480,420,250,'#8a6a4a'); g.rect(1040,470,220,360,'#8a6a4a'); [ (g.at(*q),g.rr(-w/2,-24,w,48,2,'#c99a62',5),g.rest()) for q,w in (((690,560,1,None,.06),460),((690,650,1,None,-.05),470),((1150,560,1,None,-.08),270),((1150,690,1,None,.05),280))]
        char(g,FAU,860,985,1.15,1,t,L.on('JO',t),gs(t,[(0,((-84,112),(62,-26))),(L.s[0]+1.0,((-114,-90),(62,-26)))]),'grin',pf=ph_,brow=.7,seed=2); L.ui(g)
        if k>0:
            x0=lerp(W,960,k); g.c.save(); g.c.new_path(); g.c.rectangle(x0,0,W-x0,H); g.c.clip(); g.at(x0-960,0)
            if 'bx2' not in MIP: q=G(); B['bxl'](q); q.sf.flush(); MIP['bx2']=q
            g.c.save(); g.c.translate(480,0); g.c.set_source_surface(MIP['bx2'].sf,0,0); g.c.paint(); g.c.restore(); char(g,JC,1420,1010,1.25,-1,t,L.on('FR',t),gs(t,[(0,((-60,96),(66,-28))),(L.s[1]+.5,((-114,-80),(66,-28)))]),'grin',pf=recv(K_),look=(.3,0),seed=0); g.rest(); g.c.restore(); g.ln([(x0,0),(x0,H)],'#fff',18)
        return
    z=lerp(1.18,1.0,ease((t-c)/2.0)); L.cam(g,'juryr',960,560,z)
    for i,(ch,x,p) in enumerate(((JC,420,'hip'),(CAT,680,'chest'),(ALS,1240,'up'),(AUG,1520,'hip'))): char(g,ch,x,975,1.08,1 if x<960 else -1,t,0,gs(t,[(0,'clasp'),(c+.4+i*.1,p)]),'grin',look=(.2,0),seed=i)
    char(g,FAS,960,1010,1.15,1,t,0,gs(t,[(0,'clasp'),(c+.5,'cheer')]),'grin',seed=2); L.ui(g); confetti(g,t-c,50)
@fx('fi_call')
def _(L): return [(.0,'ring2'),(L.s[1]-.2,'whoosh'),(L.s[2]-.35,'fanfare'),(L.s[2]+.1,'crowdfx2')]
@shot
def end(g,t,L):
    c=L.e[0]+.35; L.cam(g,'bxl',960,620,1.2); hit=max(0,1-abs(t-c)/.16); y=40+90*hit if t>c-.45 else 40
    char(g,FAS,940,985,1.15,1,t,L.on('JO',t),((-60,96),(100,y)) if t>c-.45 else gs(t,[(0,'open')]),'grin',pf=stamper if t>c-.45 else None,seed=2); desk(g,560,850,860,300,'#8a5a34'); stack(g,700,842,34,150,3,0,t); stack(g,1300,842,26,150,5,0,t); L.ui(g)
    if t>c: k=1+.9*max(0,1-(t-c)/.14); big(g,960,205,'THE END',262,k,-.04); 
@fx('end')
def _(L): c=L.e[0]+.35; return [(c,'stamp'),(c+.02,'boom'),(c+.1,'tada')]
