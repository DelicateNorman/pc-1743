"""Independent rational checks for PC-1743, including failure controls."""
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt

r = Q('0.371')
c = Q('0.779')

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def minus(x,y):
    return tuple(a-b for a,b in zip(x,y))

def planes(R=Q('0.3714'),weights=(220,220,220,242,98)):
    z=Q(-12,55)
    D=1-z*z
    # Coordinates with Euclidean scales (sqrt(D),sqrt(3D),1).
    w=[(1,0,z),(-Q(1,2),Q(1,2),z),(-Q(1,2),-Q(1,2),z),(0,0,1),(0,0,-1)]
    assert sum(weights)==1000
    assert all(dot(weights,col)==0 for col in zip(*w))
    best=1
    for a,b,f in combinations(w,3):
        x,y=minus(b,a),minus(f,a)
        m=[x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3)]
        h=dot(m,a)
        value=Q(dot(weights,[abs(dot(m,v)-h) for v in w]),1000)
        norm2=dot([v*v for v in m],(1/D,1/(3*D),1))
        assert norm2>0 and value**2>R**2*norm2
        best=min(best,value**2/norm2)
    return best

def root(v):
    d=10**12
    j=isqrt(v.numerator*d*d//v.denominator)
    lo,hi=Q(j,d),Q(j+1,d)
    assert lo**2<=v<=hi**2
    return lo,hi

def height(floor=c):
    # Direct enclosures in z, with no use of polynomial coefficients.
    for i in range(5000,10000):
        x,y=Q(i,10000),Q(i+1,10000)
        a2=r*r+(1-r*r)*x*x
        assert 16*a2*r**4*(1+x)**2>floor**2*(2*r*r*(1+y)+(1-r*r)*y*y)**2

def boxes(goal=r*r,depth=24):
    # Work with the original pair of pole probabilities at h=a-c.
    # No derivative test on ratio (6) or monotonicity of the angle bound.
    work=[(Q('0.575'),Q(1),c,Q(1),0)]
    u,U=root(1-r*r)
    count=0
    largest=0
    while work:
        x,y,a,b,n=work.pop()
        assert n<=depth
        p,P=root(1-y*y)[0],root(1-x*x)[1]
        L=y*min(1,y*b+P*root(1-a*a)[1])
        if 2*L<a+r:
            continue
        # h=a_actual-c. Bound numerators down and denominators up.
        lower=(r+a-c)/(2*(2*b-c))+(r-b+c)/(2*(2*L-2*a+c))
        A=1-min(r/y,lower)
        T=2-(2-A)*x*x
        m=p*x*(p*u+x*r)/(y*U-p*r)
        score=A*(T*T-max(0,2*m-T)**2)/(4*T)
        if score<goal:
            largest=max(largest,score)
            count+=1
        elif y-x>b-a:
            z=(x+y)/2
            work.extend([(x,z,a,b,n+1),(z,y,a,b,n+1)])
        else:
            z=(a+b)/2
            work.extend([(x,y,a,z,n+1),(x,y,z,b,n+1)])
    return count,largest

def reject(fn):
    try:
        fn()
    except AssertionError:
        return
    raise AssertionError("unexpected pass")

if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Enable assertions")
    print("10 projective planes, minimum squared value",planes())
    height()
    print("5000 height intervals passed")
    n,q=boxes(Q("0.136"))
    print("Adaptive bound passed on",n,"retained boxes, largest score below",Q((q*10**10).__floor__()+1,10**10))
    reject(lambda:planes(Q('0.37142')))
    reject(lambda:planes(weights=(220,220,220,98,242)))
    reject(lambda:height(Q('0.780')))
    reject(lambda:boxes(goal=Q(1,9),depth=12))
    print("Rejected raised PVM radius, transposed weights, false height bound and overstrong scalar test.")
