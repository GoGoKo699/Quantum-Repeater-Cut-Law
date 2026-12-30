"""Enumerate independent edge count types, keeping the common edge fixed."""
from math import comb, log2, isclose

def ranks(n):
    return [(log2(comb(n,j)),comb(n,j)*3**(n-j)/4**n) for j in range(n+1)]

for n in (12, 20, 50):
    r=ranks(n)
    assert isclose(sum(w for _,w in r),1)
    bound=round(1.5*n)
    joint=sum(p*q*t for x,p in r for y,q in r for z,t in r
              if min(x+y,x+z)>=bound)
    tails=[(p,sum(q for y,q in r if x+y>=bound)) for x,p in r]
    conditional=sum(p*t*t for p,t in tails)
    wrong=sum(p*t for p,t in tails)**2
    assert abs(joint-conditional)<1e-11
    assert conditional>wrong
    print(n,joint,wrong)
print('PASS')
