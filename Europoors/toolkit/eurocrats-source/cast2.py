"""Euroboomers: people, props and places."""
from core import *
from extras import board_hat,cap_hat,desk,paper,star5,cobweb
from bgs import bg,B
# ---------------------------------------------------------------- people
JU=dict(n='JU',skin='#efc3a0',hair='side',hc='#e4e2de',brc='#b8b4ae',top='jacket',tc='#2f3f66',sh='#ffffff',pocket='#f08a24',pc='#f4efe4',sc='#b5672e',nose='big',shades=1,jaw=.98,bw=144,wa=140,be=24,hw=154,hh=170)
JUY=dict(n='JUY',skin='#f0c8a8',hair='mullet',hc='#d8a850',top='shirt',tc='#e8792e',pc='#7a4a2e',sc='#5a3222',nose='big',must='#c8963c',jaw=.86,bw=126,wa=104,hw=150,hh=172)
CLIENT=dict(n='CLI',skin='#ecc09a',hair='side',hc='#5a3a24',top='suit',tc='#8a6238',sh='#f8e8c0',tie='#d9483b',pc='#8a6238',sc='#4a2e1c',nose='round',must='#5a3a24',jaw=.95,bw=138,wa=130,be=16)
LUI=dict(n='LUI',skin='#cf8a56',hair='pomp',hc='#26222a',brc='#26222a',top='shirt',tc='#e84a5a',chesthair=1,short=True,pc='#3f8fd0',shorts=True,sc='#8a5130',nose='big',must='#26222a',jaw=1.0,bw=148,wa=158,be=46,leg=125,hw=152,hh=164)
NON=dict(n='NON',skin='#e2ab82',hair='side',hc='#26222a',top='suit',tc='#3a3a44',tie='#7a2a2a',pc='#3a3a44',sc='#1c1c22',nose='big',must='#26222a',jaw=.92,bw=126,wa=108,hw=150,hh=170)
MINI=dict(n='MIN',skin='#ecc09a',hair='bald',hc='#8a8a92',top='suit',tc='#24242e',tie='#d8d8dc',pc='#24242e',sc='#1c1c22',nose='round',jaw=1.0,bw=152,wa=166,be=46,hw=156,hh=164)
FRA=dict(n='FRA',skin='#f4d0b8',hair='bun',hc='#cbbfd6',brc='#9a8ea8',top='sweater',tc='#f8f8fa',st='#2f4170',pc='#2f4170',sc='#d9483b',nose='long',glasses='#d9483b',lash=1,jaw=.84,bw=118,wa=116,be=10,leg=122,hw=146,hh=164,pw=34)
FRY=dict(n='FRY',skin='#f6d6c0',hair='bun',hc='#7a4a2e',top='sweater',tc='#f8f8fa',st='#2f4170',pc='#2f4170',sc='#d9483b',nose='long',lash=1,jaw=.74,bw=104,wa=88,leg=132,hw=140,hh=166,pw=32,aw=30)
DAU=dict(n='DAU',skin='#f4d0b8',hair='pony',hc='#8a5a34',top='jacket',tc='#6f86b8',sh='#ffffff',pc='#3a3f55',sc='#2b2b33',nose='long',lash=1,jaw=.74,bw=106,wa=90,leg=140,hw=140,hh=166,pw=32,aw=30)
MAA=dict(n='MAA',skin='#f6d0b8',hair='long',hc='#ecd48a',brc='#b89a4a',top='jacket',tc='#2f8f7f',sh='#ffffff',pc='#3a4a5a',sc='#4a3a3a',nose='round',glasses='#2f5f9a',lash=1,jaw=.96,bw=124,wa=124,be=16,leg=122,hw=152,hh=160,pw=36)
MAY=dict(n='MAY',skin='#f8d8c4',hair='curly',hc='#ecc85a',brc='#b89a4a',top='jacket',tc='#e86a9a',sh='#fff2a8',pc='#4f86c0',sc='#ffffff',nose='round',glasses='#2f5f9a',lash=1,jaw=.88,bw=146,wa=94,leg=132,hw=146,hh=162,pw=34)
KLH=lambda g,w,h:(g.ell(6,-h*.34,w*.74,18,'#f6ecd0',5),g.blob([(-w*.42,-h*.34),(-w*.4,-h*.62),(-w*.08,-h*.7),(w*.1,-h*.64),(w*.36,-h*.68),(w*.46,-h*.34)],'#f6ecd0',5),g.ln([(-w*.4,-h*.39),(w*.44,-h*.39)],'#d9483b',12))
KLA=dict(n='KLA',skin='#f0a088',hair='bald',hc='#f0f0f4',brc='#d8d8dc',top='shirt',tc='#cfe0c0',short=True,pc='#c8b48c',shorts=True,sc='#7a5030',nose='long',glasses='#2b2b33',hat=KLH,jaw=.8,bw=130,wa=124,be=22,leg=140,hw=144,hh=172)
TIA=dict(n='TIA',skin='#dfa77c',hair='messy',hc='#241c22',top='tee',tc='#3f9a7a',short=True,pc='#40557f',sc='#ffffff',nose='round',beard='stubble',bc='#241c22',jaw=.82,bw=118,wa=98,hw=146,hh=170)
TIW=dict(TIA,n='TIW',top='vest',tc='#2b2b33',sh='#ffffff',short=False,pc='#2b2b33',sc='#1c1c22')
DAW=dict(DAU,n='DAW',top='vest',tc='#2b2b33',sh='#ffffff')
INT=dict(n='INT',skin='#c98c60',hair='curly',hc='#241a1c',top='hoodie',tc='#7a5ad0',pc='#40557f',sc='#ffffff',nose='small',jaw=.78,bw=108,wa=92,hw=138,hh=160)
BOSSI=dict(BOSS,n='INTV',top='suit',tc='#6a7a9a',tie='#e86a9a',sh='#ffffff',pc='#6a7a9a',beard=None,must='#6b4a34',hair='mullet')
OLD=[dict(n='O1',skin='#f6d0b8',hair='bun',hc='#e8e8ee',top='dress',tc='#8a6ab0',skirt=True,pc='#f6d0b8',sc='#fff',nose='round',glasses='#d9483b',lash=1,bw=116,wa=120,leg=104,hw=146,hh=156,pw=30),
 dict(n='O2',skin='#f0b8a0',hair='bald',hc='#f0f0f4',brc='#d8d8dc',top='sweater',tc='#f3c93a',st='#d9483b',pc='#e8e0d0',sc='#fff',nose='big',must='#f0f0f4',bw=130,wa=140,be=26,leg=112,hw=150,hh=160),
 dict(n='O3',skin='#f4c8b0',hair='curly',hc='#dcd4e8',top='robe',tc='#7ac4e0',skirt=True,pc='#f4c8b0',sc='#e86a9a',nose='round',lash=1,bw=122,wa=132,leg=100,hw=150,hh=154,pw=30)]
