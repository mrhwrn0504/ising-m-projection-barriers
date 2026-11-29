"""Outward-rounded finite-n certificate; no floating point sign decisions.

Decimal.exp is correctly rounded (ROUND_HALF_EVEN). Its adjacent Decimal
numbers enclose the exact exponential. Rational shell exponents are first
formed as outward-rounded intervals; the monotone exponential is then
applied to both endpoints. All following operations use directed rounding.
"""
from decimal import Decimal as Q, localcontext, ROUND_FLOOR, ROUND_CEILING
from math import comb
from pathlib import Path
import json

PREC = 60

def op(a, b, fn, rounding):
    with localcontext() as ctx:
        ctx.prec = PREC
        ctx.rounding = rounding
        return fn(a,b)

class I:
    def __init__(self, lo, hi=None):
        self.lo=Q(lo); self.hi=Q(lo if hi is None else hi)
    def __add__(self, other):
        other=cv(other)
        return I(op(self.lo,other.lo,lambda a,b:a+b,ROUND_FLOOR),
                 op(self.hi,other.hi,lambda a,b:a+b,ROUND_CEILING))
    __radd__=__add__
    def __neg__(self): return I(self.hi.copy_negate(),self.lo.copy_negate())
    def __sub__(self, other): return self+-cv(other)
    def __rsub__(self, other): return cv(other)+-self
    def __mul__(self, other):
        other=cv(other)
        pairs=[(a,b) for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return I(min(op(a,b,lambda x,y:x*y,ROUND_FLOOR) for a,b in pairs),
                 max(op(a,b,lambda x,y:x*y,ROUND_CEILING) for a,b in pairs))
    __rmul__=__mul__
    def __truediv__(self, other):
        other=cv(other)
        assert other.lo>0
        inv=I(op(Q(1),other.hi,lambda a,b:a/b,ROUND_FLOOR),
              op(Q(1),other.lo,lambda a,b:a/b,ROUND_CEILING))
        return self*inv

def cv(x): return x if isinstance(x,I) else I(x)
def exp_point(x):
    with localcontext() as ctx:
        ctx.prec=PREC
        v=x.exp()
        return I(v.next_minus(),v.next_plus())
def exp_interval(x):
    x=cv(x)
    # Decimal.exp is correctly rounded. Monotonicity plus adjacent values
    # encloses exp of every exact real in the interval, including the
    # rounded rational input to the shell exponent.
    return I(exp_point(x.lo).lo,exp_point(x.hi).hi)
def minimum(x,a): return I(min(x.lo,a),min(x.hi,a))
def square(x):
    if x.lo>=0: return x*x
    if x.hi<=0: return (-x)*(-x)
    return I(0, max((x*x).hi, Q(0)))

N=200
D=N*(N-1)//2
levels=[I(1)-I(2*j*(N-j))/D for j in range(N//2+1)]
mult=[(2 if j<N//2 else 1)*comb(N,j) for j in range(N//2+1)]

def distribution(beta):
    # energy relative to its maximum is exactly -2j(n-j).
    weights=[exp_interval(I(beta)*I(-2*j*(N-j))/N)*m
             for j,m in enumerate(mult)]
    z=sum(weights,I(0))
    return [w/z for w in weights]

def summaries(beta, alpha, lam):
    ps=distribution(beta)
    mean=sum((p*r for p,r in zip(ps,levels)),I(0))
    cumulative=I(0)
    top=levels[-1]
    for j in range(len(levels)-1):
        cumulative=cumulative+ps[j]
        top=top+(levels[j]-levels[j+1])*minimum(cumulative,alpha)/alpha
    gap=top-mean-I(2)*lam*beta/N
    center=(mean.lo+mean.hi)/Q(2)
    variance=sum((p*square(r-I(center)) for p,r in zip(ps,levels)),I(0))
    return gap,variance,ps

def run():
    with localcontext() as ctx:
        ctx.prec=PREC
        alpha=Q('.02'); upper_lambda=Q('4.1'); lower_lambda=Q('3.9')
        width=Q('.001'); half=width/2
        C=I(D)/N*(levels[0]-levels[-1])
        density_factor=exp_point((C*half).hi)
        lower_bound=Q('Infinity')
        for i in range(1400):
            beta=(Q(i)+Q('.5'))*width
            gap,var,_=summaries(beta,alpha,upper_lambda)
            # stop-loss formula: 0 <= top' <= (D/n)/alpha * Var(r).
            # A valid absolute bound for gap' is the sum of both derivatives.
            H=(I(D)/N*(I(1)+I(1)/alpha)*var*density_factor+I(2)*upper_lambda/N)
            bound=(gap-H*half).lo
            lower_bound=min(lower_bound,bound)
        trap_gap,_,_=summaries(Q('.5'),Q('.5'),lower_lambda)
        ps=distribution(Q('1.4'))
        endpoint=ps[0]
        bridge=sum((p for j,p in enumerate(distribution(Q('.5')))
                    if N-2*j<=40),I(0))
        target=I(1)/(N**3)
        assert lower_bound>Q('.02'), lower_bound
        assert trap_gap.hi<0, trap_gap.hi
        assert endpoint.lo>target.hi, (endpoint.lo,target.hi)
        assert bridge.lo>Q('.9'), bridge.lo
        ladder=[Q(x) for x in ('0','.58','.92','1.09','1.24','1.4')]
        ladder_margins=[]
        for left,right in zip(ladder,ladder[1:]):
            gl,_,pl=summaries(left,alpha,upper_lambda)
            rl=sum((p*r for p,r in zip(pl,levels)),I(0))
            selected=gl+rl+I(2)*upper_lambda*left/N
            pr=distribution(right)
            rr=sum((p*r for p,r in zip(pr,levels)),I(0))
            margin=selected-rr-I(2)*upper_lambda*right/N
            assert margin.lo>0, (left,right,margin.lo)
            ladder_margins.append(str(margin.lo))
        result={'n':N,'alpha_u':'.02','alpha_v':'.5',
                'lambda_interval':['3.9','4.1'],'a':'1.4','b':'.5',
                'good_gap_uniform_lower':str(lower_bound),
                'trap_gap_upper':str(trap_gap.hi),
                'endpoint_mass_lower_at_a':str(endpoint.lo),
                'bridge_mass_lower_at_b':str(bridge.lo),
                'cells':1400,'precision':PREC,
                'five_round_lower_ladder':[str(v) for v in ladder],
                'ladder_kkt_margins_lower':ladder_margins,
                'method':'directed Decimal arithmetic plus analytic cell Lipschitz bounds'}
        Path(__file__).with_name('c5_certificate.json').write_text(json.dumps(result,indent=2))
        print(json.dumps(result,indent=2))

if __name__=='__main__': run()
