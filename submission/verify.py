"""PC-1743. Rational enclosure of the scalar bounds. Python 3, standard library."""
from fractions import Fraction as F
from math import isqrt

r = F(371,1000)
c = F(779,1000)
scale = 10**8

def down(x):
    return F(isqrt((x.numerator*scale**2)//x.denominator),scale)

def up(x):
    return down(x)+F(1,scale)

def chord(a,l):
    if a<=l:
        return l
    return l*(a*l+up((1-l*l)*(1-a*a)))

def verify(n=400):
    if not __debug__:
        raise SystemExit("Enable assertions")
    assert 2*r<c<1 and (c+r)/2 >= F(57,100)
    assert F(928,1000)**2 < 1-r*r < F(929,1000)**2
    # (2+X)^4 times the polynomial in z=(1+X)/(2+X)
    for x in range(5):
        z=F(1+x,2+x)
        d=1-r*r
        poly=16*r**4*(r*r+d*z*z)*(1+z)**2-c*c*(2*r*r*(1+z)+d*z*z)**2
        coeff=[171769693070721,1840943959421800,2829937935169026,1208328274542216,9144054705601]
        assert min(coeff)>0
        assert poly*(2+x)**4 == F(111,10**18)*sum(q*x**i for i,q in enumerate(coeff))
    assert F(1,4)*(1-r*r)<2*r*r
    t=F(12,55)
    d=1-t*t
    R=F(3714,10000)
    assert F(66,100)*t==F(144,1000)
    assert F(34,100)+F(144,1000)*t > R
    assert 3*F(22,100)**2*d > R**2
    for v,w in [(1+t,F(98,1000)),(1-t,F(242,1000))]:
        assert d*(F(33,100)*v+w)**2 > R**2*(v*v+d/4)
    print('Height polynomial and projective model verified.')
    top=F(0)
    rows=0
    for i in range(57*n//100,n):
        x,y=F(i,n),F(i+1,n)
        B=r/y
        for j in range(n):
            a=c+(1-c)*j/n
            b=a+(1-c)/n
            L=chord(a,y)
            t=2*L-2*r-c
            if t<=0:
                w=0
            else:
                assert 2*L-2*b+c>0 and b>=(2*r+c)/2
                w=t/(2*L-2*b+c)
            B=min(B,(2+(2*r-c)/(2*a-c)-w)/4)
            rows+=1
        A=1-B
        T=A+(2-A)*(1-x*x)
        p=down(1-y*y)
        den=929*y-371*p
        assert den>0 and 0<A<1 and T>0
        M=max(T/2,p*x*(928*p+371*x)/den)
        val=A*M*(T-M)/T
        top=max(top,val)
        assert M>T or val<r*r
    print('Boxes verified:',rows)
    print('Upper bound rounded up at 1e-8:',(top*10**8).__ceil__(),'/',10**8)
    assert top<r*r

if __name__=='__main__':
    verify()