# ---------------------------------------------------------------- props
def watch(g,x,y,a):
    g.at(x,y,1,None,a); g.rr(-50,-24,24,48,5,'#ffcf3a',4); g.ell(-38,0,19,19,'#ffcf3a',4); g.ell(-38,0,12,12,'#fff',3); g.ln([(-38,0),(-38,-8)],w=3); g.ln([(-38,0),(-32,3)],w=3); g.rest()
RX=dict(pf=watch,kf='palm')
def glass(s=1.0): return lambda g,x,y,a: spritz(g,x,y-14*s,s)
def ray(g,x,y,r,t,n=8,c='#fff'):
    for i in range(n): a=i/n*6.283+t; g.ln([(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a)*r*1.35,y+math.sin(a)*r*1.35)],c,7)
def car(g,x,y,s,t,moving=0,driver=None,col='#f3c93a'):
    """a made up convertible"""
    b=math.sin(t*22)*2.2*moving; g.at(x,y,s); g.ell(0,-4,300,14,(0,0,0,.22),0); g.at(0,b)
    g.rr(-96,-196,40,80,14,'#7a3a2a',5); g.rr(-10,-190,40,74,14,'#7a3a2a',5); g.rest(); g.rest()
    if driver: driver(b*s)
    g.at(x,y,s); g.at(0,b)
    g.poly([(66,-134),(112,-134),(72,-214),(56,-214)],(.75,.92,.98,.6),5)
    g.blob([(-286,-58),(-282,-112),(-214,-138),(-110,-142),(20,-138),(120,-138),(214,-118),(284,-88),(292,-54),(262,-34),(0,-30),(-264,-34)],col,6)
    g.blob([(-278,-66),(-120,-62),(60,-66),(286,-64),(262,-38),(-264,-38)],dk(col,.14),0); g.ln([(-104,-138),(-98,-60),(44,-58),(62,-134)],dk(col,.35),4); g.rr(-88,-116,34,10,5,'#fff',3.5); g.ell(254,-92,18,20,'#fffbe0',5,-.3); g.rr(-290,-104,16,30,6,'#d9483b',4); g.rr(272,-56,34,16,7,'#e8ecf4',4); g.rr(-302,-56,34,16,7,'#e8ecf4',4); g.rest()
    for q in (-178,182): g.ell(q,-42,49,49,'#26262f',6); g.ell(q,-42,28,28,'#dfe3ea',5); [g.ln([(q,-42),(q+math.cos(t*14*moving+k*1.257)*26,-42+math.sin(t*14*moving+k*1.257)*26)],'#8a90a0',5) for k in range(5)]; g.ell(q,-42,7,7,'#8a90a0',3)
    g.rest()
def umbrella(g,x,y,s=1,c='#d9483b',c2='#fff'):
    g.at(x,y,s); g.ln([(0,0),(0,-250)],INK,17); g.ln([(0,0),(0,-250)],'#f4ead8',8)
    P=[(math.cos(math.pi+i*math.pi/6)*170,-222+math.sin(math.pi+i*math.pi/6)*104) for i in range(7)]
    for i in range(6): g.poly([(0,-326),P[i],((P[i][0]+P[i+1][0])/2,max(P[i][1],P[i+1][1])*.5-222*.5+10),P[i+1]],c if i%2==0 else c2,0)
    g.c.new_path(); g.c.arc(0,-222,1,0,.01); g.blob([(-170,-222),(-147,-274),(-85,-312),(0,-326),(85,-312),(147,-274),(170,-222),(113,-206),(57,-222),(0,-206),(-57,-222),(-113,-206)],c,5)
    for i in (-1,1): g.blob([(i*4,-326),(i*62,-300),(i*92,-262),(i*108,-212),(i*57,-222),(i*34,-270)],c2,3.5)
    g.ell(0,-330,8,8,'#fff',4); g.rest()
