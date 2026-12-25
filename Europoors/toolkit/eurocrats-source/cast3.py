"""Eurocrats: people, props and places."""
from cast2 import *
from extras import *
def lap(g,x,y,a): laptop(g,x+6,y-10,1.15)
# ---------------------------------------------------------------- people
JC=dict(n='JC',skin='#f2cdb4',hair='bald',hc='#f2f2f6',brc='#e4e4ea',brw=13,top='suit',tc='#6a5a7a',tie='#c23a4e',sh='#ffffff',pocket='#c23a4e',pc='#6a5a7a',sc='#3a2a26',nose='big',must='#f2f2f6',glasses='#8a6a2a',jaw=.86,chin=.53,bw=116,wa=112,be=14,leg=128,th=176,hw=146,hh=182,pw=38,aw=34,cuff='#ffffff')
JCY=dict(n='JCY',skin='#f2cdb4',hair='mullet',hc='#6a4a30',top='suit',tc='#b5733f',tie='#f3c93a',sh='#f8e8c0',pc='#b5733f',sc='#4a2e1c',nose='big',must='#6a4a30',jaw=.86,bw=126,wa=104,hw=148,hh=178)
ASI=dict(n='ASI',skin='#e6b48e',hair='bun',hc='#2a1f2a',top='jacket',tc='#2f9a8a',sh='#ffffff',pc='#33384a',sc='#222',nose='small',lash=1,jaw=.76,bw=106,wa=88,leg=145,hw=138,hh=164,pw=32,aw=30,cuff='#ffffff')
WIF=dict(n='WIF',skin='#f4d0b8',hair='curly',hc='#b8683a',top='dress',tc='#d86a8a',skirt=True,pc='#f4d0b8',sc='#6a2a3a',nose='long',lash=1,jaw=.8,bw=108,wa=100,leg=128,hw=140,hh=164,pw=28,aw=28)
RIV=dict(n='RIV',skin='#e2ab82',hair='pomp',hc='#2a2024',top='suit',tc='#2f6fb0',tie='#ffffff',pc='#2f6fb0',sc='#222',nose='small',jaw=.98,bw=156,wa=100,leg=165,hw=146,hh=176,cuff='#fff')
def helm(g,w,h): g.blob([(-w*.54,-h*.24),(-w*.5,-h*.54),(0,-h*.7),(w*.5,-h*.54),(w*.56,-h*.24)],'#f3c93a',5); g.rr(-w*.62,-h*.3,w*1.3,20,8,'#e0b020',5)
WOR=dict(n='WOR',skin='#d9a27a',hair='short',hc='#3a2a22',top='vest',tc='#3f6fb0',sh='#e8e0d0',pc='#3f6fb0',sc='#3a2a22',nose='round',beard='stubble',bc='#3a2a22',jaw=1.0,bw=146,wa=140,be=20,hat=helm)
CAT=dict(n='CAT',skin='#f8dac6',hair='curly',hc='#d8642a',brc='#a84a1a',top='jacket',tc='#2f7f6a',sh='#fff6dc',pocket='#ffcf3a',pc='#2f3f4a',sc='#7a2a3a',nose='long',glasses='#f0a020',lash=1,jaw=.8,bw=118,wa=106,be=6,leg=146,hw=148,hh=170,pw=34,aw=32)
MINS=[dict(n='M1',skin='#e8b086',hair='bald',hc='#3a2a24',top='suit',tc='#4a5a7a',tie='#d9483b',pc='#4a5a7a',sc='#222',nose='big',must='#3a2a24',jaw=1.0,bw=146,wa=150,be=34,leg=124),
 dict(n='M2',skin='#f4d0b8',hair='side',hc='#c8b070',top='suit',tc='#7a6a4a',tie='#2f8f6b',pc='#7a6a4a',sc='#222',nose='long',jaw=.74,bw=114,wa=92,leg=168),
 dict(n='M3',skin='#c98c60',hair='short',hc='#241a1c',top='suit',tc='#3f7a6a',tie='#f3c93a',pc='#3f7a6a',sc='#222',nose='round',beard='full',bc='#241a1c',jaw=.95,bw=136,wa=116),
 dict(n='M4',skin='#ecc09a',hair='long',hc='#4a2e24',lash=1,top='suit',tc='#8a4a6a',tie=None,pc='#8a4a6a',sc='#222',nose='small',jaw=.76,bw=110,wa=92,leg=148),
 dict(n='M5',skin='#dba27a',hair='curly',hc='#8a8a92',top='suit',tc='#5a5a68',tie='#4f86c0',pc='#5a5a68',sc='#222',nose='big',jaw=.95,bw=130,wa=126,be=16)]
