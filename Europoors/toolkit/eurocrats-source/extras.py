"""Spare Berlin/Brussels characters, backgrounds and props drawn for the rejected second video.
The drawings are in style. The story, counters and jokes they came from were NOT liked: do not reuse those."""
from core import *
from bgs import B,bg
def board_hat(g,w,h):
    g.blob([(-w*.5,-h*.28),(-w*.44,-h*.5),(w*.44,-h*.5),(w*.52,-h*.28)],'#2b2b3a',5); g.poly([(-w*.72,-h*.52),(-w*.02,-h*.72),(w*.74,-h*.54),(w*.04,-h*.36)],'#3a3a4c',5); g.ln([(w*.02,-h*.54),(w*.56,-h*.46),(w*.58,-h*.16)],'#ffcf3a',6); g.ell(w*.58,-h*.12,8,12,'#ffcf3a',3)
def cap_hat(col,badge=True):
    def f(g,w,h):
        g.blob([(-w*.56,-h*.3),(-w*.6,-h*.56),(0,-h*.7),(w*.62,-h*.58),(w*.56,-h*.3)],col,5); g.rr(-w*.52,-h*.36,w*1.06,20,6,dk(col,.35),4); g.blob([(w*.1,-h*.28),(w*.72,-h*.24),(w*.66,-h*.18),(w*.1,-h*.2)],dk(col,.5),4)
        if badge: g.ell(w*.12,-h*.46,13,13,'#ffcf3a',4)
    return f
def ball_cap(g,w,h):
    g.blob([(-w*.55,-h*.24),(-w*.52,-h*.52),(0,-h*.66),(w*.5,-h*.52),(w*.54,-h*.26)],'#d9483b',5); g.blob([(w*.2,-h*.3),(w*.86,-h*.24),(w*.8,-h*.17),(w*.2,-h*.2)],'#b83a30',4)
MJ=dict(n='MJ',skin='#f3c9a4',hair='swoop',hc='#b07a3c',top='jacket',tc='#4f7fb8',sh='#ffffff',pc='#3b4154',sc='#f2f2f2',nose='round',jaw=.82,bw=122,wa=98,hw=148,hh=172,cape=1)
MJG=dict(MJ,top='gown',tc='#2b2b3a',sh='#ffffff',trim='#ffcf3a',skirt=True,wa=112,hat=board_hat)
MJO=dict(MJ,cape=None,top='suit',tc='#8a7a5a',sh='#efe8d4',tie='#5a4a3a',pc='#6a5d44',sc='#3a2f26',must='#8a5a2a',cuff='#efe8d4')
MAM=dict(n='MAM',skin='#eebb92',hair='bun',hc='#3a2620',top='dress',tc='#c8385a',skirt=True,pc='#eebb92',sc='#4a2f3a',nose='big',lash=1,jaw=.95,bw=126,wa=128,be=12,leg=118,hw=150,hh=160,pw=30)
KLA=dict(n='KLA',skin='#f4d0b4',hair='side',hc='#c9c4b8',brc='#a8a294',top='vest',tc='#5a7a5a',sh='#e8eef4',pc='#8a7f6a',sc='#4a3a2a',nose='long',glasses='#3a3a44',must='#c9c4b8',jaw=.85,bw=126,wa=112,be=8,leg=160,hw=142,hh=178,cuff='#ffffff')
NOT=dict(n='NOT',skin='#ecd0b8',hair='bald',hc='#e4e4ea',brc='#e4e4ea',top='suit',tc='#2a2a34',tie='#6a2a34',pc='#2a2a34',sc='#1c1c22',nose='long',beard='full',bc='#e4e4ea',glasses='#8a6a2a',jaw=.8,bw=116,wa=100,hw=144,hh=176,cuff='#ffffff')
JAK=dict(n='JAK',skin='#f0c19a',hair='short',hc='#d8a850',top='hoodie',tc='#7a4fd0',pc='#444',sc='#fff',nose='small',shades=1,jaw=.9,bw=132,wa=110,hw=148,hh=170,hat=ball_cap)
FPA=dict(n='FPA',skin='#f4d0b8',hair='bun',hc='#7a4a34',top='jacket',tc='#7a7488',sh='#e8e0f0',pc='#5a5468',sc='#2a2632',nose='long',glasses='#2a2a35',lash=1,jaw=.78,bw=112,wa=94,leg=145,hw=138,hh=168,cuff='#e8e0f0',pw=38)
JUD=dict(n='JUD',skin='#ecc0a0',hair='side',hc='#8a8a92',top='gown',tc='#6a1f2e',trim='#4a1420',jabot=1,skirt=True,pc='#2a2a34',sc='#1c1c22',nose='big',jaw=1,bw=150,wa=140,be=20,leg=140,hw=150,hh=170)
OFF=dict(n='OFF',skin='#d9a07a',hair='short',hc='#2a2024',top='jacket',tc='#2f4a7a',sh='#cfe0f4',pc='#263a5e',sc='#1c1c22',nose='big',must='#2a2024',jaw=.95,bw=138,wa=118,be=10,hw=148,hh=168,hat=cap_hat('#2f4a7a'),cuff='#cfe0f4')
TAX=dict(n='TAX',skin='#f0d4c0',hair='side',hc='#3a3a44',top='suit',tc='#6a6a72',tie='#2f6650',pc='#6a6a72',sc='#1c1c22',nose='long',glasses='#1c1c24',jaw=.72,chin=.54,bw=112,wa=92,leg=170,hw=134,hh=186,cuff='#ffffff')
REP=[dict(n='R1',skin='#f4d0b4',hair='long',hc='#d8b050',lash=1,top='suit',tc='#2f6a6a',tie=None,pc='#2f6a6a',sc='#222',nose='small',jaw=.76,bw=110,wa=90,hw=138,hh=166,cuff='#fff'),
 dict(n='R2',skin='#ecc09a',hair='short',hc='#5a3a28',top='suit',tc='#8a3a3a',tie='#fff',pc='#8a3a3a',sc='#222',nose='big',beard='stubble',bc='#5a3a28',jaw=.95,bw=140,wa=116,leg=162,cuff='#fff'),
 dict(n='R3',skin='#d9a27a',hair='bald',hc='#2a2024',top='suit',tc='#3a4a7a',tie='#f3c93a',pc='#3a4a7a',sc='#222',nose='round',must='#2a2024',jaw=1,bw=140,wa=146,be=30,leg=120,hw=150,hh=160,cuff='#fff')]