def lounger(g,x,y,s=1,c='#4f86c0',rec=0,new=False):
    """beach chair seen from the side, rec 0 upright .. 1 flat"""
    g.at(x,y,s); a=lerp(-2.05,-3.0,rec); bx,by=-34+math.cos(a)*170,-62+math.sin(a)*170
    for q in (-20,120): g.ln([(q,-58),(q+(14 if q>0 else -14),0)],INK,16); g.ln([(q,-58),(q+(14 if q>0 else -14),0)],'#fff',7)
    g.ln([(-34,-62),(150,-58)],INK,26); g.ln([(-34,-62),(150,-58)],c,16); g.ln([(-34,-62),(bx,by)],INK,26); g.ln([(-34,-62),(bx,by)],c,16)
    for u in (.3,.6,.88): g.ln([(lerp(-34,bx,u)-5,lerp(-62,by,u)-3),(lerp(-34,bx,u)+5,lerp(-62,by,u)+3)],'#fff',9)
    if new: g.at(56,-76); g.blob([(0,0),(-34,-26),(-40,4)],'#d9483b',4); g.blob([(0,0),(34,-26),(40,4)],'#d9483b',4); g.ell(0,0,10,10,'#d9483b',4); g.rest()
    g.rest()
def deck(g,x,y,s=1,c='#4f86c0'):
    g.at(x,y,s); g.ln([(-150,-190),(60,0)],INK,17); g.ln([(-150,-190),(60,0)],'#c98a4a',9); g.ln([(-100,0),(110,-90)],INK,17); g.ln([(-100,0),(110,-90)],'#c98a4a',9); g.poly([(-164,-200),(-126,-212),(-20,-66),(120,-104),(128,-70),(-34,-30)],c,5); g.rest()
def chill(g,ch,x,y,t,s=.95,talk=0,g1=((-60,96),(96,70)),mood='smile',col='#4f86c0',f=1,**k):
    g.at(x,y,f,1); g.at(-x,-y); deck(g,x+10,y,1.19*s,col); g.rest(); g.rest()
    char(g,ch,x-20*f,y-12,s,f,t,talk,g1,mood,sit=True,lean=-.24,**k)
def cat(g,x,y,s,t):
    br=math.sin(t*2)*3; g.at(x,y,s); g.ln([(96,-14),(140,-8),(150,-36)],INK,24,True); g.ln([(96,-14),(140,-8),(150,-36)],'#f0a24a',14,True)
    g.blob([(-96,0),(-104,-40),(-60,-70-br),(20,-78-br),(92,-52),(108,-14),(90,2)],'#f0a24a',5); [g.ln([(-4+i*32,-74-br),(4+i*32,-50)],'#d07a2a',8) for i in range(3)]
    g.at(-88,-40+br*.5); g.poly([(-40,-26),(-36,-62),(-10,-38)],'#f0a24a',5); g.poly([(40,-26),(36,-62),(10,-38)],'#f0a24a',5); g.ell(0,-8,48,38,'#f0a24a',5); g.ln([(-28,-10),(-18,-3),(-8,-10)],w=5,curve=True); g.ln([(8,-10),(18,-3),(28,-10)],w=5,curve=True); g.ell(0,6,6,4,'#d9483b',3); [g.ln([(q*22,8+j*8),(q*58,4+j*12)],w=3) for q in (-1,1) for j in (0,1)]; g.rest(); g.rest()
def till(g,x,y,s=1):
    g.at(x,y,s); g.rr(-150,-70,300,70,8,'#8a5a34',6); g.poly([(-120,-70),(-100,-170),(100,-170),(120,-70)],'#a8743f',6); g.rr(-70,-216,140,48,6,'#2b2b33',5); g.txt('€€€',0,-192,34,'#7be07a'); [g.ell(-72+i*36,-138+j*26,11,9,'#f4ead8',3) for i in range(5) for j in range(2)]; g.rest()
def dog(g,x,y,s,t,f=-1):
    g.at(x,y,s*f,s); w=math.sin(t*14)*.4; g.at(-78,-70,1,None,-.8+w); g.rr(-40,-7,44,14,7,'#c98a4a',4); g.rest(); [g.rr(q,-44,18,46,7,'#c98a4a',4) for q in (-66,-40,30,54)]; g.blob([(-82,-84),(0,-92),(76,-88),(82,-48),(0,-36),(-80,-44)],'#c98a4a',5)
    g.at(92,-112+math.sin(t*3)*3); g.ell(0,0,40,36,'#d99a5a',5); g.ell(30,10,24,18,'#e8b880',4); g.ell(48,4,8,7,INK,0); g.ell(10,-10,6,7,INK,0); g.blob([(-22,-28),(-46,-10),(-42,28),(-18,14)],'#8a5a2a',4); g.rest(); g.rest()
