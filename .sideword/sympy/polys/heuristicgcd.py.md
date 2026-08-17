---
style: plain
---

## <module> {doc}
Heuristic polynomial GCD algorithm (HEUGCD). 

## _gcd_interpolate {doc}
Interpolate polynomial GCD from integer GCD. 

## _gcd_interpolate#if:ring.ngens == 1 {lead}
TODO: don't expose poly repr implementation details

## _gcd_interpolate#if:ring.ngens == 1/while:h/if:g {lead}
f += X**i*g

## _gcd_interpolate#if:ring.ngens == 1/else/while:h/if:g {lead}
f += X**i*g
