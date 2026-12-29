"""Rational checks for interior.md. Uses gap_certificate.py and edge_check.py."""
from pathlib import Path
import sys
from fractions import Fraction as Q

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import gap_certificate as g
from edge_check import k

S, m, require = g.S, g.m, g.require


def weights(i):
    """Lower bounds, scaled by S, on [i,i+1] thousandths for all G."""
    a, b = i*m, (i+1)*m
    left, right = a+80*m, b+135*m
    K = max(k(left,left)[1], k(right,right)[1])
    F = g.kernel(a,b)[1]
    opposite = min(g.f(i+160), g.f(i+271))
    upper_h = g.kernel(a,b)[3] + max(
        g.kernel(a+j*m,b+j*m)[3] for j in range(160,271))
    base = 1000*(opposite-F) - 400*K
    return base//1000, (base - 48*upper_h)//1000


def budget(j, c):
    """Upper bound in units 1/S for G in [j,j+1] thousandths."""
    numerator = (200*S + 800*k(j*m//2,(j+1)*m//2)[1]
                 - 2000*g.f(j) + 2*c*g.kernel(j*m,(j+1)*m)[3])
    return -((-numerator)//1000)


def scalar():
    g.verify(160,270,lambda a,b: g.kernel(a,b)[2]>0)
    require(g.f(780)>S//100)
    P, H = zip(*(weights(i) for i in range(800)))
    require(min(H)>0 and min(H[:35])*10>88*S)
    require(min(P[35:])>0 and min(P[35:80])*10>53*S)
    require(max(budget(i,48) for i in range(160,270))*10 < 88*S)
    require(max(budget(i,0) for i in range(160,270))*10 < 53*S)
    for i in range(800,4000):
        x = (i+136)*m
        require(-2*k(x,x)[1]-5*g.upper(i)+5*g.f(i+271)>0)
    require(Q(4135,4000)**4 < Q(6,5)**3)
    for i in range(80,621):
        lower = min(g.f(160+i),g.f(780))
        require(100*lower+15*P[i]>S)
        for j in range(80,621-i):
            lower = min(g.f(160+i+j),g.f(780))
            require(1000*lower*S + 8*P[i]*P[j] > 10*S*S)


def pressure(a, M, J):
    """Gap in [a,a+5] thousandths. Sum the first M-1 terms and a power tail."""
    r = a+5
    positive = sum(n*(S//100 if n*r < 780 else min(S//100,g.f(n*r)))
                   for n in range(2,M))
    require(M*r>=780 and 0<g.f(M*r) and g.upper(M*r)<S//100)
    tail = 3*M*M*g.f(M*r)*(J-1)//J
    B = max(budget(j,0) for j in range(a,r))
    require(B>0)
    return Q(g.f(a)+positive+tail,S) - Q(15*B,100*S) - Q(2*B*B,1000*S*S)


def ranks():
    choices = ((50,1),(100,1),(200,1),(50,2),(100,2),(200,2),
               (100,3),(200,3),(200,4))
    rank = 13
    print("cap in thousandths, M, J, rank, surplus in millionths (down)")
    for a in range(265,159,-5):
        for M,J in choices:
            surplus = pressure(a,M,J)
            if surplus > Q(1,50):
                break
        else:
            raise ArithmeticError(a)
        rank += M*J**3
        print(a,M,J,rank,surplus*10**6//1)
    require(rank<40000)


if __name__ == "__main__":
    scalar()
    ranks()