def waffle(g,x,y,s=1):
    g.at(x,y,s); g.ell(0,10,86,20,'#fff',5); g.rr(-58,-34,116,44,8,'#e0a040',5); [g.ln([(-40+i*27,-30),(-40+i*27,6)],'#b87a24',4) for i in range(4)]; g.ln([(-54,-12),(54,-12)],'#b87a24',4); g.blob([(-24,-34),(-20,-58),(6,-68),(28,-54),(26,-34)],'#fff',4); g.ell(6,-68,9,9,'#d9483b',3); g.rest()
def tray(g,x,y,s=1,full=True):
    g.at(x,y,s); g.ell(0,0,92,15,'#c8ccd8',5)
    if full: [spritz(g,q,-40,.8) for q in (-46,0,46)]
    g.rest()
def coin(g,x,y,r=24): g.ell(x,y,r,r*.95,'#ffcf3a',4); g.txt('€',x,y,r*1.1,'#9a6a10','Nunito Black')
def gray(g):
    """old photograph"""
    g.sf.flush(); a=g.arr; k=cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2GRAY); a[:,:,0]=cv2.convertScaleAbs(k,alpha=.80,beta=22); a[:,:,1]=cv2.convertScaleAbs(k,alpha=.88,beta=24); a[:,:,2]=cv2.convertScaleAbs(k,alpha=.94,beta=26); g.sf.mark_dirty()
def snow(g,t,x0=0,x1=W,n=60): [g.ell(x0+(i*173+math.sin(t+i)*30)%(x1-x0),(i*97+t*(110+(i%5)*30))%1080,4+i%4,4+i%4,(1,1,1,.95),0) for i in range(n)]
def house(g,x,y,s,c,roof,k=0):
    g.at(x,y,s)
    if k==0: g.rr(-120,-150,240,150,4,c,6); g.poly([(-150,-146),(0,-250),(150,-146)],roof,6)
    elif k==1: g.rr(-140,-120,280,120,4,c,6); g.rr(-90,-200,180,82,4,c,6); g.rr(-156,-134,312,18,3,roof,5); g.rr(-104,-214,208,18,3,roof,5)
    elif k==2: g.rr(-90,-250,180,250,4,c,6); g.poly([(-104,-248),(-70,-310),(70,-310),(104,-248)],roof,6); [g.rr(-62+i*76,-225+j*74,46,48,3,'#ffe9a8',4) for i in range(2) for j in range(2)]
    elif k==3: g.rr(-110,-140,220,140,4,c,6); g.poly([(-150,-60),(0,-280),(150,-60),(112,-60),(0,-226),(-112,-60)],roof,6)
    if k!=2: [g.rr(q,-108,50,46,3,'#ffe9a8',4) for q in (-94,44)]
    g.rr(-24,-74,48,74,3,'#6a4030',4); g.rest()
# ---------------------------------------------------------------- places
def pretzel(g,x,y,s=1,c='#c98a3a'):
    g.at(x,y,s); P=[(-20,34),(-52,0),(-44,-36),(-8,-34),(16,4),(34,34)]; Q=[(20,34),(52,0),(44,-36),(8,-34),(-16,4),(-34,34)]
    for w,cc in ((24,INK),(14,c)): g.ln(P,cc,w,True); g.ln(Q,cc,w,True)
    g.rest()
@bg
def stutt(g):
    sky(g,'#7fcaf0','#cdeaf4','#fdf6e0'); cloud(g,420,150,1.1); cloud(g,1560,190,.9); g.blob([(-60,820),(200,560),(620,470),(1100,560),(1560,450),(1990,600),(1990,900),(-60,900)],'#8cc474',5)
    for i in range(7): g.ln([(1180+i*70,640),(1220+i*70,760)],'#6fae5c',7)
    for x,c in ((60,'#f0dcb0'),(1500,'#d8e0c4'),(1720,'#f0c8a8')): bld(g,x,830,190,330,c,'step',cols=2,rows=4,lw=5,seed=x,wc='#9fc4d8')
    # Juergen's house and the bakery, wall to wall
    g.rr(300,400,440,430,4,'#ffffff',7); g.poly([(270,404),(520,236),(770,404)],'#5a6478',7); g.rr(340,470,130,120,4,'#9fd8f0',6); g.rr(560,470,130,120,4,'#9fd8f0',6); g.rr(330,650,220,180,5,'#8a93a8',6); [g.ln([(338,680+i*30),(542,680+i*30)],'#6a7488',4) for i in range(5)]; g.rr(600,650,90,180,4,'#6a4030',6)
    g.rr(770,440,420,390,4,'#f6d8a0',7); g.poly([(744,444),(800,350),(1160,350),(1216,444)],'#b5563a',7); g.rr(800,470,360,74,8,'#7a4a2e',6); g.txt('BÄCKEREI',980,508,56,'#ffe9b0'); g.rr(806,590,210,160,4,'#fff2cc',6); [pretzel(g,850+i*62,690,.55) for i in range(3)]; g.rr(1050,590,110,240,4,'#7a4a2e',6); g.rr(1066,610,78,100,3,'#bfe6f4',4)
    g.rect(0,826,W,260,'#8d929c'); g.rect(0,826,W,26,'#c8ccd2'); g.ln([(0,826),(W,826)],w=5); g.ln([(0,852),(W,852)],w=4); [g.rect(40+i*240,1010,130,12,'#fff') for i in range(9)]
