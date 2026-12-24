from core import *; from cast2 import *
YEL='#ffd21f'
def big(g,x,y,l,size,r=-.03):
    g.at(x,y,1,None,r)
    for i in range(18,0,-2): g.txt(l,i,i+8,size,'#0f1c50','Luckiest Guy')
    g.txt(l,0,0,size,YEL,'Luckiest Guy',ow=size*.12); g.txt(l,0,0,size,YEL,'Luckiest Guy'); g.rest()
def sign(g,x,y,a,b,bc,r,sz=112):
    g.at(x,y,1,None,r); g.rr(-440+12,-105+16,880,210,30,(0,0,0,.3),0); g.rr(-440,-105,880,210,30,'#ffffff',10)
    g.txt(a,-405,4,84,'#2b2b33','Lilita One',al=0); g.txt(b,405,4,sz,bc,'Lilita One',al=1); g.rest()
def soft(g,k=9): g.sf.flush(); g.arr[:]=cv2.GaussianBlur(g.arr,(0,0),k); g.sf.mark_dirty()
def out(g,n):
    g.txt('@genevainvestor',50,1036,34,(1,1,1,.95),'Nunito Black',al=0,ow=8,oc=(.07,.05,.1,.75)); g.sf.flush(); cv2.imwrite(n,g.arr[:,:,:3],[1,93])
# 1 EUROPOORS: one face, one absurd sum
g=G(); star_burst(g,1400,640,1900,0,'#1f3fa8','#2f58d0')
g.ell(1400,640,620,620,g.rg(1400,640,620,(.55,.75,1,.6),(.55,.75,1,0)),0)
char(g,dict(MARIO),1420,1545,2.38,-1,.5,0,((-128,62),(128,62)),'wavy',look=(.25,.1),brow=1.3,ang=-.9,noleg=True,sweat=1,kn='open',kf='open')
big(g,960,170,'EUROPOORS',300,-.025)
sign(g,520,520,'SALARY','28,000 €','#2f8f6b',-.03); sign(g,520,780,'RENT','29,000 €','#d9483b',.025)
out(g,'t1.jpg')
# 2 EUROBOOMERS: same layout, opposite life
g=G(); hills_=B['hills']; hills_(g)
for x,y,s,c,r,k in ((190,1010,1.5,'#fff2d0','#d9483b',0),(560,990,1.35,'#ffffff','#3a3a44',1),(905,1000,1.3,'#f4c890','#8a4a2e',2),(1780,980,1.5,'#a8c8e8','#5a3a8a',3),(1130,990,1.2,'#e8e0f0','#2f6f8f',0)): house(g,x,y,s,c,r,k)
soft(g,2.2)
char(g,dict(JU),1420,1545,2.38,-1,.5,0,((-122,6),(76,92)),'grin',noleg=True,pn=glass(1.25),kn='grip',kf='palm',pf=watch)
big(g,960,170,'EUROBOOMERS',256,-.025)
sign(g,520,500,'HOUSES','5','#2f8f6b',-.03,190); sign(g,520,760,'WORRIES','0','#d9483b',.025,190)
out(g,'t2.jpg')
cv2.imwrite('t.png',cv2.vconcat([cv2.imread('t1.jpg'),cv2.imread('t2.jpg')])[::2,::2]); a=[cv2.resize(cv2.imread(f't{i}.jpg'),(246,138),interpolation=cv2.INTER_AREA) for i in (1,2)]; cv2.imwrite('ts.png',cv2.hconcat(a))
