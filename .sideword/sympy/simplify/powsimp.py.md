---
style: plain
---

## powsimp#if:combine in ('exp', 'all') {lead}
handle the Mul

## powsimp#if:combine in ('exp', 'all')/assign:c_powers~1 {lead}
Collect base/exp data, while maintaining order in the
non-commutative parts of the product

## powsimp#if:combine in ('exp', 'all')/for:term in expr.args/if:term.is_commutative/if:b.is_Pow or isinstance(b, exp)/assign:b, e {lead}
don't let smthg like sqrt(x**a) split into x**a, 1/2
or else it will be joined as x**(a/2) later

## powsimp#if:combine in ('exp', 'all')/for:term in expr.args/if:term.is_commutative/else/if:nc_part {lead}
This is the logic that combines exponents for equal,
but non-commutative bases: A**x*A**y == A**(x+y).

## powsimp#if:combine in ('exp', 'all')/for:b, e in ordered(iter(c_powers.items())) {lead}
add up exponents of common bases

## powsimp#if:combine in ('exp', 'all')/for:b, e in ordered(iter(c_powers.items()))/if:b and b.is_Rational and not all(ei.is_Number for ei in e) and coeff is not S.One and b not in (S.One, S.NegativeOne) {lead}
allow 2**x/4 -> 2**(x - 2); don't do this when b and e are
Numbers since autoevaluation will undo it, e.g.
2**(1/3)/4 -> 2**(1/3 - 2) -> 2**(1/3)/4

## powsimp#if:combine in ('exp', 'all')/assign:c_powers~2 {lead}
convert to plain dictionary

## powsimp#if:combine in ('exp', 'all')/assign:be~1 {lead}
check for base and inverted base pairs

## powsimp#if:combine in ('exp', 'all')/assign:skip {trail}
skip if we already saw them

## powsimp#if:combine in ('exp', 'all')/assign:be~2 {lead}
check for base and negated base pairs

## powsimp#if:combine in ('exp', 'all')/for:b, e in be~2/if:(b.is_Symbol or b.is_Add) and -b in c_powers and b in c_powers/if:b.is_positive is not None or e.is_integer/if:e.is_integer or b.is_negative/else {trail}
(-b).is_positive so use its e

## powsimp#if:combine in ('exp', 'all')/assign:c_powers~3 {lead}
filter c_powers and convert to a list

## powsimp.ratq {lead}
==============================================================
check for Mul bases of Rational powers that can be combined with
separated bases, e.g. x*sqrt(x*y)*sqrt(x*sqrt(x*y)) ->
(x*sqrt(x*y))**(3/2)
---------------- helper functions

## powsimp.ratq {doc}
Return Rational part of x's exponent as it appears in the bkey.
            

## powsimp.bkey {doc}
Return (b**s, c.q), c.p where e -> c*s. If e is not given then
            it will be taken by using as_base_exp() on the input b.
            e.g.
                x**3/2 -> (x, 2), 3
                x**y -> (x**y, 1), 1
                x**(2*y/3) -> (x**y, 3), 2
                exp(x/2) -> (exp(a), 2), 1

            

## powsimp.bkey#if:e is not None {trail}
coming from c_powers or from below

## powsimp.update {doc}
Decide what to do with base, b. If its exponent is now an
            integer multiple of the Rational denominator, then remove it
            and put the factors of its base in the common_b dictionary or
            update the existing bases if necessary. If it has been zeroed
            out, simply remove the base.
            

## powsimp.update {post}
---------------- end of helper functions

## powsimp#if:combine in ('exp', 'all')/assign:common_b {lead}
assemble a dictionary of the factors having a Rational power

## powsimp#if:combine in ('exp', 'all')/call:bases.sort~1/arg:key {trail}
this makes tie-breaking canonical

## powsimp#if:combine in ('exp', 'all')/call:bases.sort~2/arg:key {trail}
handle longest first

## powsimp#if:combine in ('exp', 'all')/for:base in bases/if:base not in common_b {trail}
it may have been removed already

## powsimp#if:combine in ('exp', 'all')/for:base in bases/assign:last {trail}
True when no factor of base is a radical

## powsimp#if:combine in ('exp', 'all')/for:base in bases/assign:qlcm {trail}
the lcm of the radical denominators

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/assign:bb {trail}
list of factors

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/assign:ee {trail}
(factor's expo. and it's current value in common_b)

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/for:bi in Mul.make_args(b)/if:bib not in common_b or common_b[bib] < bie/assign:ee {trail}
failed

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/if:ee/assign:min1 {lead}
find the number of integral extractions possible
e.g. [(1, 2), (2, 2)] -> min(2/1, 2/2) -> 1

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/if:ee/for:i in range(1, len(ee))/else/for:i in range(len(bb)) {lead}
update base factor counts
e.g. if ee = [(2, 5), (3, 6)] then min1 = 2
and the new base counts will be 5-2*2 and 6-2*3

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/if:ee/for:i in range(1, len(ee))/else/assign:common_b[base] {lead}
update the count of the base
e.g. x**2*y*sqrt(x*sqrt(y)) the count of x*sqrt(y)
will increase by 4 to give bkey (x*sqrt(y), 2, 5)

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/if:last or len(common_b) == 1 or all(k[1] == 1 for k in common_b) {lead~1}
no more radicals in base

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/if:last or len(common_b) == 1 or all(k[1] == 1 for k in common_b) {lead~2}
nothing left to join with

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/if:last or len(common_b) == 1 or all(k[1] == 1 for k in common_b) {lead~3}
no rad's in common_b

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/assign:qlcm~1 {lead}
see what we can exponentiate base by to remove any radicals
so we know what to search for
e.g. if base were x**(1/2)*y**(1/3) then we should
exponentiate by 6 and look for powers of x and y in the ratio
of 2 to 3

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/if:qlcm == 1/break {trail}
we are done