@bg
def bakery(g):
    room(g,'#fbe6bc','#c98f5a',820); [g.ln([(x,820),(x*1.6-576,1080)],'#b57c4a',4) for x in range(-200,2300,150)]
    for j in range(3):
        g.rr(980,230+j*170,800,18,3,'#a8743f',5)
        for i in range(6):
            x=1050+i*130; y=226+j*170
            if (i+j)%3==0: pretzel(g,x,y-46,.85)
            elif (i+j)%3==1: g.blob([(x-52,y),(x-46,y-46),(x,y-60),(x+46,y-46),(x+52,y)],'#d9964a',5); [g.ln([(x-24+q*22,y-46),(x-14+q*22,y-26)],'#f8d8a0',5) for q in range(3)]
            else: g.rr(x-20,y-104,30,104,14,'#e0a452',5); g.rr(x+14,y-90,30,90,14,'#d9964a',5)
    g.rr(940,700,900,130,6,'#a8743f',7); g.rr(920,680,940,34,6,'#c98f5a',6); g.rr(140,150,330,400,6,'#bfe6f4',8); g.ln([(305,150),(305,550)],w=6)
@bg
def office70(g):
    g.rect(0,0,W,810,'#f0b860')
    for i in range(13):
        for j in range(6): x,y=80+i*150+(j%2)*75,60+j*140; g.ell(x,y,58,58,'#d9702e',0); g.ell(x,y,38,38,'#f7e0a8',0); g.ell(x,y,18,18,'#8a3f1e',0)
    g.rect(0,810,W,270,'#8a5a34'); g.rr(-10,790,W+20,24,0,'#6a3f22',5); g.rr(60,250,360,540,6,'#7a4a2a',7); [g.rr(76,330+i*150,328,14,2,'#5a3420',4) for i in range(3)]
    for j in range(3):
        for i in range(3): x,y=130+i*105,328+j*150; [(lambda:(g.ell(x,y-36,34,34,'#8f98a8',5),g.ell(x,y-36,13,13,'#4a4f5c',4)))(),(lambda:(g.rr(x-16,y-74,32,74,5,'#a8b0bc',5),g.rr(x-24,y-60,48,12,3,'#7a8494',4)))(),(lambda:(g.ln([(x-30,y-12),(x-6,y-58),(x+30,y-30)],INK,26,True),g.ln([(x-30,y-12),(x-6,y-58),(x+30,y-30)],'#8f98a8',15,True)))()][(i+j)%3]
    plant(g,1790,810,1.8)
@bg
def jtoday(g):
    room(g,'#dbe3ea','#a9b2be',810); g.rr(1010,110,800,560,6,'#ffffff',9); g.rect(1034,134,752,512,'#b8dcec'); g.rect(1034,540,752,106,'#9aa48f'); g.ln([(1034,540),(1786,540)],w=5); g.rr(1034,134,752,512,0,None,5)
    g.rr(120,140,260,330,6,'#a8743f',5); g.rr(138,158,224,294,2,'#f4ead8',4); car(g,250,350,.34,0,0)
@bg
def hills(g):
    sky(g,'#6fc0ee','#c8e8f4','#fff6dc'); cloud(g,300,150,1); cloud(g,1500,120,1.2); g.ell(960,190,80,80,'#fff2a8',0); g.blob([(-60,900),(200,640),(700,600),(1200,640),(1700,590),(1990,700),(1990,1100),(-60,1100)],'#8cc474',6); g.rect(0,860,W,240,'#7ab864')
def beachbase(g):
    sky(g,'#58bcec','#bfe8f4','#fff4d4'); g.ell(1500,190,76,76,'#fff2a8',0); cloud(g,360,150,1.0); g.rect(0,470,W,240,'#2f9fc4'); g.ln([(0,470),(W,470)],w=4); [g.ln([(x,500+((x*7)%170)),(x+66,500+((x*7)%170))],(1,1,1,.55),5) for x in range(20,W,118)]
    g.blob([(-40,700),(400,676),(1000,700),(1500,672),(1980,700),(1980,1120),(-40,1120)],'#f2d79a',5); r=R(3); [g.ell(r.random()*W,740+r.random()*330,4,3,'#d9b874',0) for _ in range(90)]
@bg
def lido(g):
    beachbase(g)
    for i in range(7): umbrella(g,150+i*270,770,.62,['#d9483b','#2f8f6b'][i%2]); lounger(g,190+i*270,782,.5,['#d9483b','#2f8f6b'][i%2])
@bg
def lidofar(g):
    beachbase(g)
    for j,(y,s) in enumerate(((722,.36),(790,.5))):
        for i in range(int(14-j*4)): x=60+i*(140+j*56)+(j%2)*60; umbrella(g,x,y,s,['#d9483b','#2f8f6b'][(i+j)%2]); lounger(g,x+24,y+6,s*.8,['#d9483b','#2f8f6b'][(i+j)%2])
