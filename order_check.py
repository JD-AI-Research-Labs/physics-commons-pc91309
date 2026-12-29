"""Force and curvature inequalities for the outer gap ordering theorem."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gap_certificate as g
from fractions import Fraction as Q
from functools import lru_cache

S, m, require, K = g.S, g.m, g.require, g.kernel
Z = g.Z
mm = Z // 100000
q = [0]+[v*100 for v in g.CAPS]
D = 27000
J = 500
scale = [0,0,100,135,160,190,205,225,240,255,265,275,285]


def cap(i):
    return q[min(i,13)]


@lru_cache(None)
def lo(i):
    return K(i*mm,i*mm)[0]


def hi(i):
    return K(i*mm,i*mm)[1]


def upper(i,j):
    require(i<=j)
    if j<=77000:
        return hi(j)
    if i>=78000:
        return hi(i)
    return 1635*S//100000


def lower(i,j):
    require(i<=j)
    return min(lo(i),lo(j))


def constants():
    g.verify(0,790,lambda a,b: K(a,b)[1]*100000 < 1635*S)
    g.verify(0,10,lambda a,b: K(a,b)[3] < -200*S)
    g.verify(0,790,lambda a,b: K(a,b)[3] < S+25*max(0,-K(a,b)[1]))
    g.verify(466,790,lambda a,b: K(a,b)[3] < S)
    g.verify(662,790,lambda a,b: K(a,b)[3] < 60*K(a,b)[0])
    g.verify(10,200,lambda a,b: 100*K(a,b)[1] < -114*S)
    g.verify(200,270,lambda a,b: K(a,b)[2] > 0)
    g.verify(270,393,lambda a,b: K(a,b)[3]*10 < 63*S)
    g.verify(10,150,lambda a,b: 100*K(a,b)[1] < -260*S)
    g.verify(0,270,lambda a,b: K(a,b)[3] < 25*max(0,-K(a,b)[1]))
    g.verify(196,346,lambda a,b: K(a,b)[3] < 21*S)
    g.verify(736,1459,lambda a,b: 1000*K(a,b)[0] > 7*S)
    g.verify(310,376,lambda a,b: 1000*(K(a+17*m,b+17*m)[1]-K(a,b)[0]) < 55*S)
    require(-lo(19600)-lo(46600)+Q(5,2)*502*S/1000 < Q(260,100)*S)
    require(21+12+25*Q(260,100)+Q(502,7)<200)
    require(36*1635+50200<114000 and 36+25*Q(114,100)+11+60*Q(502,1000)<200)


def shifted(p):
    u = [sum(q[p-i:p+1])*mm for i in range(p)]
    A = Q(scale[p],100)
    require(sum(Q(4*Z,4*Z+x)**3 for x in u)>A)
    g.verify(530,4000,lambda a,b:
             sum(K(a+x,b+x)[0] for x in u) > A*K(a,b)[1])
    return A


def offset_budget(e,v,A):
    left = -lo(D)+max(0,-lo(D+e))
    right = sum(max(0,-lo(D+x)) for x in v[1:])
    require(D+v[-1]>=53400 and v[0]==0)
    return left+(left+right)/A


def advance(t,start,stop,j=1):
    # Raise a lower bound using j*f(x) >= t on the short increasing branch.
    if j*hi(stop)<t:
        return stop+1
    while start<stop:
        h=(start+stop+1)//2
        if j*hi(h)<t:
            start=h
        else:
            stop=h-1
    return start


def run(p):
    A=shifted(p)
    v=[x*100 for x in g.offsets(270)]
    require(v[1]==19600 and v[2]==24300 and v[3]>=27000)
    require(-lo(D)+2*sum(max(0,-lo(D+x)) for x in v[1:]) < 502*S//1000)
    a=[20000]*(p-1)
    a[0]=max(a[0],v[1])
    u=[sum(q[p-i:p]) for i in range(p)]
    z=[0]
    for j in range(1,J+1):
        z.append(z[-1]+cap(p+j))
    for step in range(1,11):
        B=offset_budget(a[0],v,A)
        for j in range(1,len(v)):
            v[j]=advance(-B,v[j],53300,j)
            require(v[j]<=53300)
            if j>=2: v[j]=max(v[j],v[1]+15000)
        for i in range(p-1):
            left=sum(upper(sum(a[i:h]),u[h]-u[i]) for h in range(i+2,p))
            past=sum(lower(sum(a[h:i]),u[i]-u[h]) for h in range(i))
            future=sum(lower(D+sum(a[:i])+v[min(j,7)],q[p]+u[i]+z[j])
                       for j in range(1,J+1))
            if i==0:
                excess=future-left
                lead=lo(D)
            else:
                lead=lower(D+sum(a[:i]),q[p]+u[i])
            a[i]=advance(past+lead+future-left,a[i],q[p-i-1])
            if a[i]>q[p-i-1]:
                print(p, 'excluded',step,i,q[p-i-1])
                return None
    print(p, 'advantage',excess*10**6//S, 'offset',v[1], 'gaps',*a)
    return excess


if __name__=='__main__':
    constants()
    for p in range(2,13):
        excess=run(p)
        if p>=9:
            require(excess is None)
        else:
            require(excess is not None)
            require(excess*1000 > (55 if p==2 else 19)*S)