LEN=dict(n='LEN',skin='#e6b48e',hair='pony',hc='#c8502a',top='tee',tc='#f3c93a',short=True,pc='#4a6a9a',sc='#fff',nose='small',lash=1,jaw=.78,bw=106,wa=88,hw=142,hh=166,pw=38,aw=30,cape=1)
CO1=dict(n='CO1',skin='#ecc0a0',hair='bald',hc='#a08a7a',top='vest',tc='#a86a3a',sh='#f4ecd8',pc='#6a5a4a',sc='#3a2f26',nose='big',jaw=1,bw=140,wa=140,be=26)
CO2=dict(n='CO2',skin='#c98c60',hair='curly',hc='#2a1c20',top='dress',tc='#4a7ab0',skirt=True,pc='#c98c60',sc='#222',nose='round',lash=1,jaw=.9,bw=118,wa=112,leg=130,pw=30)
CO3=dict(n='CO3',skin='#f6d8c0',hair='side',hc='#c8703a',top='shirt',tc='#8ab08a',pc='#4a4a5a',sc='#222',nose='long',glasses='#8a2a3a',jaw=.75,bw=110,wa=90,leg=160)

def cobble(g,y,c):
    g.rect(0,y,W,H-y,c); r=R(1)
    for i in range(90): x=r.random()*W; yy=y+16+r.random()*(H-y-20); g.rr(x,yy,46+r.random()*40,10,5,dk(c,.07),0)
def star5(g,x,y,r,c='#ffd21f',lw=4,rot=0): g.poly([(x+math.sin(k*math.pi/5+rot)*(r if k%2==0 else r*.42),y-math.cos(k*math.pi/5+rot)*(r if k%2==0 else r*.42)) for k in range(10)],c,lw)
# ---------- props held in hands (origin = grip point)
def bottle(g,x,y,s=1,label='JUERGENS',sub='WATER',cap=True,rot=0,col='#bfe6f8',tie=False):
    g.at(x,y,s,None,rot); g.blob([(-26,-52),(-30,-20),(-30,60),(-24,74),(24,74),(30,60),(30,-20),(26,-52),(13,-76),(-13,-76)],col,5)
    g.c.save(); g.c.rectangle(-27,-34,54,104); g.c.clip(); g.rect(-30,-30,60,110,(.45,.75,.95,.55)); g.c.restore()
    g.rr(-12,-92,24,20,3,'#dff3fb',4)
    if cap: g.rr(-15,-106,30,20,5,'#1f3fa8',4)
    g.rr(-31,-10,62,52,2,'#ffffff',4); w=g.tw(label,'Lilita One',17); g.txt(label,0,6,min(17,17*54/w),'#1f3fa8'); w=g.tw(sub,'Lilita One',19); g.txt(sub,0,27,min(19,19*54/w),'#d9483b')
    g.ln([(-20,-46),(-23,-24)],(1,1,1,.9),6)
    if tie: g.poly([(-9,-72),(9,-72),(5,-62),(-5,-62)],'#d9483b',3); g.poly([(-5,-62),(5,-62),(10,-28),(0,-16),(-10,-28)],'#d9483b',3)
    g.rest()
