"""Exact certificate for the tapered gap bounds. Python 3, standard library."""
from fractions import Fraction as Q
from functools import lru_cache

S = 10**18                  # units for v, pi, F and H
Z = 10**9                   # units for distances
m = Z // 1000
T = S**2
CAPS = (393,346,323,309,299,292,287,282,279,276,274,272,270)
HORIZON = 800


def require(test):
    if not test:
        raise ArithmeticError("failed strict inequality")


def atan_recip(d):
    # Alternating sum through powers 49 and 51.
    a = sum(Q((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(25))
    return a-Q(1,51*d**51), a


a,b = atan_recip(5)
c,d = atan_recip(239)
P = 3141592653589793238
require(P < S*(16*a-4*d) < S*(16*b-4*c) < P+1)     # Machin


@lru_cache(None)
def root(x, p):
    # floor of S v for z=x/Z, pi=p/S.
    lo, hi = 0, S
    rhs = 6*p*x*T
    while Z*hi*(hi*hi+3*T) <= rhs:
        hi *= 2
    while lo+1 < hi:
        u = (lo+hi)//2
        if Z*u*(u*u+3*T) <= rhs:
            lo = u
        else:
            hi = u
    return lo


def ratio(a,b,c,d):
    # [a,b]/[c,d], c>0. All numbers are integers, output in units 1/S.
    return a*S//(d if a>=0 else c), -((-b*S)//(c if b>=0 else d))


def polys(w):
    # Homogeneous positive and negative parts at v^2=w/T.
    p = 2*w**4+5*w**3*T
    q = 7*w*w*T**2+49*w*T**3+63*T**4
    r = 14*w**6+45*w**5*T+189*T**6
    t = 91*w**4*T**2+854*w**3*T**3+2016*w**2*T**4+1575*w*T**5
    return p,q,r,t,(T+w)**5*(3*T+w)**3,(T+w)**7*(3*T+w)**4


@lru_cache(None)
def kernel(x,y):
    # Lower, upper bounds for F=k' and H=k'' over [x/Z,y/Z].
    u,v = root(x,P),root(y,P+1)+1
    a,b,c,d,e,h = polys(u*u)
    A,B,C,D,E,H = polys(v*v)
    j,k = 6*P*u*T**3, 6*(P+1)*v*T**3
    r,s = 12*P*P*T**4, 12*(P+1)**2*T**4
    return (*ratio(j*a-k*B,k*A-j*b,e,E), *ratio(r*d-s*C,s*D-r*c,h,H))


def verify(start,end,test):
    todo = [(start*m,end*m)]
    while todo:
        a,b = todo.pop()
        if not test(a,b):
            if a+1>=b:
                raise ArithmeticError((start,end,a,b))
            t = (a+b)//2
            todo.extend(((a,t),(t,b)))


def weight(t):
    return (Z-2*t)**5


def outer(a,b,low,high):
    return min(kernel(a+low*m,b+low*m)[0],kernel(a+high*m,b+high*m)[0])


def constants():
    # A and B in the note, including the derivative inequalities for scaling.
    verify(270,535,lambda a,b:
           kernel(a,b)[2]>0 and
           (Z-2*(b-270*m))*kernel(a,b)[2]+10*Z*kernel(a,b)[0]>0 and
           81*kernel(a,b)[2]+700*kernel(a,b)[0]>0)
    verify(0,280,lambda a,b:
           (kernel(a,b)[3]+50*kernel(a,b)[1])*Z**5 < -250*S*weight(a))
    verify(270,790,lambda a,b:
           kernel(a,b)[3]*Z**5 < 12*S*weight(min(280*m,b-270*m)))
    verify(280,790,lambda a,b:
           kernel(a,b)[3] < 50*max(0,-kernel(a,b)[1])+40*outer(a,b,270,814))
    verify(550,790,lambda a,b: kernel(a,b)[3] < 60*outer(a,b,0,280))
    verify(280,2000,lambda a,b:
           5*outer(a,b,270,814)>2*max(0,kernel(a,b)[1]))
    verify(530,2000,lambda a,b:
           5*outer(a,b,270,420)>3*max(0,kernel(a,b)[1]))
    require(Q(2000,2814)**7>Q(2,5)**3 and Q(2000,2420)**7>Q(3,5)**3)
    require(f(534)>0 and f(270)>-445*S//1000 and f(420)>-53*S//1000)
    require(max(upper(20),upper(140))*4 < -11*S)
    require(6*upper(264)*4 < -11*S)
    for D,cap in ((Q(445,1000),Q(11,4)),(Q(53,1000),Q(206,1000))):
        M = 250/(238-215*D)
        require(M<Q(176,100) and Q(7,2)*D*M<cap)
    require(Q(96,100)**5>Q(76,100))


def f(i):
    return kernel(i*m,i*m)[0]


def upper(i):
    return kernel(i*m,i*m)[1]


def lower_offsets(A):
    v=[0]
    for j in range(1,8):
        i=max(i for i in range(140,534) if -j*upper(i) > S*A)
        v.append(i)
    require(v[6]>=264)
    return v


def offsets(g):
    A=Q(11,4)
    for _ in range(5):
        old=lower_offsets(A)
        D=Q(-f(g),S)
        E=sum(Q(max(0,-f(g+i)),S) for i in old[1:6])
        A=min(A,D+E+Q(5,3)*(D+2*E))
    return lower_offsets(max(A,Q(206,1000)))


def check(p):
    g=CAPS[p-1]
    b=offsets(g)
    total=f(g)
    for i in range(p):
        z=g+sum(CAPS[p-1-i:p-1])
        for j in range(HORIZON):
            if j:
                z+=CAPS[min(p+j,len(CAPS))-1]
            if i or j:
                y=g+b[min(i,7)]+b[min(j,7)]
                require(y<=z)
                total+=min(f(y),f(z))
    require(total>S//10000)
    print(p,g,*b[1:],total*10**6//S)


if __name__=="__main__":
    constants()
    print("rank, cap and seven offsets in thousandths, force lower bound in millionths")
    for p in range(1,len(CAPS)+1):
        check(p)