def tint(g):
    g.rect(0,0,W,H,(1,.42,.12,.26)); g.ell(960,430,520,520,g.rg(960,430,520,(1,.86,.5,.62),(1,.7,.4,0)),0)
@bg
def sundown(g):
    sky(g,'#ff8a5a','#ffb45e','#ffe08a'); g.ell(960,430,150,150,'#fff2b8',0); g.rect(0,470,W,240,'#e0785a'); g.ln([(0,470),(W,470)],w=4); [g.ln([(960-90-i*6+(i%2)*30,490+i*24),(960+90+i*6-(i%3)*24,490+i*24)],'#ffe9a0',8) for i in range(8)]; [g.ln([(x,500+((x*7)%170)),(x+66,500+((x*7)%170))],(1,.9,.7,.45),5) for x in range(20,W,118) if abs(x-960)>200]
    g.blob([(-40,700),(400,676),(1000,700),(1500,672),(1980,700),(1980,1120),(-40,1120)],'#e8b070',5)
    for i in range(7):
        if i in (3,): continue
        umbrella(g,150+i*270,770,.62,['#d9483b','#2f8f6b'][i%2])
    g.ell(960,430,560,560,g.rg(960,430,560,(1,.9,.55,.45),(1,.7,.4,0)),0)
@bg
def tratt(g):
    room(g,'#d8c8a8','#9a7a5a',800,wood=True); [ (g.c.new_path(),g.c.arc(x,360,130,math.pi,0),g.c.line_to(x+130,640),g.c.line_to(x-130,640),g.c.close_path(),g.paint('#c0d8e0',7)) for x in (330,960,1590)]
    for x in (645,1275): g.rr(x-60,330,120,16,3,'#6a4a30',5); [g.rr(x-46+i*34,262,24,68,9,'#5a7a5a',5) for i in range(3)]
    g.ln([(0,70),(480,130),(960,140),(1440,130),(1920,70)],w=5,curve=True); [g.blob([(x,130),(x-18,150),(x-8,196),(x+10,196),(x+18,150)],'#c85a4a',4) for x in (250,700,1220,1680)]
@bg
def super70(g):
    g.rect(0,0,W,H,'#f4e4c4'); g.rect(0,820,W,260,'#c8b490'); [g.ln([(x,820),(x*1.6-576,1080)],'#b09a74',4) for x in range(-200,2300,170)]; g.rr(-10,806,W+20,18,0,'#fff',4)
    for j in range(4):
        g.rr(60,150+j*165,820,16,2,'#a8743f',5); g.rr(1060,150+j*165,820,16,2,'#a8743f',5); r=R(j)
        for k,x0 in enumerate((80,1080)):
            for i in range(13):
                x=x0+i*61; c=['#d9483b','#f3c93a','#4f86c0','#58b368','#f08a24'][r.randrange(5)]
                if (i+j+k)%3: g.rr(x,150+j*165-62,46,62,6,c,4); g.rect(x+3,150+j*165-42,40,20,'#fff')
                else: g.rr(x+6,150+j*165-84,32,84,10,c,4)
@bg
def paris_old(g): paris(g,'#c8c2b8','#a89a84')
@bg
def paris_now(g): paris(g,'#c8c2b8','#a89a84'); g.rect(1190,40,740,726,'#ffd84a'); g.ln([(1190,40),(1190,766)],w=5); mantel(g)
def mantel(g):
    g.rr(1330,540,430,250,6,'#f8f4ea',7); g.rr(1400,600,290,190,4,'#2b2430',6); g.rr(1310,516,470,34,5,'#ffffff',6); g.rr(1400,190,290,300,8,'#d8a04a',7); g.rr(1424,214,242,252,4,'#dff2f8',5); g.poly([(1444,440),(1530,226),(1570,226),(1484,450)],(1,1,1,.6),0); g.blob([(1470,790),(1500,690),(1540,730),(1570,660),(1620,790)],'#ff8a2a',0)
def paris(g,wall,fl):
    g.rect(0,0,W,790,wall); g.rect(0,790,W,290,fl)
    for i in range(24):
        for j in range(4): x=i*86-20; y=800+j*72; g.poly([(x,y),(x+43,y+34),(x+43,y+58),(x,y+24)],dk(fl,.12),0); g.poly([(x+43,y+34),(x+86,y),(x+86,y+24),(x+43,y+58)],lt(fl,.12),0)
    g.rr(-10,-10,W+20,50,0,'#fff',5); g.rr(-10,766,W+20,28,0,'#fff',4)
    for x in (120,520):
        g.rr(x,110,320,560,6,'#fff',8); g.c.save(); g.c.rectangle(x+20,130,280,520); g.c.clip(); g.rect(x+20,130,280,520,'#a8dcf2')
        if x==520: g.poly([(630,520),(662,330),(672,200),(680,200),(690,330),(722,520)],'#8a7a7a',4)
        for q in range(4): bld(g,x-10+q*92,652,90,150+((q*37+x)%60),'#efe2c8','mansard',cols=2,rows=2,lw=3,seed=q)
        g.c.restore(); g.rr(x+20,130,280,520,0,None,5); g.ln([(x+160,130),(x+160,650)],w=6); [g.ln([(x+30+k*24,590),(x+30+k*24,650)],w=4) for k in range(12)]; g.ln([(x+20,590),(x+300,590)],w=6)
    mantel(g)
