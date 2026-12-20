import json
F=json.load(open('fit.json')); s=F['s']; P=F['px']
X0=P['xLb']; Y0=P['yS']
def X(px): return round((px-X0)/s,3)
def Y(py): return round((Y0-py)/s,3)
H=2.64; HD=2.08; HW=2.28
xL=0.0; xLo=X(77); xLbath=X(P['xLbath']); xLbatho=round(xLbath-0.20,3)
xBO1=X(P['xBO1']); xBO2=X(P['xBO2']); xOL1=X(P['xOL1']); xOL2=X(P['xOL2'])
xR=X(P['xR']); xRo=round(xR+0.20,3)
yN=Y(P['yN']); yNo=Y(237); yS=0.0; ySo=-0.20
yBB1=Y(P['yBB1']); yBB2=Y(P['yBB2']); yOB=Y(P['yOB']); yOBo=Y(486)
xBH=X(P['xBH']); xBH2=X(P['xBH2'])
shx1=X(274); shx2=X(295); pilx=X(311); pily=Y(264)
hsx=X(214); hsy=Y(575); ksx=X(437); ksy=Y(575)
G=dict(H=H,xLo=xLo,xLbath=xLbath,xBO1=xBO1,xBO2=xBO2,xOL1=xOL1,xOL2=xOL2,xR=xR,yN=yN,yNo=yNo,yBB1=yBB1,yBB2=yBB2,yOB=yOB,yOBo=yOBo,xBH=xBH,xBH2=xBH2,shx1=shx1,shx2=shx2,pilx=pilx,pily=pily,hsx=hsx,hsy=hsy,ksx=ksx,ksy=ksy)
print(G)
def area():
    bed=(xBO1-xL)*(yN-yBB1)
    off=(xOL1-xBO2)*(yN-yBB1)+(xOL1-shx2)*(yBB1-yOB)-(xOL1-pilx)*(yN-pily)
    bath=(xBH-xLbath)*yBB2
    liv=(xR-xOL2)*yN-(xR-ksx)*ksy
    hall=(xOL2-xBH2)*yBB2-(hsx-xBH2)*hsy-(xOL2-shx1)*(yBB2-yOBo)
    return dict(przedpokoj=hall,salon=liv,sypialnia=bed,biuro=off,lazienka=bath)
A=area(); print({k:round(v,2) for k,v in A.items()}, round(sum(A.values()),2))
class M:
    def __init__(s_): s_.v=[]; s_.f=[]
    def box(s_,x0,x1,y0,y1,z0,z1):
        x0,x1=sorted((x0,x1)); y0,y1=sorted((y0,y1)); z0,z1=sorted((z0,z1))
        if x1-x0<1e-4 or y1-y0<1e-4 or z1-z0<1e-4: return
        b=len(s_.v)
        for z in (z0,z1):
            for (x,y) in ((x0,y0),(x1,y0),(x1,y1),(x0,y1)):
                s_.v.append([round(x,4),round(y,4),round(z,4)])
        s_.f+= [[b,b+3,b+2,b+1],[b+4,b+5,b+6,b+7],[b,b+1,b+5,b+4],[b+1,b+2,b+6,b+5],[b+2,b+3,b+7,b+6],[b+3,b,b+4,b+7]]
    def dump(s_,name):
        json.dump(dict(kind='MESH',vertices=s_.v,faces=s_.f),open(name+'.json','w'),separators=(',',':'))
        print(name,len(s_.v),len(s_.f))
W=M()
def wall(axis,a0,a1,t0,t1,openings):
    cur=a0
    for (o0,o1,z0,z1) in sorted(openings):
        if axis=='x':
            W.box(cur,o0,t0,t1,0,H); W.box(o0,o1,t0,t1,0,z0); W.box(o0,o1,t0,t1,z1,H)
        else:
            W.box(t0,t1,cur,o0,0,H); W.box(t0,t1,o0,o1,0,z0); W.box(t0,t1,o0,o1,z1,H)
        cur=o1
    if axis=='x': W.box(cur,a1,t0,t1,0,H)
    else: W.box(t0,t1,cur,a1,0,H)
