---
style: plain
---

## NC_Marker {lead}
internal marker to indicate:
  "there are still non-commutative objects -- don't forget to process them"

## _args_sortkey {lead}
Key for sorting commutative args in canonical order

## _mulsort#call:args.sort {lead}
in-place sorting of args

## Mul.could_extract_minus_sign#if:self == (-self)/return {trail}
e.g. zoo*x == -zoo*x

## Mul.flatten#if:len(seq) == 2/if:not a.is_zero and a.is_Rational/if:b.is_Add/if:r is not S.One {trail}
2-arg hack

## Mul.flatten#if:len(seq) == 2/if:not a.is_zero and a.is_Rational/if:b.is_Add/if:r is not S.One/assign:ar {lead}
leave the Mul as a Mul?

## Mul.flatten#assign:c_part~1 {lead}
apply associativity, separate commutative part of seq

## Mul.flatten#assign:c_part~1 {trail}
out: commutative factors

## Mul.flatten#assign:nc_part {trail}
out: non-commutative factors

## Mul.flatten#assign:coeff {trail}
standalone term

## Mul.flatten#assign:coeff {post}
e.g. 3 * ...

## Mul.flatten#assign:c_powers~1 {trail}
(base,exp)      n

## Mul.flatten#assign:c_powers~1 {post}
e.g. (x,n) for x

## Mul.flatten#assign:num_exp~1 {trail}
(num-base, exp)           y

## Mul.flatten#assign:num_exp~1 {post}
e.g.  (3, y)  for  ... * 3  * ...

## Mul.flatten#assign:neg1e {trail}
exponent on -1 extracted from Number-based Pow and I

## Mul.flatten#assign:pnum_rat {trail}
(num-base, Rat-exp)          1/2

## Mul.flatten#assign:pnum_rat {post}
e.g.  (3, 1/2)  for  ... * 3     * ...

## Mul.flatten#for:o in seq {lead}
--- PART 1 ---

"collect powers and coeff":

o coeff
o c_powers
o num_exp
o neg1e
o pnum_rat

NOTE: this is optimized for all-objects-are-commutative case

## Mul.flatten#for:o in seq/if:o.is_Order {lead}
O(x)

## Mul.flatten#for:o in seq/if:o.is_Mul {lead}
Mul([...])

## Mul.flatten#for:o in seq/if:o.is_Mul/if:o.is_commutative/call:seq.extend/arg:o.args {trail}
XXX zerocopy?

## Mul.flatten#for:o in seq/if:o.is_Mul/if:o.is_commutative/else/for:q in o.args {lead}
NCMul can have commutative parts as well

## Mul.flatten#for:o in seq/if:o.is_Mul/if:o.is_commutative/else/call:seq.append {lead}
append non-commutative marker, so we don't forget to
process scheduled non-commutative objects

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o.is_Number {lead}
3

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o.is_Number/if:o is S.NaN or coeff is S.ComplexInfinity and o.is_zero/return {lead}
we know for sure the result will be nan

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o.is_Number/if:o is S.NaN or coeff is S.ComplexInfinity and o.is_zero/elif:coeff.is_Number or isinstance(coeff, AccumBounds) {trail}
it could be zoo

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o.is_Number/if:o is S.NaN or coeff is S.ComplexInfinity and o.is_zero/elif:coeff.is_Number or isinstance(coeff, AccumBounds)/if:coeff is S.NaN/return {lead}
we know for sure the result will be nan

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o is S.ComplexInfinity/if:not coeff/return {lead}
0 * zoo = NaN

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o.is_commutative/assign:b, e {lead}
     e
o = b

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o.is_commutative/if:o.is_Pow {lead}
 y
3

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o.is_commutative/if:o.is_Pow/if:b.is_Number/if:e.is_Rational {lead}
get all the factors with numeric base so they can be
combined below, but don't combine negatives unless
the exponent is an integer

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o.is_commutative/if:o.is_Pow/if:b.is_Number/if:e.is_Rational/if:e.is_Integer/assign:coeff/arg:b {trail}
it is an unevaluated power

## Mul.flatten#for:o in seq/if:o.is_Mul/elif:o.is_commutative/if:o.is_Pow/if:b.is_Number/if:e.is_Rational/if:e.is_Integer/elif:e.is_negative {trail}
also a sign of an unevaluated power

