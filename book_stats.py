# Listings of the book are executed here, so every printed number is real.
from math import comb, sqrt
def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z*z/n
    c = p + z*z/(2*n); w = z * sqrt(p*(1-p)/n + z*z/(4*n*n))
    return (c - w)/d, (c + w)/d
def mcnemar(only_a, only_b):
    n = only_a + only_b
    tail = sum(comb(n, k) for k in range(min(only_a, only_b) + 1))
    return min(1.0, 2 * tail / 2**n)
def kappa(yy, yn, ny, nn):
    n = yy+yn+ny+nn; po = (yy+nn)/n
    pe = ((yy+yn)*(yy+ny) + (ny+nn)*(yn+nn)) / n**2
    return (po - pe)/(1 - pe)
def rrf(*lists, k=60):
    score = {}
    for ranked in lists:
        for place, doc in enumerate(ranked, 1): score[doc] = score.get(doc, 0) + 1/(k + place)
    return sorted(score, key=score.get, reverse=True)
def context_precision(rel):
    hits = 0; total = 0
    for k, r in enumerate(rel, 1):
        if r: hits += 1; total += hits / k
    return total / hits if hits else 0
if __name__=='__main__':
    print('wilson 34/38',wilson(34,38),'31/73',wilson(31,73),'39/73',wilson(39,73),'14/27',wilson(14,27),'1/27',wilson(1,27))
    print('mcnemar 11 3',mcnemar(11,3),' 13 0',mcnemar(13,0)); print('kappa 40 5 5 50',kappa(40,5,5,50),' 90 5 4 1',kappa(1,5,4,90))
    print(rrf(['a','b','c'],['c','a','d'])); print('cp 1,0,1',context_precision([1,0,1]),'0,1,1',context_precision([0,1,1]))
    print('pass@3',1-.25**3,'pass^3',.75**3,'.9^10',.9**10)