def binder(g,x,y,s=1,c='#d9483b',t='ORDNUNG',rot=0):
    g.at(x,y,s,None,rot); g.rr(-46,-66,96,120,6,c,5); g.rr(-46,-66,24,120,4,dk(c,.25),4); g.ell(-34,30,7,7,'#ddd',3); g.rr(-14,-48,56,30,3,'#fff',3); w=g.tw(t,'Lilita One',17); g.txt(t,14,-33,min(17,17*50/w),'#2b2b33'); g.rest()
def lasagna(g,x,y,s=1,t=0):
    g.at(x,y,s); g.poly([(-80,-26),(80,-26),(66,18),(-66,18)],'#e8f0f4',5); g.blob([(-76,-28),(-50,-44),(0,-40),(50,-46),(76,-28),(40,-20),(-40,-20)],'#e0653a',4); [g.ell(-46+i*31,-33+(i%2)*4,11,6,'#fff0b8',0) for i in range(4)]
    [g.ln([(-34+i*34+math.sin(t*4+i)*5,-56),(-30+i*34+math.sin(t*4+i+1)*7,-74),(-34+i*34+math.sin(t*4+i+2)*7,-94)],(1,1,1,.8),6,True) for i in range(3)]; g.rest()
def magnif(g,x,y,s=1,rot=0,lens=True):
    g.at(x,y,s,None,rot); g.rr(-8,-16,16,62,7,'#5a3a26',5); g.ell(0,-54,40,40,(.85,.96,1,.55),8); g.ln([(-20,-66),(-8,-78)],'#ffffff',6); g.rest()
def stampo(g,x,y,s=1,rot=0):
    g.at(x,y,s,None,rot); g.ell(0,-44,24,22,'#8a4f35',5); g.rr(-11,-30,22,46,6,'#8a4f35',5); g.rr(-46,14,92,26,6,'#5a3a26',5); g.rr(-42,38,84,12,2,'#d9483b',4); g.rest()
def paper(g,x,y,s=1,rot=0,lines=5,w=60,h=78,col='#fff'):
    g.at(x,y,s,None,rot); g.rr(-w/2,-h/2,w,h,3,col,4); [g.ln([(-w/2+9,-h/2+16+i*12),(w/2-9-(i%3)*7,-h/2+16+i*12)],'#8a90a0',3.5) for i in range(lines)]; g.rest()
def tome(g,x,y,s=1,n=26):
    g.at(x,y,s); [g.rr(-70+(i%3)*2,30-i*5,140,7,1,'#fff' if i%2 else '#eee8d8',2) for i in range(n)]; g.rest()
def briefc(g,x,y,s=1,t='BE',c='#7a4a2e'):
    g.at(x,y,s); g.rr(-18,-6,36,22,7,None,7); g.rr(-56,12,112,76,8,c,5); g.rr(-7,40,14,16,3,'#ffcf3a',3); g.rr(-46,20,38,28,3,'#fff',3); g.txt(t,-27,35,22,'#2b2b33'); g.rest()
def phone2(g,x,y,s=1,rot=0): g.at(x,y,s,None,rot); g.rr(-24,-46,48,84,9,'#24242e',5); g.rr(-18,-38,36,64,3,'#8fe0ff',0); g.rest()
def coinbag(g,x,y,s=1): g.at(x,y,s); g.blob([(-20,-40),(-52,0),(-56,40),(0,54),(56,40),(52,0),(20,-40)],'#c89a5a',5); g.poly([(-26,-58),(26,-58),(16,-38),(-16,-38)],'#c89a5a',5); g.ln([(-20,-39),(20,-39)],'#6a4a24',8); g.txt('25,000 €',0,12,24,'#4a3214'); g.rest()
def cobweb(g,x,y,s=1,k=1,rot=0,a=.95):
    if k<=0: return
    g.at(x,y,s,None,rot); n=5; c=(1,1,1,a)
    for i in range(n): an=i/(n-1)*1.5708; g.ln([(0,0),(math.cos(an)*110*k,math.sin(an)*110*k)],c,3)
    for q in (36,64,92):
        if q<110*k: P=[(math.cos(i/(n-1)*1.5708)*q*(1),math.sin(i/(n-1)*1.5708)*q) for i in range(n)]; Q=[]; [Q.extend([P[i],((P[i][0]+P[i+1][0])/2*.92,(P[i][1]+P[i+1][1])/2*.92)]) for i in range(n-1)]; g.ln(Q+[P[-1]],c,2.5)
    g.rest()
