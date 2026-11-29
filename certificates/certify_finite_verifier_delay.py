"""Directed-Decimal fixed-verifier population-delay certificate, n=2000.
No stochastic-update or arithmetic-time guarantee is asserted.
"""
import json
from pathlib import Path
from math import comb
from decimal import localcontext
from certify_c5 import I, Q, PREC, exp_point

n=2000
D=n*(n-1)//2

def main():
    with localcontext() as ctx:
        ctx.prec=PREC
        levels=[I(1)-I(2*k*(n-k))/D for k in range(n//2+1)]
        mult=[(2 if k<n//2 else 1)*comb(n,k) for k in range(n//2+1)]
        def stats(beta):
            # These rational exponents terminate exactly in base ten for
            # n=2000 and the specified terminating-decimal beta grid.
            weights=[exp_point(beta*Q(-2*k*(n-k))/Q(n))*m
                     for k,m in enumerate(mult)]
            z=sum(weights,I(0))
            mean=sum((w*x for w,x in zip(weights,levels)),I(0))/z
            second=sum((w*x*x for w,x in zip(weights,levels)),I(0))/z
            variance=second-mean*mean
            return I(D)/n*variance,weights,z
        lower=Q('Infinity')
        for j in range(221):
            beta=Q('1.1')+Q(j)*Q('.005')
            deriv,weights,z=stats(beta)
            assert deriv.lo>0
            lower=min(lower,deriv.lo)
            if j==0:
                reject=sum((w for k,w in enumerate(weights)
                            if (n-2*k)**2<=n),I(0))/z
            if j==20:
                endpoint=weights[0]/z # beta=1.2
            if j%50==0:
                print('grid',j,'of 220',flush=True)
        # exp(-n*h/4)=exp(-2.5); interval operations round outwards.
        d=exp_point(Q('-2.5'))*I(lower)
        e=I(2)*reject/(I(1)-reject)/d
        T=1000
        assert e.hi<=1
        assert (I(T)*e).hi<Q('.1')
        assert endpoint.hi<Q('1e-70'), endpoint.hi
        result=dict(n=n,precision=PREC,b0='1.1',b1='1.2',grid_end='2.2',
            grid_points=221,grid_spacing='.005',grid_derivative_lower=str(lower),
            strip_derivative_lower=str(d.lo),rejection_upper=str(reject.hi),
            step_upper=str(e.hi),rounds=T,total_drift_upper=str((I(T)*e).hi),
            endpoint_at_b1_upper=str(endpoint.hi),
            scope='Population exact refitting, any adaptive nonnegative penalties, uniform start; not empirical updates.',
            method='60-digit directed Decimal intervals; adjacent correctly rounded exponentials; analytic log-derivative bound between grid points.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