bd=(X(168),X(216.5)); ow=(X(251),X(290)); ld=(X(388),X(462.5))
SILL_O=0.66
wall('x',xLo,X(503),yN,yNo,[(bd[0],bd[1],0,HW),(ow[0],ow[1],SILL_O,HW),(ld[0],ld[1],0,HW)])
ent=(X(288),X(338))
wall('x',xLbatho,xRo,ySo,yS,[(ent[0],ent[1],0,HD)])
W.box(xLo,xL,yBB1,yN,0,H)
W.box(xLbatho,xLbath,yS,yBB2,0,H)
W.box(xR,xRo,yS,yN,0,H)
W.box(xBO1,xBO2,yBB1,yN,0,H)
od=(Y(435),Y(396))
wall('y',yOBo,yN,xOL1,xOL2,[(od[0],od[1],0,HD)])
bed_d=(X(194),X(234))
wall('x',xLo,shx1,yBB2,yBB1,[(bed_d[0],bed_d[1],0,HD)])
bth=(Y(548),Y(505))
wall('y',hsy,yBB2,xBH,xBH2,[(bth[0],bth[1],0,HD)])
W.box(shx1,shx2,yOBo,Y(447),0,H)
W.box(shx2,xOL1,yOBo,yOB,0,H)
W.box(xBH,hsx,yS,hsy,0,H)
W.box(ksx,xR,yS,ksy,0,H)
W.box(pilx,xOL1,pily,yN,0,H)
W.dump('walls')
Fl=M(); Fl.box(xLo,xRo,yBB2,yNo,-0.08,0); Fl.box(xLbatho,xRo,ySo,yBB2,-0.08,0); Fl.dump('floor')
Ce=M(); Ce.box(xLo,xRo,yBB2,yNo,H,H+0.22); Ce.box(xLbatho,xRo,ySo,yBB2,H,H+0.22); Ce.dump('ceiling')
fr=M(); gl=M()
FI=yN+0.12; FO=FI+0.08
def window(x0,x1,z0,z1,mullions=(),transoms=(),sash=True):
    t=0.065
    fr.box(x0,x0+t,FI,FO,z0,z1); fr.box(x1-t,x1,FI,FO,z0,z1)
    fr.box(x0+t,x1-t,FI,FO,z1-t,z1); fr.box(x0+t,x1-t,FI,FO,z0,z0+t)
    cols=[x0+t]+[m for c in mullions for m in (c-0.045,c+0.045)]+[x1-t]
    rows=[z0+t]+[r for c in transoms for r in (c-0.04,c+0.04)]+[z1-t]
    for c in mullions: fr.box(c-0.045,c+0.045,FI,FO,z0+t,z1-t)
    for c in transoms: fr.box(x0+t,x1-t,FI,FO,c-0.04,c+0.04)
    for i in range(0,len(cols),2):
        for j in range(0,len(rows),2):
            a0,a1,b0,b1=cols[i],cols[i+1],rows[j],rows[j+1]
            if sash:
                st=0.05
                fr.box(a0,a0+st,FI-0.01,FO-0.02,b0,b1); fr.box(a1-st,a1,FI-0.01,FO-0.02,b0,b1)
                fr.box(a0+st,a1-st,FI-0.01,FO-0.02,b1-st,b1); fr.box(a0+st,a1-st,FI-0.01,FO-0.02,b0,b0+st)
                a0+=st;a1-=st;b0+=st;b1-=st
            gl.box(a0,a1,FI+0.03,FI+0.05,b0,b1)