def robot(g,x,y,s=1,f=1,t=0,talk=0,arms='down',mood='smile',look=0,roll=0,item=None,tilt=0,sleepy=0):
    """cheerful shop robot with two claw hands, always visible"""
    g.at(x,y,s*f,s,tilt); lw=g.lw; g.lw=5; b=math.sin(t*3)*2
    g.rr(-58,-46,116,34,17,'#4a4f63',5); [ (g.ell(q,-18,20,20,'#2a2a34',5),g.ell(q,-18,9,9,'#c8ccd8',3),g.ln([(q,-18),(q+math.cos(roll)*14,-18+math.sin(roll)*14)],'#c8ccd8',4)) for q in (-38,0,38)]
    g.at(0,b); pos={'down':((-104,-96),(104,-96)),'up':((-118,-236),(118,-236)),'open':((-122,-150),(122,-150)),'wave':((-104,-96),(116,-250)),'hold':((-30,-104),(44,-104)),'case':((-104,-96),(98,-84)),'heart':((-20,-140),(28,-134)),'tape':((-104,-100),(126,-130))}[arms] if isinstance(arms,str) else arms
    def arm(sd,h):
        ax,ay=sd*62,-168; k,e=ikarm(ax,ay,h[0],h[1],62,sd); g.ln([(ax,ay),k,e],INK,25); g.ln([(ax,ay),k,e],'#9aa4b8',16); g.ell(k[0],k[1],11,11,'#c8ccd8',4); g.ell(ax,ay,14,14,'#c8ccd8',4)
        a=math.atan2(e[1]-k[1],e[0]-k[0]); g.at(e[0],e[1],1,None,a); g.ell(4,0,13,13,'#4a4f63',4); g.ln([(10,-6),(26,-17),(40,-9)],INK,15); g.ln([(10,-6),(26,-17),(40,-9)],'#ffb03a',8); g.ln([(10,6),(26,17),(40,9)],INK,15); g.ln([(10,6),(26,17),(40,9)],'#ffb03a',8); g.rest()
        return e[0]+math.cos(a)*30,e[1]+math.sin(a)*30
    g.rr(-66,-196,132,152,18,'#e8ecf4',5); g.rect(-62,-190,22,140,'#cfd6e4'); g.rr(-30,-160,60,40,6,'#1f3fa8',4); g.txt('H2O',0,-140,24,'#fff'); [g.ell(-18+i*18,-92,6,6,['#d9483b','#f3c93a','#58b368'][i],3) for i in range(3)]
    g.rr(-14,-216,28,24,4,'#9aa4b8',4)
    g.at(0,-262+math.sin(t*3+.6)*2,1,None,math.sin(t*2.2)*.03+talk*math.sin(t*22)*.02); g.ln([(0,-50),(0,-80)],w=6); g.ell(0,-86,11,11,'#d9483b' if int(t*2)%2 else '#ff8a7a',4); g.rr(-84,-54,168,106,26,'#e8ecf4',5); g.rr(-68,-40,136,78,16,'#16202e',5)
    bl=(t%2.9)<.12; eh=4 if bl or sleepy else 15; c='#7be0ff'
    for q in (-28,30): 
        if mood=='happy': g.ln([(q-13,-4),(q,-17),(q+13,-4)],c,7,True)
        else: g.rr(q-10+look*8,-10-eh,20,eh*2,8,c,0)
    if talk>.08: g.rr(-20,14,40,5+talk*15,5,c,0)
    elif mood=='sad': g.ln([(-16,26),(0,17),(16,26)],c,6,True)
    elif mood=='flat': g.ln([(-16,22),(16,22)],c,6)
    else: g.ln([(-18,14),(0,25),(18,14)],c,6,True)
    g.rest()
    if item: item(g)
    arm(-1,pos[0]); arm(1,pos[1]); g.rest(); g.rest(); g.lw=lw