DIR=dict(n='DIR',skin='#ecc09a',hair='side',hc='#d8a850',top='vest',tc='#c8b48c',sh='#ffffff',pc='#c8b48c',sc='#7a5030',nose='long',shades=1,jaw=.86,bw=132,wa=116,be=12)
DIR2=dict(DIR,n='DI2',hair='bald',hc='#6a5a4a',skin='#f0b8a0',must='#6a5a4a',bw=146,wa=150,be=36,leg=126)
KID=kid('#8a5836','short','#1a1416','#f3c93a','#3f7fb0',n='KID')
ALX=dict(n='ALX',skin='#d9a074',hair='messy',hc='#1f1a20',brc='#1f1a20',brw=14,top='tee',tc='#2b2b33',short=True,pc='#4a6a9a',sc='#f2f2f2',nose='big',beard='stubble',bc='#1f1a20',jaw=1.02,bw=140,wa=136,be=24,leg=132,hw=156,hh=170)
ALS=dict(ALX,n='ALX',top='jacket',tc='#8a5a3a',sh='#2b2b33',short=False)
ALC=dict(ALX,n='ALX',top='vest',tc='#2f8f6b',sh='#ffffff',short=False,pc='#2b2b33')
MEG=dict(n='MEG',skin='#e2ab82',hair='pony',hc='#6a2a3a',top='tee',tc='#d9483b',short=True,pc='#40557f',sc='#fff',nose='small',lash=1,jaw=.8,bw=100,wa=84,leg=118,th=160,hw=138,hh=160,pw=34,aw=28)
MAYR=dict(n='MYR',skin='#dba27a',hair='bun',hc='#4a3a3a',top='jacket',tc='#7a4fa0',sh='#ffe9b0',pc='#4a3a5a',sc='#222',nose='round',glasses='#2a2a35',lash=1,jaw=.95,bw=130,wa=136,be=18,leg=118,pw=34)
COL=dict(n='COL',skin='#f6d6c0',hair='long',hc='#8a5a34',top='suit',tc='#3f6fa0',tie=None,pc='#3f6fa0',sc='#222',nose='long',glasses='#c23a4e',lash=1,jaw=.76,bw=110,wa=92,leg=148,pw=34,aw=30,cuff='#fff')
AUG=dict(n='AUG',skin='#e0a87e',hair='side',hc='#1c1a20',brc='#1c1a20',brw=14,top='suit',tc='#2f3a34',tie='#7a1f2a',sh='#ffffff',pocket='#2f8f6b',pc='#2f3a34',sc='#1c1c22',nose='round',jaw=1.14,chin=.55,bw=156,wa=122,be=8,leg=140,hw=154,hh=176,cuff='#ffffff')
FAU=dict(n='FAU',skin='#dfa77c',hair='curly',hc='#2a1c1a',top='tee',tc='#f3b52a',short=True,pc='#40557f',sc='#ffffff',nose='small',jaw=.8,bw=108,wa=90,leg=148,hw=142,hh=166,pw=38,aw=30)
FAW=dict(FAU,top='vest',tc='#2b2b33',sh='#ffffff',short=False,pc='#2b2b33',sc='#1c1c22')
FAS=dict(FAU,top='suit',tc='#2f4a8a',tie='#ffcf3a',sh='#ffffff',short=False,pc='#2f4a8a',sc='#1c1c22',cuff='#ffffff')
TOU=dict(n='TOU',skin='#f09a84',hair='bald',hc='#d8b070',top='shirt',tc='#58b8d0',short=True,pc='#d8c8a0',shorts=True,sc='#7a5030',nose='round',shades=1,hat=ball_cap,jaw=1.0,bw=144,wa=156,be=44,leg=120,hw=152,hh=164)
CRATS=[JC,CAT,ALX,AUG,FAU]
# ---------------------------------------------------------------- props
def jet(g,x,y,s=1,f=1,t=0):
    g.at(x,y+math.sin(t*6)*4,s*f,s); g.poly([(-40,-4),(-120,86),(-76,86),(50,6)],'#c8d2e4',6); g.blob([(-170,-20),(-150,-48),(40,-56),(150,-34),(184,-6),(140,22),(-60,28),(-150,10)],'#ffffff',6); g.poly([(-168,-24),(-206,-104),(-150,-104),(-100,-46)],'#1f3fa8',6); star5(g,-160,-76,15,lw=3)
    [g.ell(-70+i*44,-20,11,12,'#8fd0ea',4) for i in range(4)]; g.blob([(120,-38),(156,-26),(172,-12),(126,-12)],'#8fd0ea',4); g.ln([(-150,2),(168,2)],'#1f3fa8',7); g.rest()
def flame(g,x,y,s,t):
    g.at(x,y,s); w=lambda i:math.sin(t*9+i*1.7)*14
    g.blob([(-60,0),(-70+w(0),-70),(-34+w(1),-120),(-20,-90),(6+w(2),-190),(34+w(3),-100),(66+w(4),-130),(64,-40),(56,0)],'#f0602a',5); g.blob([(-34,0),(-36+w(1),-50),(-6+w(2),-110),(20+w(3),-60),(36,0)],'#ffcf3a',0); g.rest()
def stack(g,x,y,n,w=170,seed=0,lean=0,t=0):
    r=R(seed)
    for i in range(n): o=math.sin(i*.45+seed)*6+r.uniform(-7,7)+lean*i+math.sin(t*2+i*.08)*i*.03; g.rr(x-w/2+o,y-12-i*11,w,12,1,['#ffffff','#f4e8cc','#ffffff','#e4ecf4'][(i+seed)%4],3)
def oldpc(g,x,y,s=1):
    g.at(x,y,s); g.rr(-130,-190,260,190,4,'#c99a62',6); g.poly([(-130,-190),(-100,-224),(160,-224),(130,-190)],'#dcb27a',6); g.poly([(130,-190),(160,-224),(160,-34),(130,0)],'#a87a46',6); g.txt('COMPUTER',0,-128,44,'#5a3a1c'); g.rr(-40,-90,80,56,4,None,5); g.ln([(-20,-24),(20,-24)],w=6); g.rr(-24,-190,48,36,1,'#efe0c0',3); g.rest()
def rphone(g,x,y,s=1,c='#d9483b',rec=True):
    g.at(x,y,s); g.poly([(-80,0),(-60,-70),(60,-70),(80,0)],c,6); g.ell(0,-34,28,24,'#fff',5); [g.ell(math.cos(a)*18,-34+math.sin(a)*15,4,4,INK,0) for a in [k*.9 for k in range(7)]]
    if rec: g.rr(-86,-104,172,30,14,c,6); g.rr(-92,-100,44,42,12,c,6); g.rr(48,-100,44,42,12,c,6)
    g.rest()