window(bd[0],bd[1],0,HW)
fr.box(bd[1]-0.12,bd[1]-0.1,FI-0.06,FI-0.01,1.0,1.15)
window(ld[0],ld[1],0,HW,mullions=((ld[0]+ld[1])/2,))
c=(ld[0]+ld[1])/2; fr.box(c-0.09,c-0.07,FI-0.06,FI-0.01,1.0,1.15)
tr=1.29
window(ow[0],ow[1],SILL_O,HW,transoms=(tr,))
fr.box(ow[0]+0.09,ow[0]+0.11,FI-0.06,FI-0.01,1.75,1.9)
fr.box(ow[0]-0.0,ow[1],yN-0.03,FI,SILL_O-0.02,SILL_O)
fr.dump('frames'); gl.dump('glass')
R=M(); Rv=M()
def radiator(axis,face,a0,a1,inward,zb=0.12,h=0.6,depth=0.1,gap=0.05,valve_at=None):
    sgn=1 if inward>0 else -1
    b0=face+sgn*gap; b1=b0+sgn*depth
    if axis=='x':
        R.box(a0,a1,b0,b1,zb,zb+h)
        n=int((a1-a0)/0.05)
        for i in range(n):
            xc=a0+0.025+i*(a1-a0-0.05)/(n-1) if n>1 else (a0+a1)/2
            R.box(xc-0.012,xc+0.012,b1,b1+sgn*0.008,zb+0.03,zb+h-0.03)
        R.box(a0,a1,b0+sgn*0.01,b1-sgn*0.01,zb+h,zb+h+0.008)
        v=a1-0.04 if valve_at=='end' else a0+0.04
        Rv.box(v-0.015,v+0.015,b0+sgn*0.02,b0+sgn*0.05,0.0,zb); Rv.box(v-0.06,v-0.04,b0+sgn*0.02,b0+sgn*0.05,0.0,zb)
        Rv.box(v-0.02,v+0.02,b0+sgn*0.015,b0+sgn*0.055,zb-0.05,zb-0.02)
    else:
        R.box(b0,b1,a0,a1,zb,zb+h)
        n=int((a1-a0)/0.05)
        for i in range(n):
            yc=a0+0.025+i*(a1-a0-0.05)/(n-1) if n>1 else (a0+a1)/2
            R.box(b1,b1+sgn*0.008,yc-0.012,yc+0.012,zb+0.03,zb+h-0.03)
        R.box(b0+sgn*0.01,b1-sgn*0.01,a0,a1,zb+h,zb+h+0.008)
        v=a1-0.04 if valve_at=='end' else a0+0.04
        Rv.box(b0+sgn*0.02,b0+sgn*0.05,v-0.015,v+0.015,0.0,zb); Rv.box(b0+sgn*0.02,b0+sgn*0.05,v+0.04,v+0.06,0.0,zb)
        Rv.box(b0+sgn*0.015,b0+sgn*0.055,v-0.02,v+0.02,zb-0.05,zb-0.02)
rb1=bd[0]-0.22
radiator('x',yN,rb1-0.70,rb1,-1,valve_at='end')
radiator('y',xBO2,yN-0.10-0.40,yN-0.10,+1,valve_at='start')
radiator('y',xR,yN-0.15-1.00,yN-0.15,-1,valve_at='start')
R.dump('radiators'); Rv.dump('radiator_valves')
S=M()
def plate(axis,face,inward,a,z,w=0.08,h=0.08,gangs=1):
    sgn=1 if inward>0 else -1
    W_=w*gangs-(0.0 if gangs==1 else 0.01*(gangs-1))
    if axis=='x':
        S.box(a-W_/2,a+W_/2,face,face+sgn*0.012,z-h/2,z+h/2)
        for g in range(gangs):
            cx=a-W_/2+w/2+g*(w-0.01)
            S.box(cx-0.024,cx+0.024,face+sgn*0.012,face+sgn*0.022,z-0.024,z+0.024)
    else:
        S.box(face,face+sgn*0.012,a-W_/2,a+W_/2,z-h/2,z+h/2)
        for g in range(gangs):
            cy=a-W_/2+w/2+g*(w-0.01)
            S.box(face+sgn*0.012,face+sgn*0.022,cy-0.024,cy+0.024,z-0.024,z+0.024)