def desk(g,x,y,w,h=210,c='#9a6a40'):
    g.rr(x+14,y+14,w-28,h,4,dk(c,.14),6); [g.rr(x+34+i*(w-68)/3,y+48,(w-68)/3-16,h-84,3,dk(c,.05),4) for i in range(3)]; g.rr(x,y-12,w,34,6,lt(c,.12),6)
def cabinet(g,x,y,w=150,n=4,c='#8fa09a'):
    h=n*98; g.rr(x,y-h,w,h,5,c,5); [ (g.rr(x+10,y-h+8+i*98,w-20,82,3,lt(c,.12),4),g.rr(x+w/2-22,y-h+22+i*98,44,20,3,'#fff',3),g.rr(x+w/2-18,y-h+56+i*98,36,10,5,'#4a5a54',3)) for i in range(n)]
# ---------- places
def tvtower(g,x,y,s=1):
    g.at(x,y,s); g.poly([(-16,0),(-7,-430),(7,-430),(16,0)],'#d8dce4',5); g.ell(0,-440,44,42,'#c8ccd8',5); [g.ell(-26+i*13,-436,4,4,'#5a6a86',0) for i in range(5)]; g.rr(-8,-560,16,84,2,'#e04a3a',4); g.rr(-8,-520,16,18,0,'#fff',3); g.ln([(0,-560),(0,-640)],w=7); g.rest()
def gate(g,x,y,s=1,c='#ecdcb8'):
    g.at(x,y,s); g.rr(-300,-270,600,60,3,c,5); g.rr(-280,-300,560,34,3,lt(c,.2),5); g.rr(-110,-350,220,52,3,c,5)
    for i in range(6): q=-285+i*106; g.rr(q,-212,40,204,3,lt(c,.15),5); [g.ln([(q+10+k*10,-204),(q+10+k*10,-14)],dk(c,.12),3) for k in range(3)]; g.rr(q-7,-214,54,14,2,c,4); g.rr(q-7,-12,54,14,2,c,4)
    # four horses and chariot, simple silhouette
    for i in range(4): q=-52+i*28; g.blob([(q,-352),(q+2,-388),(q+14,-402),(q+24,-394),(q+16,-380),(q+18,-352)],'#6fa08a',4)
    g.rr(56,-392,34,40,6,'#6fa08a',4); g.ln([(74,-392),(74,-440)],'#6fa08a',9); g.ell(74,-446,11,11,'#6fa08a',4); g.rest()
@bg
def berlin(g,grey=0):
    sky(g,*(('#7fc6ee','#c4e8f4','#fdf3dc') if not grey else ('#8a94a4','#aab2bc','#c8ccd0'))); cloud(g,330,170,1.1,'#fff' if not grey else '#b8bec8'); cloud(g,1300,120,.9,'#fff' if not grey else '#b8bec8')
    cs=['#e8cfa0','#d8a07a','#c8d0c0','#e8b48a','#d0c0d8'] if not grey else ['#a8a498','#9a948c','#a0a49c','#a89c90','#9a98a4']
    for i in range(12): bld(g,-30+i*168,800,160,240+((i*83)%150),cs[i%5],'tile' if i%3==0 else None,cols=3,rows=4,lw=4,seed=i,wc='#cfe6f0' if not grey else '#8a96a4')
    tvtower(g,1530,800,1.1); gate(g,560,832,1.15,'#ecdcb8' if not grey else '#b0a898'); cobble(g,826,'#d4c8b4' if not grey else '#9a9890'); g.ln([(0,826),(W,826)],w=5)
@bg
def berlin2(g): berlin(g,1)
@bg
def notar(g):
    g.rect(0,0,W,H,'#6a4630'); [ (g.rr(20+i*190,40,170,700,4,'#74503a',5),g.rr(44+i*190,70,122,640,4,'#6a4630',4)) for i in range(10)]
    r=R(6)
    for q in (60,1330):
        g.rr(q,90,520,560,6,'#4a2f20',7)
        for j in range(4):
            x=q+18
            while x<q+480: w=20+r.random()*22; h=84+r.random()*30; g.rr(x,90+130*(j+1)-h,w,h,2,['#8a3a3a','#3a5a4a','#3a4a7a','#a8843a','#6a4a6a'][int(r.random()*5)],3.5); g.ln([(x+5,90+130*(j+1)-h+16),(x+w-5,90+130*(j+1)-h+16)],'#e8d8a0',3); x+=w+2
            g.rr(q,90+130*(j+1),520,14,2,'#5a3a28',4)
    g.rr(690,70,520,420,6,'#3a2a20',7); g.rect(706,86,488,388,'#8a98b0'); bld(g,740,474,120,220,'#6a7488',None,cols=3,rows=4,lw=3); bld(g,900,474,140,280,'#5a6478',None,cols=3,rows=5,lw=3); bld(g,1070,474,110,190,'#6a7488',None,cols=2,rows=3,lw=3); [g.ln([(710+((i*97)%480),90+((i*53)%340)),(702+((i*97)%480),122+((i*53)%340))],(1,1,1,.35),3) for i in range(40)]; g.ln([(950,86),(950,474)],w=7); g.ln([(706,270),(1194,270)],w=6)
    g.rect(0,760,W,320,'#4a3020'); g.rr(-10,744,W+20,20,0,'#5a3a28',5); g.poly([(300,1080),(420,840),(1560,840),(1680,1080)],'#8a2f3a',5); g.poly([(380,1080),(480,868),(1500,868),(1600,1080)],None,4)
    cobweb(g,0,0,2.2); cobweb(g,1920,0,2.2,1,1.5708)