def recv(c='#d9483b'):
    def f(g,x,y,a): g.at(x+2,y-10,1,None,-1.25); g.rr(-62,-14,124,24,12,c,5); g.rr(-70,-12,36,36,10,c,5); g.rr(34,-12,36,36,10,c,5); g.rest()
    return f
def rover(g,x,y,s=1,c='#ffffff',f=1):
    g.at(x,y,s*f,s); g.ell(0,-4,230,14,(0,0,0,.22),0); g.poly([(-200,-70),(-200,-210),(60,-210),(104,-140),(206,-128),(210,-60)],c,7); g.rr(-184,-192,104,58,6,'#8fc4dc',5); g.rr(-66,-192,74,58,6,'#8fc4dc',5); g.poly([(20,-192),(52,-192),(82,-140),(20,-134)],'#8fc4dc',5); g.rr(-206,-84,420,34,6,dk(c,.16),5); g.rr(-150,-232,170,16,5,'#4a4f5c',5); g.ell(196,-104,14,14,'#fff2a8',4); g.rr(-236,-170,34,80,8,'#4a4f5c',5); [g.ln([(-70,-190),(-70,-86)],w=4),g.ln([(16,-190),(16,-86)],w=4)]
    for q in (-126,130): g.ell(q,-46,48,48,'#26262f',6); g.ell(q,-46,24,24,'#c8ccd4',5)
    g.rest()
def well(g,x,y,s=1):
    g.at(x,y,s); [g.rr(q,-300,20,220,3,'#8a5a34',5) for q in (-120,100)]; g.poly([(-170,-290),(0,-380),(170,-290)],'#b5733f',6); g.rr(-126,-262,252,16,5,'#a8743f',5); g.ln([(0,-250),(0,-150)],w=5); g.poly([(-26,-150),(26,-150),(20,-104),(-20,-104)],'#8a90a0',5); g.ell(0,-96,140,30,'#2b2430',7); g.blob([(-140,-96),(-134,0),(0,16),(134,0),(140,-96),(70,-72),(-70,-72)],'#c8b8a0',7); [g.ln([(q,-58+abs(q)*-.08),(q+4,4-abs(q)*.06)],'#a09078',5) for q in (-90,-30,34,92)]; g.ln([(-120,-34),(120,-34)],'#a09078',5); cobweb(g,-20,-96,.5); g.rest()
def dart(g,x,y,s=1,a=.25,c='#d9483b'): g.at(x,y,s,None,a); g.ln([(0,0),(56,0)],INK,11); g.ln([(0,0),(56,0)],'#c8ccd8',5); g.poly([(50,0),(74,-20),(92,-20),(78,0),(92,20),(74,20)],c,4); g.rest()
def frappe(g,x,y,a): g.poly([(x-24,y-74),(x+24,y-74),(x+18,y+16),(x-18,y+16)],'#a8703f',5); g.rr(x-25,y-92,50,26,8,'#f4e4cc',4); g.ln([(x+4,y-86),(x+20,y-136)],'#d9483b',8)
def budgie(g,x,y,s,t):
    g.at(x,y,s); g.ln([(-120,64),(120,64)],INK,14); g.ln([(-120,64),(120,64)],'#a8743f',7); g.blob([(-14,40),(-50,90),(-34,130),(0,70)],'#2f8f6b',5); g.blob([(-40,-10),(-44,40),(-6,62),(36,40),(40,-20),(20,-60),(-20,-56)],'#58c868',5); g.blob([(-38,0),(-42,40),(-14,54),(-4,20)],'#2f8f6b',4); g.at(8,-54+math.sin(t*5)*3); g.ell(0,0,42,40,'#ffe04a',5); [g.ln([(-26+i*4,-28+i*8),(-8+i*4,-32+i*8)],w=3) for i in range(3)]; g.ell(12,-4,8,9,'#fff',3); g.ell(14,-3,4,5,INK,0); g.blob([(34,-4),(56,8),(36,20)],'#f08a24',4); g.rest(); [g.ln([(q,60),(q,72)],'#f08a24',7) for q in (-10,14)]; g.rest()
def psign(l,c='#d9483b',w=300,h=150,sz=110,l2=None):
    def f(g,x,y,a):
        g.ln([(x-4,y+50),(x+10,y-150)],INK,20); g.ln([(x-4,y+50),(x+10,y-150)],'#c98a4a',11); g.at(x+16,y-150-h/2,1,None,.03); g.rr(-w/2,-h/2,w,h,8,'#fff',7)
        if l2: g.txt(l,0,-h*.22,sz,c); g.txt(l2,0,h*.22,sz,c)
        else: g.txt(l,0,2,sz,c)
        g.rest()
    return f
def mega(g,x,y,a): g.poly([(x-10,y-22),(x+86,y-64),(x+86,y+34),(x-10,y-2)],'#ffffff',5); g.rr(x-30,y-26,26,28,6,'#d9483b',5); g.ell(x+86,y-15,14,50,'#d9483b',5)
def beer(g,x,y,a): g.rr(x+18,y-62,30,48,12,None,8); g.rr(x-26,y-78,54,94,7,'#f3b52a',5); g.blob([(x-32,y-70),(x-26,y-96),(x,y-102),(x+28,y-96),(x+34,y-70)],'#ffffff',4)
def eumap(g,x,y,s=1):
    """gift box with a bow"""
    g.at(x,y,s); g.rr(-150,-190,300,190,8,'#1f3fa8',7); [star5(g,math.cos(a)*62,-96+math.sin(a)*62,13,lw=2) for a in [k*.785 for k in range(8)]]; g.rr(-166,-226,332,48,8,'#2b50c4',7); g.rr(-20,-226,40,226,0,'#d9483b',5); g.blob([(0,-226),(-84,-290),(-104,-236)],'#d9483b',6); g.blob([(0,-226),(84,-290),(104,-236)],'#d9483b',6); g.ell(0,-230,18,18,'#d9483b',5); g.at(120,-150,1,None,.2); g.poly([(-10,0),(10,-28),(150,-28),(150,28),(10,28)],'#fff',5); g.txt('MOSCOW',82,1,30,INK); g.rest(); g.rest()
