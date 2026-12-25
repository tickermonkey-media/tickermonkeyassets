JO=[(60,'M'),(57,'m'),(65,'M'),(67,'M')]; OF=[(57,'m'),(57,'m'),(62,'m'),(64,'M')]; TH=[(60,'M'),(57,'m'),(62,'m'),(67,'M')]
s0=lambda n:T0[n]; s1=lambda n:T1[n]; X=lambda n,d:T0[n]+d
def P(name,a,b,g,fi,fo,*k,**q): put(tune(name,b-a+1,*k,**q),a,b,g,fi,fo)
P('e_ti',0,s0('map1')+.1,1,.01,.2,160,4,TH,Mj,56,0,32,'swing','swing',9,67)
pa=[(62,'m'),(62,'m'),(67,'m'),(67,'m'),(57,'M'),(57,'M'),(62,'m'),(57,'M')]
# France: accordion, then 70s funk that dies with the company, then office pizzicato
P('e_fr',s0('map1'),C(2,'jc_ai')-.2,.85,.03,.06,168,3,pa,Hm,21,24,32,'brush','waltz',21,74,80,.85)
P('e_70',s0('jc_boom'),C(1,'jc_boom')-.55,.95,.03,.05,112,4,[(57,'m'),(62,'m'),(57,'m'),(64,'M')],Mn,65,4,33,'swing','swing',19,69,82,.7)
P('e_fc',s0('jc_calling'),C(2,'jc_calling')-.25,.85,.03,.05,168,3,pa,Hm,21,24,32,'brush','waltz',22,74,80,.85)
P('e_of',s0('jc_office'),C(3,'jc_office')-.2,.85,.03,.05,112,4,OF,Hm,71,45,45,'brush','oom',31,69,78,.6)
P('e_fu',s0('jc_future'),C(1,'jc_future')-.35,.85,.03,.08,104,4,OF,Hm,71,45,45,'brush','oom',34,69,78,.6)
P('e_f3',s0('card1'),s0('map2')+.1,.85,.03,.15,168,3,pa,Hm,21,24,32,'brush','waltz',22,74,80,.85)
# Catherine: smooth lounge
lo_=[(60,'M'),(57,'m'),(62,'m'),(67,'M'),(64,'m'),(57,'m'),(62,'m'),(67,'M')]
P('e_c1',s0('map2'),C(3,'ca_imf')-.1,.85,.03,.05,132,4,lo_,Mj,11,26,32,'swing','swing',71,72,78)
P('e_c2',C(4,'ca_imf')-.2,C(2,'ca_ngo')-.12,.85,.05,.05,132,4,lo_,Mj,11,26,32,'swing','swing',73,72,78)
P('e_c3',s0('ca_bank'),s0('ca_exit')+.03,.85,.03,.05,138,4,lo_,Mj,11,26,32,'swing','swing',75,72,78)
P('e_c4',s0('card2'),s0('map3')+.1,.85,.03,.15,132,4,lo_,Mj,11,26,32,'swing','swing',71,72,78)
# Greece: bouzouki dance
gk=[(62,'m'),(62,'m'),(67,'m'),(57,'M'),(62,'m'),(60,'M'),(58,'M'),(57,'M')]
P('e_g1',s0('map3'),X('al_protest',LL['al_protest'].seg(0,1)+.22),.8,.03,.03,132,4,gk,Hm,105,25,33,'tamb','oom',61,74,76)
P('e_g2',s0('al_council'),C(2,'al_council')-.3,.8,.03,.05,112,4,OF,Hm,71,45,45,'brush','oom',33,69,78,.6)
P('e_g3',s0('al_park'),C(3,'al_park')-.25,.75,.03,.05,120,4,gk,Hm,105,25,33,'tamb','oom',62,74,74)
P('e_g4',X('al_beach',LL['al_beach'].seg(0,1)-.1),s0('map4')+.1,.85,.03,.2,144,4,gk,Hm,105,25,33,'tamb','oom',63,74,78)
# Rome: slow mandolin that stops for every answer, a brass march, then a balalaika
mi=[(57,'m'),(57,'m'),(62,'m'),(57,'m'),(64,'M'),(64,'M'),(57,'m'),(64,'M')]
P('e_r1',s0('map4'),C(2,'au_family')-.3,.85,.03,.08,132,2,mi,Hm,25,21,32,'tamb','tarantella',11,69,80)
P('e_r2',s0('au_party'),C(1,'au_party')-.12,.8,.03,.05,126,4,[(58,'M'),(65,'M'),(65,'M'),(58,'M')],Mj,61,58,58,'polka','oom',42,70,78)
P('e_r3',s0('au_speech'),C(2,'au_speech')-.12,.8,.05,.05,116,4,[(58,'M'),(65,'M'),(65,'M'),(58,'M')],Mj,61,58,58,'polka','oom',47,70,72,.7)
ru=[(57,'m'),(62,'m'),(57,'m'),(64,'M'),(57,'m'),(62,'m'),(64,'M'),(57,'m')]
P('e_r4',C(2,'au_phone')-.1,s0('map5')+.1,.9,.05,.15,150,4,ru,Hm,105,21,58,'polka','oom',52,69,80)
# Lisbon: Portuguese guitar, then the dream
fd=[(57,'m'),(62,'m'),(64,'M'),(57,'m')]
P('e_l1',s0('map5'),C(2,'fa_jobs')-.1,.95,.05,.06,100,4,fd,Hm,25,24,32,None,'fado',44,69,84,.7)
P('e_l2',s0('fa_home'),C(1,'fa_home')-.45,.95,.05,.05,96,4,fd,Hm,25,24,32,None,'fado',45,69,84,.7)
P('e_l3',s0('fa_dream'),s0('fi_panel')+.1,.85,.1,.15,116,4,[(60,'M'),(65,'M'),(57,'m'),(67,'M')],Mj,9,46,32,'brush','oom',36,76,74,.7)
P('e_p1',s0('fi_panel'),LL['fi_panel'].e[1]+T0['fi_panel']+.05,.85,.03,.03,138,4,lo_,Mj,11,24,32,'swing','swing',74,72,80)
P('e_k1',s0('fi_cafe'),C(1,'fi_cafe')-.25,.95,.03,.03,132,4,fd,Hm,25,24,32,'tamb','fado',46,69,84,.8)
P('e_k2',s0('fi_call'),C(2,'fi_call')-.35,.8,.05,.05,138,4,lo_,Mj,11,24,32,'swing','swing',76,72,78)
P('e_k3',C(2,'fi_call')-.3,s0('end')+.05,.95,.03,.05,160,4,TH,Mj,56,0,32,'swing','swing',9,67)
P('e_en',X('end',LL['end'].e[0]+.4),T1['end'],1,.01,1.2,160,4,TH,Mj,56,0,32,'swing','swing',9,67)
