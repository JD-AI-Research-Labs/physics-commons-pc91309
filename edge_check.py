"""Rational bounds for edge.md. Use Python 3 and the sibling gap_certificate.py."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gap_certificate as g
from fractions import Fraction as Q

S, Z, m = g.S, g.Z, g.m
C, t = Q(1075, 1000), 320*m
require = g.require


def k(a,b):
    # Scaled rational k in units 1/S. w = v^2 lies in [l,h]/T.
    T = S*S
    l, h = g.root(a,g.P)**2, (g.root(b,g.P+1)+1)**2
    minus = lambda x: x**3+2*x*x*T
    plus = lambda x: x*T*T+6*T**3
    den = lambda x: 2*(T+x)**3*(3*T+x)**2
    return g.ratio(3*(plus(l)-minus(h))*T*T, 3*(plus(h)-minus(l))*T*T,
                   den(l),den(h))


def mass(x):
    # Lower and upper bounds on integral from x/Z to infinity of -k.
    u,v = Q(g.root(x,g.P),S), Q(g.root(x,g.P+1)+1,S)
    return (3*u*(u*u+2)*S/(4*(g.P+1)*(v*v+1)*(v*v+3)),
            3*v*(v*v+2)*S/(4*g.P*(u*u+1)*(u*u+3)))


def weight(i):
    a,b = k(i*m+t,i*m+t)
    return -Q(b,S),-Q(a,S)


def integrated_bound():
    # Integral of T divided by the decreasing step cap, from 1 to infinity.
    def tail(x):
        if x is None:
            return 0,0
        a,b = mass(x*m+t)
        u,v = k(x*m,x*m)
        return C*a+Q(u,S), C*b+Q(v,S)
    y = 0
    total = Q(0)
    for i,cap in enumerate(g.CAPS):
        z = y+cap if i+1 < len(g.CAPS) else None
        if z is None or z > 1000:
            total += (tail(max(y,1000))[0]-tail(z)[1])*1000/cap
        y = z
    require(total>Q(222,1000))
    loss = C*weight(2000)[1]
    require(loss<Q(8,1000))
    first = C*(Q(1,2)-weight(0)[0]-min(weight(230)[0],weight(300)[0]))
    require(first<Q(504,1000))
    require(first-total+loss<Q(290,1000))
    print("first, integral, loss, upper bound in millionths (outward)")
    print(-(-first*10**6//1),total*10**6//1,
          -(-loss*10**6//1), -(-(first-total+loss)*10**6//1))


def comparison():
    b=g.offsets(299)
    require(b[1]==229 and b[2]>=277)
    excess=sum(min(g.f(299+b[min(i,7)]), g.f(346*(i+1))) for i in range(1,25))
    require(excess>Q(43,1000)*S)
    require(g.f(528)>-Q(2,1000)*S)
    g.verify(299,347,lambda a,b: g.kernel(a,b)[3] < Q(42,10)*S)
    g.verify(770,780,lambda a,b: g.kernel(a,b)[1] < Q(17,1000)*S)
    require(g.kernel(770*m,770*m)[2]>0 and g.kernel(780*m,780*m)[3]<0)
    print("row excess lower bound in millionths",excess*10**6//S)


if __name__=="__main__":
    require(k(t,t)[1]<0 and k(2*m,2*m)[0]>Q(9,10)*S)
    require(max(g.upper(2),g.upper(230)) < -C*S/2)
    require(g.upper(300) < -Q(292,1000)*S)
    g.verify(0,4000,lambda a,b:
             k(a,b)[0] > 2*k(a+t,b+t)[1] and
             g.kernel(a,b)[1] < -C*k(a+t,b+t)[1])
    g.verify(1000,2000,lambda a,b:
             g.kernel(a,b)[3] + C*g.kernel(a+t,b+t)[1] < 0)
    require(g.root(4*Z,g.P)>S and Q(108,100)**4 < 2**3)
    integrated_bound()
    comparison()