def pen(g,x,y,a): g.at(x+6,y-10,1,None,-.3); g.rr(-9,-96,18,100,5,'#1f3fa8',5); g.poly([(-9,4),(9,4),(0,28)],'#ffcf3a',4); g.rr(-10,-116,20,24,6,'#ffcf3a',5); g.rest()
def mop(g,x,y,a): g.ln([(x-6,y-120),(x+30,y+170)],INK,17); g.ln([(x-6,y-120),(x+30,y+170)],'#c98a4a',9); [g.ln([(x+30,y+164),(x-12+i*17,y+206)],INK,16) for i in range(6)]; [g.ln([(x+30,y+164),(x-12+i*17,y+206)],'#e8ecf4',9) for i in range(6)]
def eflag(g,x,y,h=560,w=250,t=0): g.ln([(x,y),(x,y-h)],INK,20); g.ln([(x,y),(x,y-h)],'#c8ccd8',10); g.ell(x,y-h-10,14,14,'#ffcf3a',4); flag(g,x+8,y-h+10,w,w*.66,t=t,eu=True)
def folk(g,x,y,s,i):
    c=['#d9483b','#4f86c0','#2f8f6b','#f3b52a','#7a5ad0','#e86a9a','#5a6478'][i%7]; k=['#f0c8a8','#dfa77c','#c98c60','#f6d6c0'][i%4]; h=['#3a2620','#d8a850','#1d1a22','#8a5a34','#c8502a'][(i*3)%5]
    g.at(x,y,s); g.rr(-24,-70,20,70,5,'#40557f',5); g.rr(4,-70,20,70,5,'#40557f',5); g.blob([(-34,-64),(-38,-130),(0,-150),(38,-130),(34,-64)],c,5); g.ell(0,-186,38,42,k,5); g.blob([(-40,-190),(-34,-226),(0,-240),(36,-226),(40,-190),(10,-208)],h,5); g.rest()
def eub(g,x,y,s=1,lit=None):
    """a made up glass office"""
    g.at(x,y,s); g.poly([(-330,0),(-300,-560),(-60,-640),(300,-590),(340,0)],'#a8c8e0',8); g.c.save(); g.c.new_path(); g.c.move_to(-330,0); [g.c.line_to(*p) for p in ((-300,-560),(-60,-640),(300,-590),(340,0))]; g.c.close_path(); g.c.clip()
    [g.rr(-296+i*76,-540+j*88,56,62,3,'#e4f4ff' if (i*5+j*3)%4 else '#ffe9a8',4) for i in range(8) for j in range(6)]; g.c.restore(); g.rr(-90,-110,180,110,4,'#5a7a9a',6); g.ln([(0,-110),(0,0)],w=5); g.rest()
# ---------------------------------------------------------------- places
@bg
def bxl(g):
    room(g,'#e4dccb','#a8785a',810,wood=True); g.rr(-10,-10,W+20,40,0,'#fff',4); g.rr(700,110,520,420,6,'#fff',8); g.rect(724,134,472,372,'#b8cad8'); eub(g,960,506,.55); [g.rect(x,134,14,372,'#fff') for x in (874,1032)]; [g.ln([(740+i*52,150+(i*67)%300),(730+i*52,186+(i*67)%300)],(1,1,1,.7),4) for i in range(9)]
    g.rr(700,110,520,420,6,None,8)
    for x,n,sd in ((90,44,1),(270,58,2),(440,36,3),(1420,52,5),(1590,40,6),(1780,60,7)): stack(g,x,812,n,160,sd)
@bg
def boom(g):
    sky(g,'#f0a868','#ffd89a','#fff2cc'); g.ell(960,250,100,100,'#fff6d0',0); cloud(g,300,160,1,'#fff2dc'); cloud(g,1500,130,1.1,'#fff2dc'); g.blob([(-60,820),(300,640),(900,700),(1500,620),(1990,720),(1990,900),(-60,900)],'#c8b060',5); g.rect(0,826,W,260,'#b89a78'); g.rect(0,826,W,24,'#dcc8a4'); g.ln([(0,826),(W,826)],w=5); g.ln([(0,850),(W,850)],w=4)
