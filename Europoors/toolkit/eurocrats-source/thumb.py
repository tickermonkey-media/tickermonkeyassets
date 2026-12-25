from core import *; from cast2 import *; from cast3 import *; from scenes import stampmark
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

g=G(); star_burst(g,1400,640,1900,0,'#1f3fa8','#2f58d0')
for i in range(12): a=i*math.pi/6; star(g,1400+math.sin(a)*600,690-math.cos(a)*600,40,'#ffd21f') if 'star' in globals() else None
char(g,dict(JC),1420,1545,2.38,-1,.5,0,((-128,62),(128,62)),'smile',look=(.25,.1),brow=.6,ang=.3,noleg=True,kn='open',kf='open')
big(g,960,170,'EUROCRATS',300,-.025)
sign(g,520,520,'COMPUTERS USED','0','#d9483b',-.03,190); sign(g,520,780,'REGULATES','A.I.','#2f8f6b',.025,150)
out(g,'eurocrats-thumbnail.jpg')
