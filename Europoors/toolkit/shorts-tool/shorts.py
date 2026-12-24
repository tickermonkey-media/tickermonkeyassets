END=['FULL VIDEO','ON THE CHANNEL']
HIDE=[('fr_daughter','2,750 €',lambda L:L.seg(0,1)-.1)]
CAPY=[('mi_office',lambda L:L.seg(0,1)+1.45,lambda L:L.s[1]-.35,640),('lu_lunch',lambda L:L.s[4]-.2,lambda L:99,1150),('lu_beach',lambda L:L.s[1]+.8,lambda L:L.s[2]-.15,800),
 ('lu_beach',lambda L:L.s[3]-.2,lambda L:99,880),('md_room',lambda L:L.s[0]+.7,lambda L:L.s[1]-.5,860),('lu_auction',lambda L:0,lambda L:1.6,1560),('md_street',lambda L:L.seg(1,1)-.15,lambda L:99,860)]
if 'mi_board' in SH:
    def mi_board(g,t,L):                       # same drawing, stacked for a tall picture
        L.cam(g,'board'); ch='#f4f8f0'
        def w(s,x,y,sz,a,c=ch): n=int(cl((t-a)/.5)*len(s)); g.txt(s[:n],x,y,sz,c,'Baloo 2 ExtraBold',al=0)
        w('28,000 €',685,190,78,.3); w('salary',1050,190,78,.6); w('29,000 €',685,285,78,.95); w('rent',1050,285,78,1.2)
        if t>.9: g.ln([(636,278),(674,278)],ch,8)
        if t>1.35: g.ln([(630,346),(630+cl((t-1.35)/.3)*660,346)],ch,8)
        w('1,000 €',715,420,82,L.s[1]+.1,'#ffb0a0'); w('per year',1015,420,64,L.s[1]+.35,'#ffb0a0'); g.ln([(662,412),(702,412)],'#ffb0a0',9) if t>L.s[1] else 0
        if t>L.s[1]+1.2: g.ell(966,415,350,62,None,7,-.02,0,6.28*cl((t-L.s[1]-1.2)/.4))
        if t>L.s[2]: w('Career',845,560,70,L.s[2]+.1)
        if t>L.s[2]+1.3: g.ln([(835,565),(835+cl((t-L.s[2]-1.3)/.2)*228,552)],'#ffb0a0',10); w('Hobby',1085,560,70,L.s[2]+1.7,'#ffe98a')
        gf=L.seg(2,1)
        char(g,MARIO,715,1000,.98,1,t,0,gs(t,[(0,'point'),(L.s[1]+.6,'shrug'),(gf,((52,60),(66,66)))]),mo(t,[(0,'flat'),(L.s[1]+.6,'wavy'),(gf,'smile'),(L.seg(2,2)+.5,'sad')]),look=(1,-.6) if t<L.s[1]+.6 else (0,0),brow=1 if t>L.s[1]+.6 else 0,
            held_back=(lambda g,sy:(g.ln([(70,sy+60),(170,sy+230)],INK,12),g.ln([(70,sy+60),(170,sy+230)],'#c8ccd8',6),g.rr(158,sy+216,52,24,8,'#8a8f9c',4))) if t>gf else None)
        if t>gf: g.ell(930,985,13,13,'#fff',4)
    SH['mi_board']=mi_board
if hasattr(SC,'lunch_'):                       # the two at the table sit closer together
    lun=SC.lunch_; ch0=SC.char
    def lunch_(*a,**k):
        SC.char=lambda g,c,x,*q,**w: ch0(g,c,{640:730,1280:1190}.get(x,x),*q,**w)
        try: lun(*a,**k)
        finally: SC.char=ch0
    SC.lunch_=lunch_