@bg
def village(g):
    sky(g,'#7fcaf0','#cdeaf4','#fdf6e0'); cloud(g,380,130,1.0); cloud(g,1500,170,.9)
    for i,(x,c) in enumerate(((-40,'#f0dcb0'),(190,'#e8c8a8'),(420,'#f4ead0'),(1230,'#f0d4b0'),(1470,'#dcd8c0'),(1710,'#f0c8a8'))): bld(g,x,830,220,320+((i*71)%110),c,'mansard',cols=3,rows=3,lw=5,seed=i,wc='#9fc4d8',shutter='#6f9ab0',ww=.3)
    g.rr(680,360,520,470,4,'#f4ecd8',7); g.poly([(660,364),(940,230),(1220,364)],'#6b7a93',7); g.rr(890,150,100,130,4,'#f4ecd8',6); g.poly([(880,154),(940,80),(1000,154)],'#6b7a93',6); clock(g,940,214,32,4,10); g.txt('MAIRIE',940,410,60,'#2f4170'); [g.rr(720+i*120,460,76,110,4,'#9fc4d8',5) for i in range(4)]
    g.rect(0,826,W,260,'#d8cbb0'); g.ln([(0,826),(W,826)],w=5)
    for j,y in enumerate((60,)): g.ln([(0,y),(480,y+60),(960,y+20),(1440,y+60),(W,y)],w=4,curve=True); [g.poly([(40+i*96,y+20+30*math.sin(i*.65)),(84+i*96,y+20+30*math.sin(i*.65)),(62+i*96,y+72+30*math.sin(i*.65))],['#3f6fc0','#ffffff','#d9483b'][i%3],4) for i in range(20)]
@bg
def imf(g):
    room(g,'#e8e4d8','#8a93a8',800); [ (g.rr(x-46,120,92,680,4,'#f8f4ea',7),g.rr(x-66,90,132,40,4,'#f8f4ea',6),g.rr(x-66,770,132,36,4,'#f8f4ea',6),[g.ln([(x-22+k*22,140),(x-22+k*22,766)],'#dcd6c4',5) for k in range(3)]) for x in (140,560,1360,1780)]
    g.rr(-10,-10,W+20,70,0,'#c8b88a',5); g.ell(960,300,150,150,'#8fc8e4',7); [g.ell(960,300,r_,150,None,4) for r_ in (60,110)]; g.ln([(810,300),(1110,300)],w=4); g.ln([(828,230),(1092,230)],w=4); g.ln([(828,370),(1092,370)],w=4); g.rr(700,490,520,96,10,'#2f4170',7); g.txt('MONEY FUND',960,540,64,'#ffe9b0')
@bg
def savanna(g):
    sky(g,'#6fc0ee','#cfe8ec','#fff0cc'); g.ell(1600,170,86,86,'#fff2a8',0); g.blob([(-60,740),(400,650),(1000,700),(1500,640),(1990,700),(1990,1100),(-60,1100)],'#e0b46a',6); r=R(8); [g.blob([(x,y),(x+46,y-8),(x+88,y+2),(x+44,y+12)],'#c89a52',0) for x,y in [(r.random()*W,800+r.random()*260) for _ in range(26)]]
    for x,y,s in ((230,720,1.0),(1780,700,.8)): g.at(x,y,s); g.ln([(0,0),(8,-120),(-40,-200)],INK,28); g.ln([(8,-120),(60,-196)],INK,22); g.ln([(0,0),(8,-120),(-40,-200)],'#8a5a34',18); g.ln([(8,-120),(60,-196)],'#8a5a34',13); g.blob([(-190,-196),(-120,-252),(20,-268),(150,-240),(200,-190),(20,-176)],'#7a9a4a',6); g.rest()
    for x,c in ((500,'#e8c090'),(720,'#d89a70')): g.rr(x-84,590,168,110,4,c,6); g.poly([(x-100,594),(x-88,560),(x+88,560),(x+100,594)],'#8fa0ac',6); g.rr(x-22,630,44,70,3,'#3f6f8f',4); g.rr(x+36,622,34,32,2,'#8fc4dc',4)
@bg
def ecb(g):
    room(g,'#dfe6f0','#7a869c',810); g.rr(80,90,460,560,6,'#bfe0f2',8); [bld(g,96+i*146,646,136,260+((i*97)%170),['#9ab0c8','#b8c4d4','#8aa4bc'][i%3],None,cols=4,rows=6,lw=4,seed=i,wc='#e4f4ff') for i in range(3)]; g.rr(80,90,460,560,6,None,8); g.ln([(310,90),(310,650)],w=6); g.at(1290,350); g.ell(10,14,236,236,(0,0,0,.2),0)
    for q,c in ((236,'#2b2b33'),(200,'#f4ead8'),(156,'#d9483b'),(112,'#f4ead8'),(68,'#2f8f6b')): g.ell(0,0,q,q,c,6)
    g.ell(0,0,32,32,'#ffd21f',5); g.txt('2%',0,1,30,INK); [g.txt(l,math.cos(a)*178,math.sin(a)*178,27,INK) for l,a in (('10%',-.8),('0%',.5),('7%',2.2),('11%',-2.4))]; g.rest(); plant(g,1760,810,2.1); g.rr(640,120,300,110,10,'#1f3fa8',6); g.txt('INFLATION',790,176,54,'#ffd21f')
@bg
def athens(g):
    sky(g,'#6fc4ee','#cfeaf2','#fff2d4'); g.ell(1640,150,76,76,'#fff2a8',0); g.blob([(420,700),(620,420),(860,350),(1180,360),(1380,470),(1560,700)],'#c8b48a',6)
    g.rr(720,310,520,44,3,'#f8f0dc',5); [g.rr(740+i*68,170,34,140,3,'#f8f0dc',5) for i in range(8)]; g.poly([(700,172),(980,80),(1260,172)],'#f8f0dc',6); g.rr(700,160,560,22,3,'#f8f0dc',5)
    for i in range(9): bld(g,-40+i*226,830,200,190+((i*83)%130),['#f8f4ea','#f0e4cc','#ffffff','#f4dcc0'][i%4],None,cols=3,rows=3,lw=5,seed=i,wc='#8fb8d0',shutter='#5a8ab0' if i%2 else None,ww=.3)
    g.rect(0,826,W,260,'#b8b4ac'); g.ln([(0,826),(W,826)],w=5); [g.rect(40+i*240,1010,130,12,'#fff') for i in range(9)]