plate('y',xL,+1,4.40,0.30,gangs=2)
plate('y',xOL2,-1,5.40,0.30,gangs=2)
plate('y',xOL2,-1,3.00,1.10,gangs=2)
plate('x',xR and xR,-1,0,0) if False else None
plate('y',xR,-1,2.14,1.15,gangs=2)
plate('y',xR,-1,1.23,2.18)
plate('x',yS,+1,6.85,0.55)
plate('x',yS,+1,6.60,0.40,gangs=2)
plate('x',yN,-1,bd[0]-0.15,2.12,w=0.07,h=0.07)
plate('x',yN,-1,ld[1]+0.15,2.05,w=0.07,h=0.07)
plate('y',xBO2,+1,yN-0.08,2.20,w=0.07,h=0.07)
plate('y',xBH2,+1,bth[1]+0.15,1.10)
plate('x',yBB2,-1,bed_d[1]+0.15,1.10) if False else None
plate('x',yBB1,+1,bed_d[0]-0.15,1.10)
plate('y',xOL1,+1,od[0]-0.15,1.10)
plate('x',yS,+1,ent[0]-0.20,1.10,gangs=2)
plate('y',xLbath,+1,1.30,1.35)
S.dump('sockets')
I=M(); K=M()
xw=xLbath
K.box(xw,xw+0.02,0.945,1.055,0.345,0.455)
for yy in (0.88,1.12): I.box(xw,xw+0.045,yy-0.012,yy+0.012,0.51,0.535)
for yy in (2.65,2.80): I.box(xw,xw+0.045,yy-0.012,yy+0.012,0.54,0.565)
K.box(0.575,0.625,yS,yS+0.02,0.395,0.445)
I.box(0.558,0.582,yS,yS+0.045,0.54,0.565)
I.box(1.188,1.212,yS,yS+0.045,0.39,0.415)
I.box(6.88,6.93,yS,yS+0.05,0.12,0.17)
I.box(xR-0.05,xR,1.00,1.05,0.60,0.65)
K.dump('drains')
I.dump('pipes')
B=M(); BR=M()
for (x0,x1) in ((X(88),X(237)),(X(351),X(499))):
    yf=Y(162)
    B.box(x0,x1,yNo,yf,-0.20,-0.03)
    BR.box(x0,x1,yf-0.03,yf,-0.03,1.10)
    BR.box(x0,x0+0.10,yNo,yf-0.03,-0.03,1.10)
    BR.box(x1-0.10,x1,yNo,yf-0.03,-0.03,1.10)
B.dump('balcony_slabs'); BR.dump('balcony_railings')
D=M()
D.box(ent[0],ent[1],-0.13,-0.06,0,HD)
D.box(ent[0]+0.06,ent[1]-0.06,-0.06,-0.04,0.0,HD-0.06)
D.box(ent[1]-0.16,ent[1]-0.10,-0.04,-0.02,1.02,1.06)
D.dump('entrance_door')
json.dump(dict(G=G,bd=bd,ow=ow,ld=ld,ent=ent),open('geom.json','w'))
L=M()
for (x,y) in ((1.54,5.14),(4.17,5.60),(6.55,5.90),(6.55,3.60),(6.20,1.60),(3.20,1.50),(1.03,1.55)):
    L.box(x-0.004,x+0.004,y-0.004,y+0.004,H-0.30,H)
    L.box(x-0.012,x+0.012,y-0.012,y+0.012,H-0.33,H-0.30)
L.dump('ceiling_wires')

LR=M(); LV=M()
x0,x1=0.24,0.74; zb,zt=1.15,2.35; yo=0.05
LR.box(x0,x0+0.03,yo,yo+0.03,zb,zt); LR.box(x1-0.03,x1,yo,yo+0.03,zb,zt)
z=zb+0.03; n=0
groups=[8,8,8]
for gi,g in enumerate(groups):
    for i in range(g):
        LR.box(x0+0.03,x1-0.03,yo+0.004,yo+0.026,z,z+0.022); z+=0.042
    z+=0.07
for xx in (x0+0.015,x1-0.015):
    LV.box(xx-0.012,xx+0.012,yS,yo+0.02,zb-0.06,zb-0.035)
    LV.box(xx-0.014,xx+0.014,yo+0.002,yo+0.028,zb-0.06,zb)
LR.box(x0-0.005,x0+0.035,yS,yo,zt-0.12,zt-0.09); LR.box(x1-0.035,x1+0.005,yS,yo,zt-0.12,zt-0.09)
LR.dump('bath_radiator'); LV.dump('bath_radiator_valves')
W2=M()
W2.box(xLbath,xLbath+0.012,1.595,1.605,1.95,1.97)
W2.box(xLbath+0.012,xLbath+0.02,1.596,1.604,1.25,1.97)
W2.dump('bath_wire')
print('top bar z',round(z,3))