## Mul.flatten#for:o in seq/if:o.is_Mul/else {lead}
NON-COMMUTATIVE
TODO: Make non-commutative exponents not combine automatically

## Mul.flatten#for:o in seq/if:o.is_Mul/else/while:nc_seq {lead}
process nc_seq (if any)

## Mul.flatten#for:o in seq/if:o.is_Mul/else/while:nc_seq/assign:o1 {lead}
                            b    c       b+c
try to combine last terms: a  * a   ->  a

## Mul.flatten#for:o in seq/if:o.is_Mul/else/while:nc_seq/if:b1 == b2 and (not new_exp.is_Add) {lead}
Only allow powers to combine if the new exponent is
not an Add. This allow things like a**2*b**3 == a**5
if a.is_commutative == False, but prohibits
a**x*a**y and x**a*x**b from combining (x,y commute).

## Mul.flatten#for:o in seq/if:o.is_Mul/else/while:nc_seq/if:b1 == b2 and (not new_exp.is_Add)/if:o12.is_commutative {lead}
now o12 could be a commutative object

## Mul.flatten._gather {lead~1}
We do want a combined exponent if it would not be an Add, such as
 y    2y     3y
x  * x   -> x
We determine if two exponents have the same term by using
as_coeff_Mul.

Unfortunately, this isn't smart enough to consider combining into
exponents that might already be adds, so things like:
 z - y    y
x      * x  will be left alone.  This is because checking every possible
combination can slow things down.

## Mul.flatten._gather {lead~2}
gather exponents of common bases...

## Mul.flatten._gather#assign:common_b {trail}
b:e

## Mul.flatten#assign:c_powers~2 {lead}
in c_powers

## Mul.flatten#assign:num_exp~2 {lead}
and in num_exp

## Mul.flatten#for:i in range(2) {lead~1}
--- PART 2 ---

o process collected powers  (x**0 -> 1; x**1 -> x; otherwise Pow)
o combine collected powers  (2**x * 3**x -> 6**x)
  with numeric base

## Mul.flatten#for:i in range(2) {lead~2}
................................
now we have:
- coeff:
- c_powers:    (b, e)
- num_exp:     (2, e)
- pnum_rat:    {(1/3, [1/3, 2/3, 1/4])}

## Mul.flatten#for:i in range(2) {lead~3}
 0             1
x  -> 1       x  -> x

## Mul.flatten#for:i in range(2) {lead~4}
this should only need to run twice; if it fails because
it needs to be run more times, perhaps this should be
changed to a "while True" loop -- the only reason it
isn't such now is to allow a less-than-perfect result to
be obtained rather than raising an error or entering an
infinite loop

## Mul.flatten#for:i in range(2)/for:b, e in c_powers/if:e.is_zero/if:(b.is_Add or b.is_Mul) and any(infty in b.args for infty in (S.ComplexInfinity, S.Infinity, S.NegativeInfinity)) {lead}
canceling out infinities yields NaN

## Mul.flatten#for:i in range(2)/for:b, e in c_powers/if:e is not S.One/if:p.is_Pow and not b.is_Pow {lead}
check to make sure that the base doesn't change
after exponentiation; to allow for unevaluated
Pow, we only do so if b is not already a Pow

## Mul.flatten#for:i in range(2)/if:changed and len({ b for b, e in new_c_powers}) != len(new_c_powers) {lead}
there might have been a change, but unless the base
matches some other base, there is nothing to do

## Mul.flatten#for:i in range(2)/if:changed and len({ b for b, e in new_c_powers}) != len(new_c_powers)/assign:c_part {lead}
start over again

## Mul.flatten#assign:inv_exp_dict {lead}
 x    x     x
2  * 3  -> 6

## Mul.flatten#assign:inv_exp_dict {trail}
exp:Mul(num-bases)     x    x

## Mul.flatten#assign:inv_exp_dict {post}
e.g.  x:6  for  ... * 2  * 3  * ...