SHORTS={
'mario':dict(file='Short 1 Europoors Mario.mp4',hook=['HE PAYS TO','HAVE A JOB'],end=END,pop=('mi_street',.45),scenes=['mi_street','mi_board','mi_office'],view=dict(
  mi_street=lambda L:[(0,lambda t:lerp(240,900,cl(t/2))+lerp(60,190,ease(t/1.2)),1.0),(L.s[1],930,1.45,560),(L.s[2]-.1,1130,1.0),(L.s[4]-.15,900,1.5,560)],
  mi_board=lambda L:[(0,960,1.0)],
  mi_office=lambda L:[(0,765,1.0),(L.seg(0,1)+1.45,1230,1.0),(L.s[1]-.35,520,1.6,560),(L.s[2]-.05,765,1.0)])),
'pablo':dict(file='Short 2 Europoors Pablo.mp4',hook=['NEVER GO HOME','WITH PABLO'],end=END,pop=('mi_street',.45),scenes=['md_mirror','md_street','md_bar','md_walk','md_home','md_room'],view=dict(
  md_mirror=lambda L:[(0,540,1.0),(L.s[1]-.1,680,1.15,540)],
  md_street=lambda L:[(0,lambda t:300+880*t/L.D+60,1.1,560),(L.seg(1,1)-.15,1500,1.1,620)],
  md_bar=lambda L:[(0,720),(L.s[1]-.1,1220),(L.s[2]-.05,720),(L.s[3]-.25,720,1.12,560),(L.s[4]-.1,1220),(L.s[5]-.4,700),(L.s[6]-.1,730,1.0)],
  md_walk=lambda L:[(0,lambda t:lerp(620,860,cl(t/(L.s[1]-.7)))+150,1.1,560),(L.s[1]-.75,860)],
  md_home=lambda L:[(0,1420,1.0),(L.s[0]-.05,1100,1.2,580),(L.s[1]-.1,430),(L.s[2]-.2,1420,1.0)],
  md_room=lambda L:[(0,1230,1.0),(L.s[0]+.7,600,1.0),(L.s[1]-.5,1130,1.12,560)])),
'luigi':dict(file='Short 3 Euroboomers Luigi.mp4',hook=['HOW TO GET','A FREE BEACH'],end=END,pop=('lu_beach',.4),scenes=['lu_lunch','lu_beach','lu_invest','lu_auction'],view=dict(
  lu_lunch=lambda L:[(0,960,1.0),(L.s[2]-.15,1150),(L.s[3]-.4,730),(L.s[4]-.2,985,1.0)],
  lu_beach=lambda L:[(0,620,1.0),(L.s[1]+.8,1350,1.0),(L.s[2]-.15,600),(L.s[3]-.2,930,1.2,800)],
  lu_invest=lambda L:[(0,700),(L.s[2]-.15,860,1.0),(L.s[2]+1.35,1262,1.0),(L.s[3]-.2,740,1.2,640),(L.s[3]+.3,1330,1.1,640)],
  lu_auction=lambda L:[(0,1140,1.0),(1.6,560,1.15,600),(L.seg(0,1)-.1,1560,1.0),(L.s[1]-.15,640),(L.s[2]-.2,960,1.0)])),
'francine':dict(file='Short 4 Euroboomers Francine.mp4',hook=['SHE HATES','RICH PEOPLE'],end=END,pop=('fr_buy',.4),scenes=['fr_buy','fr_worth','fr_daughter','fr_vote'],view=dict(
  fr_buy=lambda L:[(0,980,1.1,560),(L.s[1]-.15,lambda t:lerp(374,940,ease((t-L.s[1]+.15)/1.2)),1.0),(L.s[2]-.2,940)],
  fr_worth=lambda L:[(0,980,1.0),(L.seg(0,1),lambda t:lerp(980,1500,cl(t-L.seg(0,1))),1.0),(L.seg(0,2)-.05,900,1.0),(L.s[1]-.15,760)],
  fr_daughter=lambda L:[(0,650,1.0),(L.seg(0,1)-.1,1400,1.0),(L.s[1]-.15,1330),(L.s[2]-.15,640)],
  fr_vote=lambda L:[(0,760,1.0),(L.s[1]-.15,850,1.0),(L.s[2]-.15,1425,1.25,600),(L.s[3]-.1,850,1.0),(L.s[4]-.12,830)])),
}