@bg
def facade(g):
    sky(g,'#8fd0f0','#dcf0f6','#fdf6e4'); g.rect(0,980,W,100,'#a8a8ae'); g.ln([(0,980),(W,980)],w=5)
    for x,c in ((-60,'#e4d4b4'),(1520,'#ead8b8')): bld(g,x,980,440,840,c,'mansard',cols=4,rows=6,lw=5,seed=int(x+99),wc='#9fc4d8')
    g.rr(400,190,1100,790,4,'#f4e8cc',7); g.poly([(380,194),(430,40),(1470,40),(1520,194)],'#6b7a93',7); [g.rr(520+i*250,80,110,110,14,'#ffe9a8',5) for i in range(4)]
    for j in range(4):
        for i in range(4):
            x=490+i*250; y=220+j*190
            if j==3 and i in(1,): g.rr(x,y,150,190,6,'#6a4030',6); continue
            g.rr(x,y,130,150,4,'#9fc4d8' if (i+j)%3 else '#ffe9a8',5); g.ln([(x+65,y),(x+65,y+150)],w=4); g.rr(x-16,y+112,162,10,2,'#444',0); [g.ln([(x-12+k*22,y+114),(x-12+k*22,y+152)],(.2,.2,.25),4) for k in range(8)]
        g.rr(396,372+j*190,1108,16,2,'#fff',4) if j<3 else None
@bg
def salonb(g):
    room(g,'#d8c4d0','#a8785a',800,stripe='#cfb8c6',wood=True); g.rr(1290,520,520,170,34,'#6a8a5a',6); g.rr(1250,580,100,190,30,'#7a9a68',6); g.rr(1750,580,100,190,30,'#7a9a68',6); g.rr(1330,640,450,90,16,'#8aac76',6); table(g,120,650,300,170,'#8a5a34'); plant(g,270,640,1.1); g.rr(-10,-10,W+20,40,0,'#fff',4)