## powsimp#if:combine in ('exp', 'all')/for:base in bases/while:True/if:all(ratq(bi) == 1 for bi in Mul.make_args(b))/assign:last {trail}
we are going to be done after this next pass

## powsimp#if:combine in ('exp', 'all')/for:base in bases/assign:b, q {lead}
this base no longer can find anything to join with and
since it was longer than any other we are done with it

## powsimp#if:combine in ('exp', 'all')/assign:c_powers~4 {lead}
update c_powers and get ready to continue with powsimp

## powsimp#if:combine in ('exp', 'all')/for:(b, q), e in common_b.items() {lead}
there may be terms still in common_b that were bases that were
identified as needing processing, so remove those, too

## powsimp#if:combine in ('exp', 'all')/assert:len(c_powers) == check {trail}
there should have been no duplicates

## powsimp#if:combine in ('exp', 'all')/assert:len(c_powers) == check {post}
==============================================================

## powsimp#if:combine in ('exp', 'all')/assign:newexpr~2 {lead}
rebuild the expression

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/assign:c_powers~1 {lead}
Build c_powers and nc_part.  These must both be lists not
dicts because exp's are not combined.

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/for:i in range(len(c_powers)) {lead}
Pull out numerical coefficients from exponent if assumptions allow
e.g., 2**(2*x) => 4**x

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/assign:c_exp {lead}
Combine bases whenever they have the same exponent and
assumptions allow
first gather the potential bases under the common exponent

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/assign:c_powers~2 {lead}
Merge back in the results of the above to form a new product

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/for:e in c_exp/if:len(bases) == 1 {lead}
calculate the new base for e

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/for:e in c_exp/if:len(bases) == 1/else/assign:unk {lead}
see which ones can be joined

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/for:e in c_exp/if:len(bases) == 1/else/for:bi in bases/if:bi.is_negative/elif:bi.is_polar/call:nonneg.append/arg:bi {trail}
polar can be treated like non-negative

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/for:e in c_exp/if:len(bases) == 1/else/if:len(unk) == 1 and not neg or len(neg) == 1 and not unk/call:nonneg.extend {lead}
a single neg or a single unk can join the rest

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/for:e in c_exp/if:len(bases) == 1/else/if:len(unk) == 1 and not neg or len(neg) == 1 and not unk/elif:neg/assign:israt {lead}
their negative signs cancel in groups of 2*q if we know
that e = p/q else we have to treat them as unknown

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/for:e in c_exp/if:len(bases) == 1/else/for:b in unk {lead}
these shouldn't be joined

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/for:e in c_exp/if:len(bases) == 1/else/assign:new_base {lead}
here is a new joined base

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/for:e in c_exp/if:len(bases) == 1/else/assign:new_base/arg:*(nonneg + neg) {post}
if there are positive parts they will just get separated
again unless some change is made

## powsimp._terms#if:e.is_Add {lead}
return the number of terms of this expression
when multiplied out -- assuming no joining of terms

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/assign:c_part {lead}
break out the powers from c_powers now

## powsimp#if:combine in ('exp', 'all')/elif:combine == 'base'/return {lead}
we're done

## _denest_pow {doc}

    Denest powers.

    This is a helper function for powdenest that performs the actual
    transformation.
    

## _denest_pow#if:b is S.Exp1 and e.is_Mul {lead}
denest exp with log terms in exponent

## _denest_pow#assign:polars, nonpolars {lead~1}
denest eq which is either pos**e or Pow**e or Mul**e or
Mul(b1**e1, b2**e2)

## _denest_pow#assign:polars, nonpolars {lead~2}
handle polar numbers specially

## _denest_pow#if:b.is_Integer/assign:logb {lead}
use log to see if there is a power here

## _denest_pow#if:not b.is_Mul or any(s.is_Atom for s in Mul.make_args(b)) {lead}
if b is not a Mul or any factor is an atom then there is nothing to do

## _denest_pow.nc_gcd {lead}
let log handle the case of the base of the argument being a Mul, e.g.
sqrt(x**(2*i)*y**(6*i)) -> x**i*y**(3**i) if x and y are positive; we
will take the log, expand it, and then factor out the common powers that
now appear as coefficient. We do this manually since terms_gcd pulls out
fractions, terms_gcd(x+x*y/2) -> x*(y + 2)/2 and we don't want the 1/2;
gcd won't pull out numerators from a fraction: gcd(3*x, 9*x/2) -> x but
we want 3*x. Neither work with noncommutatives.

## _denest_pow#if:isinstance(glogb, log) or not glogb.is_Mul {lead}
now put the log back together again

## _denest_pow#assign:add {lead}
the log(b) was a Mul so join any adds with logcombine
