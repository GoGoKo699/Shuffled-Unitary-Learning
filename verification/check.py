"""Verify the matched-register spin law and four-spin slope bounds."""
from itertools import product
from collections import Counter
from math import comb, sqrt


# All spin labels are doubled throughout this check.
def couple(spins):
    d = Counter({0:1})
    for j in spins:
        e = Counter()
        for k,n in d.items():
            for l in range(abs(k-j),k+j+1,2):
                e[l] += n
        d = e
    return d


def cost(d):
    D = sum((s+1)*m for s,m in d.items())
    root = {s:sqrt((s+1)*m/D) for s,m in d.items()}
    f = {}
    for s,v in root.items():
        for j in range(abs(s-1),s+2,2):
            f[j] = f.get(j,0)+v
    score = sum(x*x for x in f.values())/4
    sums = sum((root.get(s+2,0)-root.get(s,0))**2
               for s in range(max(d)%2-2,max(d)+1,2))
    assert abs(1-score-(sums+root.get(0,0)**2)/4) < 1e-12
    return 1-score


def choose(k,x):
    return comb(k,(k+x)//2) if abs(x)<=k and (x+k)%2==0 else 0


for a,b,k in product(range(11),range(11),range(10)):
    d = couple([a,b]+[1]*k)
    for s in range((a+b+k)%2,a+b+k+1,2):
        assert d[s] == sum(choose(k,s-j)-choose(k,s+j+2)
                           for j in range(abs(a-b),a+b+1,2))
    cost(d)
worst = 0
for a,b,c,d in product(range(9), repeat=4):
    spins = couple([a,b,c,d])
    error = cost(spins)
    for s in range((a+b+c+d)%2,a+b+c+d+1,2):
        assert abs(spins[s]-2*spins[s+2]+spins[s+4]) <= 8
    norm = error*(a+1)*(b+1)*(c+1)*(d+1)/((1+(a+b)/2)*(1+(c+d)/2))
    worst = max(worst,norm)
print("1,210 matched-spin and 6,561 four-spin checks passed.")
print("Largest conditional ratio in test",round(worst,6))