## Mul.flatten#assign:comb_e {lead}
b, e -> e' = sum(e), b
{(1/5, [1/3]), (1/2, [1/12, 1/4]} -> {(1/3, [1/5, 1/2])}

## Mul.flatten#assign:num_rat {lead}
process them, reducing exponents to values less than 1
and updating coeff if necessary else adding them to
num_rat for further processing

## Mul.flatten#assign:pnew {lead}
extract gcd of bases in num_rat
2**(1/3)*6**(1/4) -> 2**(1/3+1/4)*3**(1/4)

## Mul.flatten#assign:i {trail}
steps through num_rat which may grow

## Mul.flatten#while:i < len(num_rat)/for:j in range(i + 1, len(num_rat))/if:g is not S.One/assign:e {lead}
4**r1*6**r2 -> 2**(r1+r2)  *  2**r1 *  3**r2
this might have a gcd with something else

## Mul.flatten#while:i < len(num_rat)/for:j in range(i + 1, len(num_rat))/if:g is not S.One/if:e.q == 1/else/if:e.p > e.q/assign:e_i, ep/arg:e.p {trail}
change e in place

## Mul.flatten#while:i < len(num_rat)/for:j in range(i + 1, len(num_rat))/if:g is not S.One/assign:num_rat[j] {lead}
update the jth item

## Mul.flatten#while:i < len(num_rat)/for:j in range(i + 1, len(num_rat))/if:g is not S.One/assign:bi {lead}
update bi that we are checking with

## Mul.flatten#while:i < len(num_rat)/if:bi is not S.One/if:obj.is_Number/else/for:obj in Mul.make_args(obj) {lead}
changes like sqrt(12) -> 2*sqrt(3)

## Mul.flatten#for:e, b in pnew.items() {lead}
combine bases of the new powers

## Mul.flatten#if:neg1e {lead}
handle -1 and I

## Mul.flatten#if:neg1e/assign:p, q {lead}
treat I as (-1)**(1/2) and compute -1's total exponent

## Mul.flatten#if:neg1e/assign:n, p {lead}
if the integer part is odd, extract -1

## Mul.flatten#if:neg1e/if:q == 2 {lead}
if it's a multiple of 1/2 extract I

## Mul.flatten#if:neg1e/if:q == 2/elif:p/assign:neg1e {lead}
see if there is any positive base this power of
-1 can join

## Mul.flatten#if:neg1e/if:q == 2/elif:p/for:e, b in pnew.items()/else/call:c_part.append {lead}
keep it separate; we've already evaluated it as
much as possible so evaluate=False

## Mul.flatten#call:c_part.extend~2 {lead}
add all the pnew powers

## Mul.flatten#if:coeff in (S.Infinity, S.NegativeInfinity) {lead}
oo, -oo

## Mul.flatten#if:coeff is S.ComplexInfinity {lead}
zoo

## Mul.flatten#if:coeff is S.ComplexInfinity/assign:c_part {lead}
zoo might be
  infinite_real + bounded_im
  bounded_real + infinite_im
  infinite_real + infinite_im
and non-zero real or imaginary will not change that status.

## Mul.flatten#if:coeff is S.ComplexInfinity/elif:coeff.is_zero {lead}
0

## Mul.flatten#if:coeff is S.ComplexInfinity/elif:coeff.is_zero/if:any(isinstance(c, MatrixExpr) for c in nc_part) {lead}
we know for sure the result will be 0 except the multiplicand
is infinity or a matrix

## Mul.flatten#assign:_new {lead}
check for straggling Numbers that were produced

## Mul.flatten#call:_mulsort {lead}
order commutative part canonically

## Mul.flatten#if:coeff is not S.One {lead}
current code expects coeff to be always in slot-0

## Mul.flatten#if:global_parameters.distribute and not nc_part and len(c_part) == 2 and c_part[0].is_Number and c_part[0].is_finite and c_part[1].is_Add {lead}
we are done

## Mul.flatten#if:global_parameters.distribute and not nc_part and len(c_part) == 2 and c_part[0].is_Number and c_part[0].is_finite and c_part[1].is_Add/assign:coeff {lead}
2*(1+a) -> 2 + 2 * a

## Mul._eval_power#assign:cargs, nc {lead}
don't break up NC terms: (A*B)**3 != A**3*B**3, it is A*B*A*B*A*B

## Mul._mpc_ {doc}

        Convert self to an mpmath mpc if possible
        

## Mul._mpc_#if:imag_unit is not S.ImaginaryUnit/raise:AttributeError {lead}
ValueError may seem more reasonable but since it's a @property,
we need to use AttributeError to keep from confusing things like
hasattr.

## Mul.as_coeff_Mul {doc}

        Efficiently extract the coefficient of a product.
        

## Mul.as_real_imag#for:a in self.args/if:i.is_zero/elif:a.is_commutative/for:i, x in enumerate(other) {lead}
search for complex conjugate pairs:

## Mul.as_real_imag#if:len(coeffi) % 2/assign:imco/arg:coeffi.pop(0)/arg:0 {post}
all other pairs make a real factor; they will be
put into reco below

## Mul._expandsums {doc}

        Helper function for _eval_expand_mul.

        sums must be a list of instances of Basic.
        

## Mul._expandsums#return/arg:added {trail}
it may have collapsed down to one term

## Mul._eval_expand_mul#assign:expr~1 {lead}
Handle things like 1/(x*(x + 1)), which are automatically converted
to 1/x*1/(x + 1)

## Mul._eval_expand_mul#for:factor in expr.args/if:factor.is_Add/else/if:factor.is_commutative/else/call:sums.append/arg:Basic(factor)/arg:factor {trail}
Wrapper

## Mul._eval_derivative#for:i in range(len(args))/if:d/call:terms.append {lead}
Note: reduce is used in step of Mul as Mul is unable to
handle subtypes and operation priority:

## Mul._eval_derivative_n_times#if:not isinstance(s, (AppliedUndef, Symbol))/return {lead}
other types of s may not be well behaved, e.g.
(cos(x)*sin(y)).diff([[x, y, z]])

## Mul._eval_derivative_n_times#if:isinstance(n, (int, Integer))/assign:terms {lead}
https://en.wikipedia.org/wiki/General_Leibniz_rule#More_than_two_factors

## Mul._eval_derivative_n_times#assign:e, l {lead}
better to use the multinomial?

## Mul._matches_simple#assign:coeff, terms {lead}
handle (w*3).matches('x*5') -> {w: x*5/3}

## Mul.matches#assign:c1, nc1 {lead}
Proceed only if both both expressions are non-commutative

## Mul.matches#assign:comm_mul_self {lead}
TODO: Should these be self.func?

## Mul.matches#if:not repl_dict and c1 != c2 {lead}
If the commutative arguments didn't match and aren't equal, then
then the expression as a whole doesn't match

## Mul.matches#assign:nc1 {lead}
Now match the non-commutative arguments, expanding powers to
multiplications

## Mul._matches_noncomm {doc}
Non-commutative multiplication matcher.

        `nodes` is a list of symbols within the matcher multiplication
        expression, while `targets` is a list of arguments in the
        multiplication expression being matched against.
        

## Mul._matches_noncomm#assign:agenda {lead}
List of possible future states to be considered

## Mul._matches_noncomm#assign:state {lead}
The current matching state, storing index in nodes and targets

## Mul._matches_noncomm#assign:wildcard_dict {lead}
Mapping between wildcard indices and the index ranges they match

## Mul._matches_new_states#if:target_ind >= len(targets) - 1 and node_ind < len(nodes) - 1 {lead}
Don't advance at all if we've exhausted the targets but not the nodes

## Mul._matches_new_states#if:node.is_Wild/if:match_attempt/assign:other_node_inds {lead}
If the same node has been matched before, don't return
anything if the current match is diverging from the previous
match

## Mul._matches_new_states#if:node.is_Wild/if:match_attempt/assign:new_state {lead}
A wildcard node can match more than one target, so only the
target index is advanced

## Mul._matches_new_states#if:node.is_Wild/if:match_attempt/if:node_ind < len(nodes) - 1 {lead}
Only move on to the next node if there is one

## Mul._matches_new_states#if:node.is_Wild/else/if:node_ind >= len(nodes) - 1 and target_ind < len(targets) - 1 {lead}
If we're not at a wildcard, then make sure we haven't exhausted
nodes but not targets, since in this case one node can only match
one target

## Mul._matches_match_wilds {doc}
Determine matches of a wildcard with sub-expression in `target`.

## Mul._matches_match_wilds#assign:mult {lead}
TODO: Should this be self.func?

## Mul._matches_get_other_nodes {doc}
Find other wildcards that may have already been matched.

## Mul._combine_inverse {doc}

        Returns lhs/rhs, but treats arguments like symbols, so things
        like oo/oo return 1 (instead of a nan) and ``I`` behaves like
        a symbol instead of sqrt(-1).
        

## Mul._combine_inverse.check#if:l.is_Float and r.is_comparable/return {lead}
if both objects are added to 0 they will share the same "normalization"
and are more likely to compare the same. Since Add(foo, 0) will not allow
the 0 to pass, we use __add__ directly.

## Mul._combine_inverse#if:any(i.is_Pow or i.is_Mul for i in (lhs, rhs))/assign:d {lead}
gruntz and limit wants a literal I to not combine
with a power of -1

## Mul.as_numer_denom#assign:numers, denoms {lead}
don't use _from_args to rebuild the numerators and denominators
as the order is not guaranteed to be the same once they have
been separated from each other

## Mul._eval_is_rational#if:r/elif:r is False/if:all(a.is_zero is False for a in self.args) {lead}
All args except one are rational

## Mul._eval_is_algebraic#if:r/elif:r is False/if:all(a.is_zero is False for a in self.args) {lead}
All args except one are algebraic

## Mul._eval_is_zero#for:a in self.args/if:z/if:infinite/return {trail}
0*oo is nan and nan.is_zero is None

## Mul._eval_is_zero#for:a in self.args/if:z/else/if:not a.is_finite/if:zero/return {trail}
0*oo is nan and nan.is_zero is None

## Mul._eval_is_zero#for:a in self.args/if:z/else/if:zero is False and z is None {trail}
trap None

## Mul._eval_is_integer {lead}
without involving odd/even checks this code would suffice:
_eval_is_integer = lambda self: _fuzzy_group(
   (a.is_integer for a in self.args), quick_exit=True)

## Mul._eval_is_integer#for:a in self.args/if:a.is_integer/elif:a.is_Pow/if:e.is_negative/elif:not hit/assert:not e.is_positive {lead}
int b and pos int e: a = b**e is integer

## Mul._eval_is_integer#for:a in self.args/if:a.is_integer/elif:a.is_Pow/if:e.is_negative/elif:not hit/assert:not e.is_zero {lead}
for rational self and e equal to zero: a = b**e is 1

## Mul._eval_is_integer#for:a in self.args/if:a.is_integer/elif:a.is_Pow/if:e.is_negative/elif:not hit/return {trail}
sign of e unknown -> self.is_integer unknown

## Mul._eval_is_integer#for:a in self.args/if:a.is_integer/elif:a.is_Pow/if:e.is_negative/else/return {lead}
x**2, 2**x, or x**y with x and y int-unknown -> unknonwn

## Mul._eval_is_integer#if:len(denominators) == 1/if:d.is_Integer and d.is_even/if:(Add(*[i.as_base_exp()[1] for i in numerators if i.is_even]) - trailing(d.p) ).is_nonnegative {lead}
if minimal power of 2 in num vs den is not
negative then we have an integer

## Mul._eval_is_integer#if:len(numerators) == 1/if:n.is_Integer and n.is_even/if:(Add(*[i.as_base_exp()[1] for i in denominators if i.is_even]) - trailing(n.p) ).is_positive {lead}
if minimal power of 2 in den vs num is positive
then we have have a non-integer

## Mul._eval_real_imag#for:t in self.args/if:(t.is_complex or t.is_infinite) is False and t.is_extended_real is False/elif:t.is_imaginary {trail}
I

## Mul._eval_real_imag#for:t in self.args/if:(t.is_complex or t.is_infinite) is False and t.is_extended_real is False/elif:t.is_extended_real {trail}
2

## Mul._eval_real_imag#for:t in self.args/if:(t.is_complex or t.is_infinite) is False and t.is_extended_real is False/elif:t.is_extended_real is False/if:t_not_re_im {lead}
symbolic or literal like `2 + I` or symbolic imaginary

## Mul._eval_real_imag#for:t in self.args/if:(t.is_complex or t.is_infinite) is False and t.is_extended_real is False/elif:t.is_extended_real is False/if:t_not_re_im/return {trail}
complex terms might cancel

## Mul._eval_real_imag#for:t in self.args/if:(t.is_complex or t.is_infinite) is False and t.is_extended_real is False/elif:t.is_imaginary is False {trail}
symbolic like `2` or `2 + I`

## Mul._eval_real_imag#for:t in self.args/if:(t.is_complex or t.is_infinite) is False and t.is_extended_real is False/elif:t.is_imaginary is False/if:t_not_re_im/return {trail}
complex terms might cancel

## Mul._eval_real_imag#if:t_not_re_im/if:t_not_re_im.is_extended_real is False/if:real {trail}
like 3

## Mul._eval_real_imag#if:t_not_re_im/if:t_not_re_im.is_extended_real is False/if:real/return {trail}
3*(smthng like 2 + I or i) is not real

## Mul._eval_real_imag#if:t_not_re_im/if:t_not_re_im.is_imaginary is False {trail}
symbolic 2 or 2 + I

## Mul._eval_real_imag#if:t_not_re_im/if:t_not_re_im.is_imaginary is False/if:not real {trail}
like I

## Mul._eval_real_imag#if:t_not_re_im/if:t_not_re_im.is_imaginary is False/if:not real/return {trail}
I*(smthng like 2 or 2 + I) is not real

## Mul._eval_real_imag#if:t_not_re_im/elif:zero is False/return {trail}
can't be trumped by 0

## Mul._eval_real_imag#if:t_not_re_im/elif:real/return {trail}
doesn't matter what zero is

## Mul._eval_is_extended_positive {doc}
Return True if self is positive, False if not, and None if it
        cannot be determined.

        Explanation
        ===========

        This algorithm is non-recursive and works by keeping track of the
        sign which changes when a negative or nonpositive is encountered.
        Whether a nonpositive or nonnegative is seen is also tracked since
        the presence of these makes it impossible to return True, but
        possible to return False if the end result is nonpositive. e.g.

            pos * neg * nonpositive -> pos or zero -> None is returned
            pos * neg * nonnegative -> neg or zero -> False is returned
        

## Mul._eval_pos_neg#for:t in self.args/if:t.is_extended_positive/elif:t.is_positive is False {lead}
FIXME: is_positive/is_negative is False doesn't take account of
Symbol('x', infinite=True, extended_real=True) which has
e.g. is_positive is False but has uncertain sign.

## Mul._eval_is_odd#if:d.is_Integer and d.is_even/if:(Add(*[i.as_base_exp()[1] for i in Mul.make_args(n) if i.is_even]) - trailing(d.p) ).is_positive {lead}
if minimal power of 2 in num vs den is
positive then we have an even number

## Mul._eval_is_even#if:n.is_Integer and n.is_even/import:sympy.ntheory.factor_ {lead}
if minimal power of 2 in den vs num is not
negative then this is not an integer and
can't be even

## Mul._eval_is_composite {doc}

        Here we count the number of arguments that have a minimum value
        greater than two.
        If there are more than one of such a symbol then the result is composite.
        Else, the result cannot be determined.
        

## Mul._eval_is_composite#assign:number_of_args {trail}
count of symbols with minimum value greater than one

## Mul._eval_subs#if:old.args[0].is_Number and old.args[0] < 0 {lead}
try keep replacement literal so -2*x doesn't replace 4*x

## Mul._eval_subs.base_exp#import:sympy.functions.elementary.exponential {lead}
if I and -1 are in a Mul, they get both end up with
a -1 base (see issue 6421); all we want here are the
true Pow or exp separated into base and exponent

## Mul._eval_subs.breakup {doc}
break up powers of eq when treated as a Mul:
                   b**(Rational*e) -> b**e, Rational
                commutatives come back as a dictionary {b**e: Rational}
                noncommutatives come back as a list [(b**e, Rational)]
            

## Mul._eval_subs.rejoin {doc}

            Put rational back with exponent; in general this is not ok, but
            since we took it from the exponent for analysis, it's ok to put
            it back.
            

## Mul._eval_subs.ndiv {doc}
if b divides a in an extractive way (like 1/4 divides 1/2
            but not vice versa, and 2/5 does not divide 1/3) then return
            the integer number of times it divides, else return 0.
            

## Mul._eval_subs#assign:rv {lead}
give Muls in the denominator a chance to be changed (see issue 5651)
rv will be the default return value

## Mul._eval_subs#assign:co_self {lead~1}
Now continue with regular substitution.

## Mul._eval_subs#assign:co_self {lead~2}
handle the leading coefficient and use it to decide if anything
should even be started; we always know where to find the Rational
so it's a quick test

## Mul._eval_subs#if:co_old.is_Rational and co_self.is_Rational/if:co_old != co_self {lead}
if coeffs are the same there will be no updating to do
below after breakup() step; so skip (and keep co_xmul=None)

## Mul._eval_subs#assign:(c, nc) {lead}
break self and old into factors

## Mul._eval_subs#if:co_xmul and co_xmul.is_Rational and abs(co_old) != 1 {lead}
update the coefficients if we had an extraction
e.g. if co_self were 2*(3/35*x)**2 and co_old = 3/5
then co_self in c is replaced by (3/5)**2 and co_residual
is 2*(1/7)**2

## Mul._eval_subs#assign:ok {lead}
do quick tests to see if we can't succeed

## Mul._eval_subs#if:len(old_nc) > len(nc)/assign:ok {lead}
more non-commutative terms

## Mul._eval_subs#if:len(old_nc) > len(nc)/elif:len(old_c) > len(c)/assign:ok {lead}
more commutative terms

## Mul._eval_subs#if:len(old_nc) > len(nc)/elif:{i[0] for i in old_nc}.difference({i[0] for i in nc})/assign:ok {lead}
unmatched non-commutative bases

## Mul._eval_subs#if:len(old_nc) > len(nc)/elif:set(old_c).difference(set(c))/assign:ok {lead}
unmatched commutative terms

## Mul._eval_subs#if:len(old_nc) > len(nc)/elif:any(sign(c[b]) != sign(old_c[b]) for b in old_c)/assign:ok {lead}
differences in sign

## Mul._eval_subs#if:not old_nc/else/assign:ncdid {trail}
number of nc replacements we did

## Mul._eval_subs#if:not old_nc/else/assign:take/arg:old_nc {trail}
how much to look at each time

## Mul._eval_subs#if:not old_nc/else/assign:limit {trail}
max number that we can take

## Mul._eval_subs#if:not old_nc/else/assign:failed {trail}
failed terms will need subs if other terms pass

## Mul._eval_subs#if:not old_nc/else/while:limit and i + take <= len(nc)/assign:rat {lead}
the bases must be equivalent in succession, and
the powers must be extractively compatible on the
first and last factor but equal in between.

## Mul._eval_subs#if:not old_nc/else/while:limit and i + take <= len(nc)/for:j in range(take)/else/if:ndo/if:take == 1/else/assign:l {lead}
the left residual

## Mul._eval_subs#if:not old_nc/else/while:limit and i + take <= len(nc)/for:j in range(take)/else/if:ndo/if:take == 1/else/assign:mid {lead}
eliminate all middle terms

## Mul._eval_subs#if:not old_nc/else/while:limit and i + take <= len(nc)/for:j in range(take)/else/if:ndo/if:take == 1/else/assign:ir {lead}
the right residual (which may be the same as the middle if take == 2)

## Mul._eval_subs#if:not old_nc/else/while:limit and i + take <= len(nc)/for:j in range(take)/else/if:ndo/if:take == 1/else/if:r[1]/else/assign:nc[i:i + take] {lead}
there was nothing left on the right

## Mul._eval_subs#if:not old_nc/else/while:limit and i + take <= len(nc)/if:not hit/call:failed.append {lead}
do the subs on this failing factor

## Mul._eval_subs#if:not old_nc/else/while:limit and i + take <= len(nc)/else/call:failed.extend {lead}
although we didn't fail, certain nc terms may have
failed so we rebuild them after attempting a partial
subs on them

## Mul._eval_subs#if:cdid is None {lead}
rebuild the expression

## Mul._eval_subs#for:b in c/if:b in old_c/assign:e {lead}
calculate the new exponent

## Mul._eval_subs#if:cdid and not ncdid/assign:margs {lead}
in case we are replacing commutative with non-commutative,
we want the new term to come at the front just like the
rest of this routine

## Mul._eval_nseries#try/for:t, m in ords/if:ns is not None/if:ns < n1 {trail}
less than expected

## Mul._eval_nseries#try/for:t, m in ords/if:ns is not None/if:ns < n1/assign:n {trail}
reduce n

## Mul.as_content_primitive#return {lead}
don't use self._from_args here to reconstruct args
since there may be identical args now that should be combined
e.g. (2+2*x)*(3+3*x) should be (6, (1 + x)**2) not (6, (1+x)*(1+x))