@bg
def corp88(g):
    room(g,'#cfd8c4','#9a8a7a',800); [g.rr(80+i*200,90,170,560,3,'#c4cdb8',4) for i in range(2)]; g.rr(1420,120,320,360,4,'#fff',6); g.rect(1424,124,312,92,'#d9483b'); g.txt('1988',1580,172,66,'#fff'); [g.rr(1446+(i%6)*46,240+(i//6)*56,34,36,2,'#e4e4e8',3) for i in range(24)]; g.rr(560,120,420,300,4,'#aee0f0',7); [g.ln([(560,150+i*30),(980,150+i*30)],'#f4f4f4',9) for i in range(9)]; plant(g,1810,800,1.8)
@bg
def corp(g):
    room(g,'#dde4ea','#aeb6c0',810); [g.rr(90+i*620,80,520,20,3,'#fff',4) for i in range(3)]; [g.rr(40+i*640,330,560,470,6,'#b8c4d2',6) for i in range(3)]; [g.rr(70+i*640,360,500,240,3,'#c8d2de',4) for i in range(3)]; plant(g,1810,810,1.6)
@bg
def road(g):
    sky(g,'#7fcaf0','#cdeaf4','#fdf6e0'); cloud(g,300,170,1.1); cloud(g,1450,120,1.0); [bld(g,-40+i*230,830,200,210+((i*83)%130),['#c0ccd8','#a8b8c8','#ccd4d8'][i%3],None,cols=4,rows=4,lw=4,seed=i,wc='#e4f4ff') for i in range(9)]; g.rect(0,826,W,260,'#8d929c'); g.ln([(0,826),(W,826)],w=5); [g.rect(40+i*240,1010,130,12,'#fff') for i in range(9)]
@bg
def zanzi(g):
    sky(g,'#3fc0e8','#b0ecf0','#fff6dc'); g.ell(320,190,80,80,'#fff2a8',0); g.rect(0,500,W,230,'#2fc4c0'); g.ln([(0,500),(W,500)],w=4); [g.ln([(x,530+((x*7)%160)),(x+66,530+((x*7)%160))],(1,1,1,.6),5) for x in range(20,W,118)]
    g.at(1260,560); g.poly([(-90,-10),(100,-10),(66,30),(-60,30)],'#8a5a34',5); g.poly([(-40,-14),(20,-220),(96,-30)],'#fff',5); g.rest(); g.blob([(-40,730),(500,700),(1200,730),(1980,700),(1980,1120),(-40,1120)],'#faebc4',5); tree(g,330,900,2.6,'#4faa5a',2); tree(g,1620,900,2.6,'#4faa5a',2); tree(g,1850,860,1.8,'#5ab868',2)
@bg
def algv(g):
    sky(g,'#4fb4ec','#bfe6f6','#fff4d8'); g.rect(0,520,W,150,'#2f8fc4'); g.ln([(0,520),(W,520)],w=4); [g.ln([(x,540+((x*7)%100)),(x+60,540+((x*7)%100))],(1,1,1,.5),4) for x in range(20,W,130)]; g.blob([(-40,700),(120,600),(330,610),(520,680),(1980,650),(1980,1120),(-40,1120)],'#e8b878',6)
    g.rr(620,300,900,440,6,'#ffffff',8); g.rr(760,150,520,170,6,'#ffffff',8); g.rr(590,286,960,28,4,'#f08a5a',6); g.rr(740,136,560,28,4,'#f08a5a',6)
    for x in (680,860,1200,1370): g.c.new_path(); g.c.arc(x+55,440,55,math.pi,0); g.c.line_to(x+110,620); g.c.line_to(x,620); g.c.close_path(); g.paint('#8fd0ea',6)
    [g.rr(800+i*160,196,110,90,4,'#8fd0ea',6) for i in range(3)]; g.rr(1030,500,110,240,6,'#3f7fb8',6); [g.ell(1110,620,7,7,'#ffcf3a',3)]
    g.rect(0,736,W,344,'#f0cf98'); g.ln([(0,736),(W,736)],w=5); g.blob([(560,800),(860,776),(1180,790),(1220,850),(900,880),(600,866)],'#5fd0ec',6); tree(g,560,760,1.3,'#4faa5a',2)
    # the small one
    g.rr(1640,560,220,190,4,'#ffffff',7); g.poly([(1616,566),(1750,470),(1884,566)],'#f08a5a',7); g.c.new_path(); g.c.arc(1750,670,42,math.pi,0); g.c.line_to(1792,750); g.c.line_to(1708,750); g.c.close_path(); g.paint('#5a3a2a',6)
@bg
def ptown(g):
    sky(g,'#5fbcee','#c8eaf6','#fff6dc'); cloud(g,420,130,.9)
    for i in range(6):
        x=-20+i*330; h=360+((i*67)%110); g.rr(x,830-h,300,h,4,'#ffffff',6); g.rect(x+3,790,294,38,['#3f7fc0','#f3c93a'][i%2]); g.poly([(x-14,830-h),(x+16,790-h),(x+284,790-h),(x+314,830-h)],'#d0704a',6); [g.rr(x+34+q*150,860-h,86,90,4,'#8fc4dc',5) for q in range(2)]; g.rr(x+110,680,84,150,40,['#3f7fc0','#2f8f6b'][i%2],5)
    g.rect(0,826,W,254,'#ecdcb8'); g.ln([(0,826),(W,826)],w=5); r=R(4); [g.ell(r.random()*W,850+r.random()*220,40,9,'#dccba4',0) for _ in range(40)]
@bg
def cafe(g):
    ptown_=B['ptown']; ptown_(g); g.rr(260,250,1400,120,6,'#d9483b',6); [g.poly([(260+i*140,370),(330+i*140,370),(330+i*140,430),(295+i*140,446),(260+i*140,430)],'#fff',5) for i in range(10)]; [g.poly([(330+i*140,370),(400+i*140,370),(400+i*140,430),(365+i*140,446),(330+i*140,430)],'#d9483b',5) for i in range(10)]
@bg
def zurich(g):
    sky(g,'#8a9ab8','#c0ccdc','#e4e8ee'); g.poly([(-50,640),(260,240),(480,520),(760,180),(1080,560),(1400,260),(1700,560),(1980,380),(1980,900),(-50,900)],'#a8b8d0',5); [g.poly(p,'#fff',4) for p in ([(170,356),(260,240),(340,342),(290,372),(250,340)],[(660,300),(760,180),(850,290),(790,320),(740,290)],[(1310,340),(1400,260),(1480,340),(1420,370),(1380,340)])]
    for i in range(8): bld(g,-30+i*250,830,230,300+((i*71)%120),['#d8c4a8','#c8b0b0','#c4ccd4'][i%3],'step',cols=3,rows=4,lw=5,seed=i,wc='#ffe9a8')
    g.rect(0,820,W,260,'#f4f6fa'); g.ln([(0,820),(W,820)],w=5)
if __name__=='__main__':
    P=[JU,JUY,CLIENT,LUI,NON,MINI,FRA,FRY,DAU,MAA,MAY,KLA,TIA,TIW,DAW,INT,BOSSI]+OLD
    g=G(); g.rect(0,0,W,H,'#dfe6ea')
    for i,c in enumerate(P): x=110+(i%10)*190; y=490+(i//10)*530; char(g,c,x,y,.76,1,0.5,0,['hip','open','chest'][i%3],'smile',**(RX if c is JU else {})); g.txt(c['n'],x,y+24,24,INK)
    g.sf.flush(); cv2.imwrite('c1.png',g.arr[:,:,:3])
    N=['stutt','bakery','office70','jtoday','hills','lido','lidofar','sundown','tratt','super70','paris_old','paris_now','facade','salonb','corp88','corp','road','zanzi','algv','ptown','cafe','zurich']; sh=np.zeros((-(-len(N)//4)*360,2560,3),np.uint8)
    for i,k in enumerate(N): g=G(); B[k](g); g.sf.flush(); sh[(i//4)*360:(i//4)*360+360,(i%4)*640:(i%4)*640+640]=cv2.resize(g.arr[:,:,:3],(640,360),interpolation=cv2.INTER_AREA)
    cv2.imwrite('c2.png',sh)