@bg
def amt(g):
    room(g,'#d9d8c0','#a8a090',800); g.rect(0,470,W,14,'#a8b0a0'); [cabinet(g,60+i*158,780) for i in range(3)]; paper(g,120,372,1.2,.05); [g.rr(250+i*4,384-i*8,90,9,1,'#fff',3) for i in range(5)]
    g.rr(620,110,250,300,3,'#fff',5); g.txt('PLEASE',745,170,44,'#d9483b'); g.txt('TAKE A',745,222,44,'#d9483b'); g.txt('NUMBER',745,274,44,'#d9483b'); g.txt('(there are none left)',745,340,22,'#7a7a88')
    clock(g,1010,180,64,4,58); g.rr(1530,90,320,370,4,'#fff6dc',5); g.txt('FORM OF',1690,140,36,'#3a6a8a'); g.txt('THE MONTH',1690,182,36,'#3a6a8a'); paper(g,1690,320,2.4,0,6)
    plant(g,1840,790,1.3); g.rr(1140,130,320,330,6,'#aebfc8',6); g.rect(1150,140,300,310,'#c8d4d8'); bld(g,1170,448,110,210,'#9aa0a0',None,cols=3,rows=4,lw=3); bld(g,1310,448,120,160,'#a8a49c',None,cols=3,rows=3,lw=3); g.ln([(1300,130),(1300,460)],w=6)
@bg
def split(g):
    g.rect(0,0,W/2,H,'#bfe4ee'); [g.ln([(x,0),(x,H)],'#a8d4e0',4) for x in range(0,960,96)]; [g.ln([(0,y),(W/2,y)],'#a8d4e0',4) for y in range(0,H,96)]
    g.c.save(); g.c.rectangle(960,0,960,H); g.c.clip(); star_burst(g,1440,430,1500,0,'#e8b83a','#f3cc5a'); g.c.restore()
    g.rect(0,760,960,320,'#d8c8a8'); g.ln([(0,760),(960,760)],w=5); g.rr(120,690,720,80,10,'#f4f6f8',6); g.rr(1290,640,300,440,6,'#8a2f3a',6); g.rr(1260,612,360,40,8,'#a83a48',6); g.ln([(960,0),(960,H)],w=12)
    # tap
    g.ln([(300,690),(300,400),(340,330),(420,320),(470,360),(470,410)],INK,58,True); g.ln([(300,690),(300,400),(340,330),(420,320),(470,360),(470,410)],'#c8ccd8',44,True); g.rr(240,440,40,18,6,'#c8ccd8',5); g.ell(228,449,20,20,'#5aa0d8',5); g.rr(442,404,56,22,5,'#aab0c0',5)
@bg
def peak(g):
    sky(g,'#4aa0e0','#a8dcf4','#ffeec8'); g.ell(1440,240,110,110,'#fff6c8',0); g.ell(1440,240,300,300,g.rg(1440,240,300,(1,1,.8,.5),(1,1,.8,0)),0)
    for i,(x,h,c) in enumerate(((200,420,'#8aa8c8'),(620,520,'#7a98bc'),(1240,470,'#8aa8c8'),(1700,560,'#7a98bc'))): g.poly([(x-420,1080),(x,1080-h-160),(x+420,1080)],c,5); g.poly([(x-92,1080-h-14),(x,1080-h-160),(x+92,1080-h-14),(x+40,1080-h-44),(x,1080-h-8),(x-44,1080-h-46)],'#fff',4)
    [cloud(g,x,y,s) for x,y,s in ((260,560,1.3),(1500,620,1.5),(900,520,1),(1800,470,1))]
    g.blob([(-60,1140),(120,1010),(500,950),(900,930),(1400,945),(1780,1010),(1980,1140)],'#8a9a6a',6); g.blob([(300,990),(700,952),(1100,950),(1200,980),(700,1000)],'#9aac78',0)
