---
style: plain
---

## bench_R1 {doc}
real(f(f(f(f(f(f(f(f(f(f(i/2)))))))))))

## bench_R2 {doc}
Hermite polynomial hermite(15, y)

## bench_R3 {doc}
a = [bool(f==f) for _ in range(10)]

## bench_R4#pass {lead}
we don't have Tuples

## bench_R5 {doc}
blowup(L, 8); L=uniq(L)

## bench_R6 {doc}
sum(simplify((x+sin(i))/x+(x-sin(i))/x) for i in range(100))

## bench_R7 {doc}
[f.subs(x, random()) for _ in range(10**4)]

## bench_R8 {doc}
right(x^2,0,5,10^4)

## _bench_R9 {doc}
factor(x^20 - pi^5*y^20)

## bench_R10 {doc}
v = [-pi,-pi+1/10..,pi]

## bench_R11 {doc}
a = [random() + random()*I for w in [0..1000]]

## bench_S1 {doc}
e=(x+y+z+1)**7;f=e*(e+1);f.expand()

## benchmarks#item:bench_R10 {lead}
_bench_R9,

## benchmarks {lead}
bench_S1,