@bg
def council(g):
    room(g,'#f0e4c8','#9a7a5a',800,wood=True); g.rr(-10,-10,W+20,40,0,'#fff',4); g.rr(760,90,400,300,6,'#fff',8); g.rect(782,112,356,256,'#a8dcf2'); g.blob([(782,368),(860,250),(1000,220),(1138,300),(1138,368)],'#c8b48a',4); [g.rr(890+i*34,176,16,50,1,'#f8f0dc',3) for i in range(5)]; g.poly([(880,178),(966,140),(1052,178)],'#f8f0dc',4); g.rr(760,90,400,300,6,None,8); plant(g,1800,800,1.8); [g.rr(150+i*200,140,150,190,4,'#a8743f',5) or g.rr(166+i*200,156,118,158,2,'#e8dcc0',4) for i in range(2)]; clock(g,1480,200,70,10,8)
def seats(g,y0,rows,c='#2f5fb8'):
    for j in range(rows):
        s=1+j*.24; y=y0+j*96; n=int(26/s)
        for i in range(-n//2,n//2+1): x=960+i*96*s+(j%2)*48*s; yy=y+abs(i*s)**1.6*1.3; g.rr(x-34*s,yy-70*s,68*s,80*s,14*s,c,4)
        P=[(960+q*20,y+20*s+abs(q*20/96)**1.6*1.3) for q in range(-52,53,4)]; g.poly(P+[(p[0],p[1]+34*s) for p in P[::-1]],'#d8b88a',5)
@bg
def parl(g):
    g.rect(0,0,W,H,'#e8eef4'); [g.rr(-20+i*330,30,300,330,4,'#f8fafc',4) for i in range(6)]; g.at(960,190); g.rr(-250,-120,500,250,10,'#1f3fa8',7); [star5(g,math.sin(k*math.pi/6)*88,-math.cos(k*math.pi/6)*88+4,15,lw=2) for k in range(12)]; g.rest(); [flag(g,120+i*160,110,120,80) or g.rr(120+i*160,110,120,80,2,[ '#d9483b','#f3c93a','#2f8f6b'][i%3],4) for i in range(3)]; [g.rr(1380+i*160,110,120,80,2,['#4f86c0','#f08a24','#ffffff'][i%3],4) for i in range(3)]
    seats(g,470,4); g.rect(0,930,W,160,'#6a7ea8')
@bg
def lot(g):
    sky(g,'#9ab4cc','#cfdce6','#eef0ee'); cloud(g,300,150,1.3); cloud(g,1500,120,1.4); eub(g,1420,800,1.0); [eflag(g,1000+i*70,800,300-i*0,90) for i in range(1)]; g.rect(0,796,W,290,'#6a707c'); g.ln([(0,796),(W,796)],w=5); [g.poly([(140+i*330,1080),(210+i*300,820),(222+i*300,820),(156+i*330,1080)],'#fff',0) for i in range(6)]
    g.rr(150,330,20,480,3,'#8a90a0',5); g.rr(40,110,240,240,24,'#1f5fc8',9); g.txt('P',160,232,220,'#fff')
@bg
def greek(g):
    sky(g,'#3fb0ec','#b8e8f6','#fff6dc'); g.ell(1560,170,84,84,'#fff2a8',0); g.rect(0,470,W,250,'#2f94cc'); g.ln([(0,470),(W,470)],w=4); [g.ln([(x,500+((x*7)%170)),(x+66,500+((x*7)%170))],(1,1,1,.6),5) for x in range(20,W,118)]
    g.blob([(-60,560),(40,400),(300,330),(560,430),(700,560),(560,600),(-60,640)],'#d8c090',6)
    for i,(x,y) in enumerate(((60,470),(190,420),(330,430),(450,480),(130,540),(290,520),(430,560))): g.rr(x,y-70,110,90,6,'#fff',5); g.rr(x+40,y-34,30,54,3,'#2f6fc0',4)
    for x,y in ((245,350),(500,410)): g.c.new_path(); g.c.arc(x,y,44,math.pi,0); g.c.close_path(); g.paint('#2f6fc0',5); g.ln([(x,y-44),(x,y-72)],w=5); g.ln([(x-10,y-62),(x+10,y-62)],w=5)
    g.blob([(-40,720),(400,690),(1000,716),(1500,684),(1980,710),(1980,1120),(-40,1120)],'#f6e0aa',5)
def hay(g,x,y,w,h):
    g.rect(x,y,w,h,'#bfe0ea'); g.rect(x,y+h*.7,w,h,'#9cc474'); g.blob([(x+w*.1,y+h*.92),(x+w*.16,y+h*.45),(x+w*.45,y+h*.2),(x+w*.8,y+h*.42),(x+w*.9,y+h*.92)],'#e8c04a',5); [g.ln([(x+w*(.2+.1*i),y+h*.8),(x+w*(.26+.09*i),y+h*.5)],'#b8902a',4) for i in range(6)]; g.rr(x+w*.34,y+h*.52,w*.34,h*.13,8,'#2b2430',4); [g.ell(x+w*q,y+h*.585,11,9,'#fff',2) for q in (.43,.58)]; [g.ell(x+w*q,y+h*.585,4,5,INK,0) for q in (.44,.59)]
def loco(g,x,y,w,h): g.rect(x,y,w,h,'#d8c8a0'); g.rr(x+w*.2,y+h*.45,w*.5,h*.26,5,'#3a3a44',4); g.rr(x+w*.12,y+h*.3,w*.2,h*.42,4,'#5a5a68',4); g.rr(x+w*.58,y+h*.26,w*.08,h*.2,2,'#3a3a44',4); [g.ell(x+w*q,y+h*.76,14,14,'#7a7a88',4) for q in (.22,.42,.62)]; g.ell(x+w*.7,y+h*.16,18,12,'#fff',0); g.ell(x+w*.84,y+h*.12,24,15,'#fff',0)
@bg
def salotto(g):
    room(g,'#8a5a4a','#6a4030',800,stripe='#7e5042',wood=True); g.rr(-10,-10,W+20,46,0,'#e8d8b0',5)
    frame(g,190,130,230,170,loco); frame(g,170,390,240,180,hay); g.rr(1190,90,300,400,2,'#b88a72',0); g.ln([(1340,70),(1340,92)],INK,8); [frame(g,1580,110+i*220,190,160,lambda g,x,y,w,h,i=i:(g.rect(x,y,w,h,'#e8dcc0'),g.ell(x+w/2,y+h*.44,30,34,'#d8b898',4),g.blob([(x+w*.2,y+h+6),(x+w*.3,y+h*.74),(x+w*.7,y+h*.74),(x+w*.8,y+h+6)],['#4a4a5a','#7a6a5a'][i],4))) for i in range(2)]
    g.rr(1180,640,560,130,30,'#3f6a4a',6); g.rr(1140,680,110,110,26,'#4f7a5a',6); g.rr(1680,680,110,110,26,'#4f7a5a',6); g.rr(1230,700,470,90,16,'#5a8a68',6)
@bg
def palazzo(g):
    sky(g,'#8fc8ea','#dcecf0','#fbf0da'); g.rr(210,60,1500,1100,4,'#d8b48a',8); [g.ln([(210,120+i*62),(1710,120+i*62)],'#c8a076',4) for i in range(17)]; g.rr(170,30,1580,50,4,'#e8cca4',7)
    for x in (300,540,1290,1530): g.rr(x,170,130,230,4,'#6a8498',7); g.poly([(x-18,170),(x+65,120),(x+148,170)],'#e8cca4',6); g.rr(x,560,130,230,4,'#6a8498',7); g.rr(x-14,790,158,20,3,'#e8cca4',5)
    g.rr(820,130,280,440,4,'#4a3a34',8); [g.rr(q,110,34,470,3,'#e8cca4',6) for q in (786,1100)]; g.poly([(764,118),(960,50),(1156,118)],'#e8cca4',7)
def balcfront(g): g.rr(690,560,540,40,4,'#e8d4b0',7); [g.blob([(712+i*52,600),(700+i*52,640),(712+i*52,690),(736+i*52,690),(748+i*52,640),(736+i*52,600)],'#f0dcb8',5) for i in range(10)]; g.rr(670,686,580,40,4,'#e8d4b0',7); [g.poly([(q,726),(q+56,726),(q+30,790),(q,790)],'#d8b88c',6) for q in (730,1130)]
@bg
def augoff(g):
    room(g,'#d8d0c0','#8a6a50',810,wood=True); g.rr(140,110,440,360,6,'#fff',8); g.rect(162,132,396,316,'#bcd0dc'); eub(g,360,448,.42); g.rr(140,110,440,360,6,None,8); [g.rr(1380,150+i*170,420,18,3,'#8a5a34',5) for i in range(3)]; [g.rr(1400+i*46,150+j*170-(90+(i*j*13)%36),40,90+(i*j*13)%36,2,['#7a2a2a','#2f5a4a','#3a4a7a','#8a6a2a'][(i+j)%4],4) for j in range(3) for i in range(8)]
@bg
def flatbnb(g):
    room(g,'#f4ecdc','#c99a62',800,wood=True); g.rr(-10,-10,W+20,40,0,'#fff',4); g.rr(220,110,360,420,6,'#fff',8); g.rect(242,132,316,376,'#8fd0f0'); [bld(g,250+i*104,508,96,130+((i*67)%90),['#fff','#f3d8a8','#f4b8a0'][i],'tile',cols=2,rows=2,lw=3,seed=i) for i in range(3)]; g.rr(220,110,360,420,6,None,8); g.rr(760,150,420,150,10,'#fff',6); g.txt('LIVE',970,196,54,'#d9483b'); g.txt('LAUGH LEAVE',970,254,50,'#2f8f6b')
    g.rr(1200,560,560,170,40,'#e07a5a',6); g.rr(1160,620,120,170,34,'#e88a6a',6); g.rr(1690,620,120,170,34,'#e88a6a',6); g.rr(1260,680,440,90,18,'#f0a080',6)
@bg
def kidroom(g):
    room(g,'#a8d0e4','#c08a5a',800,wood=True); [star5(g,150+(i*263)%1700,90+(i*97)%360,16,'#fff2a8',3) for i in range(12)]; g.rr(1500,170,300,20,3,'#a8743f',5); [(g.rr(1530+i*84,120,36,50,4,'#ffcf3a',4),g.rr(1522+i*84,162,52,10,2,'#8a5a34',3)) for i in range(3)]; g.rr(1000,120,300,240,3,'#fff',5); g.txt('FAUSTO',1150,170,48,'#d9483b'); g.ell(1150,260,46,46,'#dfa77c',5); g.blob([(1102,252),(1110,212),(1150,196),(1190,212),(1198,252),(1150,232)],'#2a1c1a',4)
    g.rr(640,610,900,170,18,'#ffffff',7); g.rr(1520,520,40,300,6,'#8a5a34',6); g.rr(620,640,34,180,6,'#8a5a34',6)
@bg
def fausroom(g):
    room(g,'#e8d8b8','#a87a52',800,wood=True); g.rr(200,120,300,300,6,'#2a3054',8); [g.ell(230+(i*83)%240,150+(i*57)%230,4,4,'#fff',0) for i in range(12)]; g.ell(420,190,34,34,'#fff2c0',0); g.rr(1120,90,380,520,3,'#fffaf0',7); g.txt('THE DREAM',1310,146,62,'#d9483b'); cabinet(g,1230,570,160,4,'#8fb0c0'); g.blob([(1440,250),(1420,222),(1396,238),(1440,290),(1484,238),(1460,222)],'#e86a9a',5); g.blob([(1190,470),(1170,442),(1146,458),(1190,510),(1234,458),(1210,442)],'#e86a9a',5)
@bg
def queue(g):
    sky(g,'#7fb8e0','#cfe4ee','#fbf4e0'); cloud(g,300,140,1.1); cloud(g,820,100,.8); g.blob([(-60,700),(400,600),(900,640),(1500,580),(1990,640),(1990,1100),(-60,1100)],'#9ccc7c',6); eub(g,1560,640,.5); g.poly([(1520,640),(1600,640),(1500,760),(700,860),(500,1100),(-60,1100),(-60,980),(420,800),(1380,700)],'#d8c8a4',6)
@bg
def juryr(g):
    room(g,'#dce4f0','#6a7a9c',800); g.rr(-10,-10,W+20,46,0,'#fff',4); [g.rr(60+i*620,80,540,20,3,'#fff',4) for i in range(3)]; g.at(1330,250); g.rr(-230,-120,460,240,10,'#1f3fa8',7); [star5(g,math.sin(k*math.pi/6)*84,-math.cos(k*math.pi/6)*84,15,lw=2) for k in range(12)]; g.rest(); g.rr(120,170,380,250,6,'#fff',7); g.txt('INTERVIEWS',310,232,54,'#2f4170'); g.txt('TODAY: 1 PLACE',310,300,38,'#d9483b'); g.txt('170,000 PEOPLE',310,358,38,'#2b2b33')
@bg
def fcafe(g):
    sky(g,'#5fbcee','#c8eaf6','#fff6dc'); cloud(g,300,120,.9)
    for x,c in ((-60,'#ffffff'),(1460,'#f8e8c8'),(1700,'#ffffff')): g.rr(x,300,300,530,4,c,6); g.poly([(x-14,300),(x+20,250),(x+280,250),(x+314,300)],'#d0704a',6); [g.rr(x+36+q*140,360,80,100,4,'#8fc4dc',5) for q in range(2)]
    g.rr(420,250,1000,580,4,'#fff4dc',8); g.poly([(396,254),(440,180),(1400,180),(1444,254)],'#d0704a',7); g.rr(560,280,720,110,10,'#2f6f8f',7); g.txt("CAFE FAUSTO",920,336,86,'#ffe9b0'); g.rr(480,480,420,250,6,'#bfe6f4',7); g.rr(1040,470,220,360,6,'#2f6f8f',7); g.rr(1068,500,164,200,4,'#bfe6f4',5); [g.poly([(460+i*66,410),(526+i*66,410),(526+i*66,456),(493+i*66,476),(460+i*66,456)],['#d9483b','#fff'][i%2],5) for i in range(13)]
    g.rect(0,826,W,260,'#e4d4b0'); g.ln([(0,826),(W,826)],w=5); r=R(4); [g.ell(r.random()*W,850+r.random()*220,40,9,'#d4c09a',0) for _ in range(40)]
if __name__=='__main__':
    P=[JC,JCY,ASI,WIF,RIV,WOR,CAT]+MINS+[DIR,DIR2,KID,ALX,ALS,ALC,MEG,MAYR,COL,AUG,FAU,FAW,FAS,TOU]
    g=G(); g.rect(0,0,W,H,'#dfe6ea')
    for i,c in enumerate(P): x=80+(i%14)*136; y=430+(i//14)*480; char(g,c,x,y,.6,1,0.5,0,['hip','open','chest'][i%3],'smile'); g.txt(c['n'],x,y+22,22,INK)
    g.sf.flush(); cv2.imwrite('c1.png',g.arr[:,:,:3])
    N=['bxl','boom','village','imf','savanna','ecb','athens','council','parl','lot','greek','salotto','palazzo','augoff','flatbnb','kidroom','fausroom','queue','juryr','fcafe']; sh=np.zeros((-(-len(N)//4)*300,2132,3),np.uint8)
    for i,k in enumerate(N): g=G(); B[k](g); g.sf.flush(); sh[(i//4)*300:(i//4)*300+300,(i%4)*533:(i%4)*533+533]=cv2.resize(g.arr[:,:,:3],(533,300),interpolation=cv2.INTER_AREA)
    cv2.imwrite('c2.png',sh)
    g=G(); g.rect(0,0,W,H,'#dfe6ea'); jet(g,250,150,1); flame(g,500,260,1,1); stack(g,680,300,24,170,1); oldpc(g,900,300,1); rphone(g,1180,280,1.2); rover(g,1560,300,1); well(g,250,800,1); eumap(g,640,760,1); budgie(g,960,650,1.4,1); psign('NO')(g,1200,800,0); mega(g,1400,560,0); beer(g,1600,560,0); mop(g,1760,560,0); pen(g,1400,760,0); frappe(g,1560,760,0); [folk(g,100+i*80,1040,.6,i) for i in range(12)]; dart(g,1200,960,1); recv()(g,1400,960,0); g.txt('Я ЗА МИР',1650,960,70,INK,'Nunito Black'); g.txt('ПРИВЕТ',1650,1030,50,INK,'Baloo 2 ExtraBold'); g.sf.flush(); cv2.imwrite('c3.png',g.arr[:,:,:3])