@bg
def shopin(g):
    room(g,'#dff0f6','#c8b08a',800,wood=True); g.rr(800,56,590,110,12,'#1f3fa8',6); g.txt('JUERGENS WATER',1095,113,64,'#ffd83a')
    for j in range(3):
        for q in (70,700):
            g.rr(q,330+j*150,500 if q==70 else 380,16,3,'#a8743f',5); [bottle(g,q+44+i*68,330+j*150-52*.72,.68) for i in range(7 if q==70 else 5)]
    g.rr(1420,210,340,590,6,'#6a4a34',8); g.rect(1440,230,300,570,'#aee0f4'); bld(g,1450,798,130,330,'#e8cfa0','tile',cols=2,rows=4,lw=3); bld(g,1590,798,146,260,'#d8a07a',None,cols=3,rows=3,lw=3); g.rr(1440,230,300,570,0,None,6)
    g.rr(1130,230,230,180,6,'#fff',5); g.txt('OPEN',1245,284,54,'#2f8f6b'); g.txt('7 DAYS A WEEK',1245,338,28,'#2b2b33'); g.txt('NO STAFF!',1245,374,26,'#d9483b')
def shopfront(g,x,y,w,h,col,name,area,closed=False,k=1):
    g.rr(x-w/2,y-h,w,h,4,col,6); g.rr(x-w/2-14,y-h-10,w+28,66,8,dk(col,.35),6); fs=min(40,40*(w-20)/max(1,g.tw(name,'Lilita One',40))); g.txt(name,x,y-h+24,fs,'#fff')
    n=8; [g.poly([(x-w/2-14+i*(w+28)/n,y-h+56),(x-w/2-14+(i+1)*(w+28)/n,y-h+56),(x-w/2-14+(i+1)*(w+28)/n,y-h+84),(x-w/2-14+(i+.5)*(w+28)/n,y-h+98),(x-w/2-14+i*(w+28)/n,y-h+84)],'#fff' if i%2 else '#d9483b',4) for i in range(n)]
    dw=min(90,w*.34); g.rr(x+w/2-dw-22,y-min(190,h*.55),dw,min(190,h*.55),4,'#4a6a8a',5); ww=w-dw-66; g.rr(x-w/2+22,y-min(190,h*.55),ww,min(190,h*.55)-34,4,'#bfe6f8',5)
    for i in range(int(ww//46)): bottle(g,x-w/2+46+i*46,y-78,.46)
@bg
def states(g):
    sky(g,'#8fd0ee','#cfeaf2','#fdf3dc'); [cloud(g,x,y,s) for x,y,s in ((200,130,1),(820,100,.8),(1500,150,1.1))]; g.blob([(-50,760),(300,640),(800,700),(1300,630),(1980,720),(1980,1100),(-50,1100)],'#9ccf80',5); g.rect(0,846,W,250,'#b8bcc4'); g.ln([(0,846),(W,846)],w=6); [g.rr(40+i*170,960,96,14,4,'#fff',0) for i in range(12)]
@bg
def fieldg(g):
    sky(g,'#7fc6ee','#c4e8f4','#fdf3dc'); [cloud(g,x,y,s) for x,y,s in ((300,150,1.1),(1100,110,.9),(1650,190,1.2))]; g.blob([(-50,520),(400,470),(900,500),(1500,450),(1980,500),(1980,1100),(-50,1100)],'#8fce7e',5); g.poly([(300,1100),(1500,488),(1580,488),(1500,1100)],'#d8c8a0',5)
    g.rr(1490,380,3,3,0,'#fff',0)
@bg
def fields(g): # same place at Christmas
    sky(g,'#2f3a6a','#5a6a9a','#a8a8c8'); g.blob([(-50,520),(400,470),(900,500),(1500,450),(1980,500),(1980,1100),(-50,1100)],'#eef4fa',5); g.poly([(300,1100),(1500,488),(1580,488),(1500,1100)],'#d8dfec',5); [ (tree(g,x,y,s,'#4a7a6a',1),g.poly([(x-22*s,y-190*s),(x,y-262*s),(x+22*s,y-190*s)],'#fff',3)) for x,y,s in ((120,640,1.3),(600,560,.8),(1720,640,1.4))]
@bg
def dutchroom(g):
    room(g,'#f8e4c0','#b87a4a',800,wood=True); g.rr(720,90,480,400,6,'#fff',8); g.c.save(); g.c.rectangle(738,108,444,364); g.c.clip(); g.rect(738,108,444,364,'#9fd8f0'); g.rect(738,370,444,110,'#7bbf6a'); [g.ell(750+i*30,410+(i%2)*26,10,12,['#d9483b','#f3c93a','#e86a9a'][i%3],3) for i in range(15)]
    g.poly([(930,380),(944,250),(1000,250),(1014,380)],'#c8785a',5); g.poly([(938,254),(972,214),(1006,254)],'#5a4a44',5); g.c.restore()
    [g.rr(90+i*70,250,50,60,6,['#3a6aa8','#fff'][i%2],4) for i in range(6)]; g.rr(70,310,450,14,3,'#8a5a34',4)
@bg
def rainstop(g):
    sky(g,'#5a6478','#7a8494','#98a0a8'); [bld(g,-30+i*225,800,215,420+((i*61)%130),['#7a7a80','#6a7078','#80786f'][i%3],None,cols=3,rows=5,seed=i,lw=4,wc='#e8d89a',dark=.6) for i in range(9)]
    g.rect(0,800,W,280,'#5a6068'); g.rect(0,800,W,18,'#4a5058'); [g.ell(x,y,w,12,'#7a8894',0) for x,y,w in ((300,960,120),(1100,1010,170),(1620,930,110))]
    g.rr(330,300,18,560,3,'#3a4048',5); g.rr(990,300,18,560,3,'#3a4048',5); g.rr(360,340,610,430,4,(.75,.88,.92,.35),5); g.poly([(300,300),(1040,300),(1020,262),(320,262)],'#4a6a5a',6); g.ell(690,280,14,9,'#2a3038',0)
    g.rr(1080,360,16,500,3,'#3a4048',5); g.ell(1088,350,52,52,'#f3c93a',6); g.txt('H',1088,352,64,'#2f8f6b'); g.rr(1044,420,90,130,4,'#fff',5); g.txt('DELAYED',1089,446,18,'#d9483b'); [g.ln([(1056,470+i*16),(1122,470+i*16)],'#8a90a0',3) for i in range(5)]
    g.rr(420,740,480,26,5,'#8a5a34',5); [g.rr(q,764,18,70,2,'#3a4048',4) for q in (450,850)]
@bg
def heaven(g):
    sky(g,'#ffc85a','#ffe39a','#fff6d8'); [g.poly([(960,-200),(960+math.cos(a)*2200,-200+math.sin(a)*2200),(960+math.cos(a+.07)*2200,-200+math.sin(a+.07)*2200)],(1,1,1,.32),0) for a in [.5+i*.18 for i in range(13)]]
    g.poly([(1180,800),(1220,360),(1400,300),(1640,330),(1700,800)],'#b8d4e4',6); [g.ln([(1200+i*3,760-i*56),(1690-i*8,770-i*58)],'#8ab0c8',4) for i in range(8)]; [g.ln([(1260+i*62,800),(1280+i*56,330)],'#8ab0c8',4) for i in range(7)]
    [flag(g,1206+i*150,560,70,46,eu=True) or g.ln([(1204+i*150,556),(1204+i*150,810)],'#fff',7) for i in range(4)]
    [cloud(g,x,y,s,'#fffdf4') for x,y,s in ((150,860,2.2),(520,900,2.4),(960,910,2.6),(1420,880,2.4),(1820,860,2.2),(330,960,2.6),(1200,980,2.8),(1700,980,2.6),(760,1010,3))]
@bg
def corridor(g):
    room(g,'#d0d4c4','#98948a',810); g.rect(0,480,W,14,'#a0a898'); [ (g.rr(q-14,216,268,600,4,'#8a8478',6),g.rr(q,230,240,584,3,'#b09a7a',5),g.ell(q+204,540,11,11,'#ffcf3a',4),g.rr(q+70,300,100,44,3,'#fff',4),g.txt(n,q+120,324,30,'#2b2b33')) for q,n in ((60,'411'),(1600,'413'))]; [g.rr(x,60,260,30,6,'#fff',5) for x in (240,820,1400)]; plant(g,480,812,1.2)
    g.rr(1186,196,288,620,4,'#8a8478',7); g.rr(1200,210,260,604,3,'#c8a878',6); g.rr(1262,290,136,54,3,'#fff',4); g.txt('412',1330,319,38,'#2b2b33')
def map_de(g): mapbg(g,(10.4,51.2,95))
B['map_de']=map_de
