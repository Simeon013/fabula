"""Jambes articulées (cuisse, mollet, pied) partagées par les figures en pagne court : plie(), debout(), marche()."""
from marionnette import *
class Jambes:
    def __init__(s,m,JP,JL,cx=(250,266),hanche=430,sol=640):s.m,s.P,s.L,s.cx,s.h,s.sol=m,JP,JL,cx,hanche,sol
    def plie(s,J_,H,A,an):
        m=s.m;cu,mo,pi,H0,G0,A0=J_;l1=math.dist(H0,G0);l2=math.dist(G0,A0);dx,dy=A[0]-H[0],A[1]-H[1];d=min(math.hypot(dx,dy),l1+l2-.5);t=math.atan2(dy,dx);k=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d))))
        G=(H[0]+l1*math.cos(t-k),H[1]+l1*math.sin(t-k));A=(H[0]+d*math.cos(t),H[1]+d*math.sin(t));o=np.zeros((m.H,m.W,4),np.float32);ang=lambda a,b:math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
        for q,M in((cu,R(ang(H,G)-ang(H0,G0),H0,H[0]-H0[0],H[1]-H0[1])),(pi,R(an,A0,A[0]-A0[0],A[1]-A0[1])),(mo,R(ang(G,A)-ang(G0,A0),G0,G[0]-G0[0],G[1]-G0[1]))):
            w=cv2.warpAffine(q,M[:2],(m.W,m.H),flags=cv2.INTER_LINEAR);o=w+o*(1-w[...,3:])
        return o
    def debout(s,e=0,dy=0):
        (hp,ap),(hl,al)=(s.P[3],s.P[5]),(s.L[3],s.L[5]);return dict(piedP=s.plie(s.P,(hp[0],hp[1]+dy),(ap[0]-34*e,ap[1]),0),piedL=s.plie(s.L,(hl[0],hl[1]+dy),(al[0]+26*e,al[1]),0))
    def marche(s,i,amp=1.05,h=40,talon=22,bout=62):
        l=[(math.dist(q[3],q[4]),math.dist(q[4],q[5])) for q in(s.P,s.L)];L=sum(map(sum,l))/2;d,*Q=foulee(i,sum(q[0] for q in l)/2,sum(q[1] for q in l)/2,amp,h=h,talon=talon,bout=bout)
        bas=[a[1]+h*math.cos(math.radians(an))+max(talon*math.sin(math.radians(-an)),-bout*math.sin(math.radians(-an))) for _,a,an in Q];ec=[L+h-b-d for b in bas];po=[(i*100/12+k)%100<62 for k in(0,50)]
        if all(po):d+=max(ec)*.55
        o=[s.plie(q,(cx,s.sol-L+d),(cx+a[0],s.sol-L+d+a[1]+(L+h-b-d if t else 0)),an) for q,cx,(_,a,an),b,t in zip((s.P,s.L),s.cx,Q,bas,po)];return dict(piedP=o[0],piedL=o[1]),d
