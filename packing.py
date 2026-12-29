"""Rigorous edge lower bound using the local rank certificate."""
import sys
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
sys.path.insert(0, str(Path(__file__).resolve().parent))
import interior_check as interior
import gap_certificate as g
import edge_check as e
S,Z,m=g.S,g.Z,g.m
require=g.require
z=4100
t=320
eta=160
U=[0,335,681,1004,1313,1612,1904,2191]
ns=7
theta=Q(40,100)


@lru_cache(None)
def wl(x):
    return -Q(e.k((x+t)*m,(x+t)*m)[1],S)


def wu(x):
    return -Q(e.k((x+t)*m,(x+t)*m)[0],S)


def fl(x):return Q(g.f(x),S)


def fu(x):return Q(g.upper(x),S)


@lru_cache(None)
def kl(x):
    return Q(e.k(x*m,x*m)[0],S)


def r(Y):return 1+Q(162*Y,100000)


def res(n):return Q(1,2)-sum(wl(x) for x in U[:n])


def make_steps():
    # The same rank induction as in interior_check, with fixed witnesses.
    steps=[(z,Q(100,27))]
    coord=sum(g.CAPS[:12])
    p,cap=13,270
    witnesses=[(100,1)]*5+[(200,1)]*4+[(50,2)]*3+[(100,2)]*3
    witnesses += [(200,2)]*3+[(100,3)]+[(200,3)]*2+[(200,4)]
    for M,J in witnesses:
        newcap=cap-5
        require(interior.pressure(newcap,M,J)>Q(1,50))
        coord+=M*J**3*cap
        require(coord>steps[-1][0])
        steps.append((coord,Q(1000,newcap)-Q(1000,cap)))
        p+=M*J**3
        cap=newcap
    require((p,cap)==(36013,160))
    return steps


steps=[(z,Q(100,27))]


@lru_cache(None)
def pack(Y,n):
    a=r(Y)
    integral=sum((a*e.mass((x+t)*m)[0]-e.mass((x-Y)*m)[1])*w for x,w in steps)-a*wu(z)
    integral=Q(integral*10**10//1,10**10)
    return -Q(1,2)+n*Q(24,1000)+a*(res(n)-wl(Y))-integral


def pressure(Y,n,a):
    integral=sum((a*e.mass((x+t)*m)[0]+kl(x-Y))*w for x,w in steps)-a*wu(z)
    integral=Q(integral*10**10//1,10**10)
    return a*res(n)-integral


def checkr(Y):
    a=r(Y)
    g.verify(0,4000,lambda l,h:e.k(l,h)[0]>a*e.k(l+(t+Y)*m,h+(t+Y)*m)[1])
    require(Q(4000+Y+t,4000)**4<a**3)


def checkc(Y,a):
    g.verify(0,4000,lambda l,h:g.kernel(l,h)[1] < -a*e.k(l+(t+Y)*m,h+(t+Y)*m)[1])
    require(Q(4000+Y+t,4000)**4<(3*a)**3)


def checks():
    require(z>=sum(g.CAPS[:12]))
    g.verify(25,60,lambda l,h:g.kernel(l,h)[1]<-6*S)
    g.verify(60,270,lambda l,h:g.kernel(l,h)[2]>0)
    require(g.f(534)>0 and g.upper(530)<0)
    g.verify(530,534,lambda l,h:e.k(l,h)[0]>-Q(24,1000)*S)
    require(all(U[i+1]-U[i]==g.CAPS[i] for i in range(1,ns)))
    require(g.kernel(770*m,770*m)[2]>0 and g.kernel(780*m,780*m)[3]<0)
    g.verify(770,780,lambda l,h:g.kernel(l,h)[1]<Q(1635,100000)*S)
    require(Q(4000+t,4000)**4<(3*theta)**3)
    g.verify(3300,4000,lambda l,h:g.kernel(l,h)[1]<-theta*e.k(l+t*m,h+t*m)[1])
    g.verify(0,eta,lambda l,h:(e.k(l,h)[0]*50+S)*eta*m > (eta*m-l)*S*50)
    for Y in range(1100,3301,25):
        checkr(Y)
        require(r(Y)*wl(Y+eta)>Q(1,50))
    for j in range(1,ns):
        Y=max(1100,25*((U[j]+24)//25))
        require(pack(Y,j)<kl(25))
    for j in range(1,ns):
        checkc(U[j],Q((0,138,171,203,236,269,302)[j],100))


def rec(G):
    L=[0,G]
    for j in range(1,ns):
        c=Q((0,138,171,203,236,269,302)[j],100)
        bad=sum(max(0,-fl(L[j]-x)) for x in L[:j])
        total=bad+pressure(U[j],j+1,c)
        y=max(x for x in range(60,534) if -fu(x)>total)
        require(total<6 and y>60)
        L.append(L[j]+y)
    print("positions",L)
    return L


def fpeak(x):
    if x<770:return fu(x+1)
    if x<780:return Q(1635,100000)
    return fu(x)


def estimate(G,target,ceiling):
    L=rec(G)
    a=pressure(0,2,theta)
    require(L[-1]>=1100)
    c=[]
    for x in range(L[-1],3300):
        Y=(x//25+1)*25
        D=pack(Y,ns)
        require(0<D<2)
        c.append(max(0,fu(x)-theta*wl(x+1))/(1-D/2))
    # Nonincreasing majorant and integral starting at each grid point.
    V={}
    total=Q(0)
    slope=Q(0)
    for x in range(3299,L[-1]-1,-1):
        slope=max(slope,c[x-L[-1]])
        total+=slope
        V[x]=total/eta+slope
    # Enforce the separate lower bounds on the successive spacings.
    for i in range(ns-1,1,-1):
        d=L[i+1]-L[i]
        W={}
        for x in range(U[i],L[i]-1,-1):
            value=fpeak(x)-theta*wl(x+1)+V[x+d]
            W[x]=max(value,W.get(x+1,value))
        V=W
    bound=a+V[L[2]]
    require(bound<Q(ceiling,10**6)<-fu(target))
    print("upper bounds in millionths and new gap in thousandths",
          *[-(-v*10**6//1) for v in (a,V[L[2]],bound)],target)


if __name__=="__main__":
    checks()
    estimate(300,329,195615)
    steps=make_steps()
    pack.cache_clear()
    checks()
    estimate(300,334,180554)
    estimate(334,335,178813)
