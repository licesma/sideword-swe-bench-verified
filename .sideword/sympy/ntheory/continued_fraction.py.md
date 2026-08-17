---
style: plain
---

## continued_fraction#if:all(i.is_Rational for i in e.atoms())/if:e.is_Integer/else/assign:p, d {lead}
this should not have to work very hard- no
simplification, cancel, etc... which should be
done by the user.  e.g. This is a fancy 1 but
the user should simplify it first:
sqrt(2)*(1 + sqrt(2))/(sqrt(2) + 2)

## continued_fraction#if:all(i.is_Rational for i in e.atoms())/if:e.is_Integer/else/if:d.is_Integer/if:p.is_Add and len(p.args) == 2 {lead}
look for a + b*c
with c = sqrt(s)

## continued_fraction#if:all(i.is_Rational for i in e.atoms())/if:e.is_Integer/else/if:d.is_Integer/if:a.is_Integer/if:b.is_Integer and ( c.is_Pow and c.exp is S.Half and c.base.is_Integer)/assign:c {lead}
(a + b*sqrt(c))/d

## continued_fraction_periodic#assign:sd~1 {lead}
check for rational case

## continued_fraction_periodic#if:q < 0 {lead}
irrational case with sd != Integer

## continued_fraction_periodic#if:n < 0/assign:one_f/arg:1 - f {trail}
1-f < 1 so cf is [0 ... [...]]
