---
style: plain
---

## <module> {doc}
Integration method that emulates by-hand techniques.

This module also provides functionality to get the steps used to evaluate a
particular integral, in the ``integral_steps`` function. This will return
nested namedtuples representing the integration rules used. The
``manualintegrate`` function computes the integral using those steps given
an integrand; given the steps, ``_manualintegrate`` will evaluate them.

The integrator can be extended with new heuristics and evaluation
techniques. To do so, write a function that accepts an ``IntegralInfo``
object and returns either a namedtuple representing a rule or
``None``. Then, write another function that accepts the namedtuple's fields
and returns the antiderivative, and decorate it with
``@evaluates(namedtuple_type)``.  If the new technique requires a new
match, add the key and call to the antiderivative function to integral_steps.
To enable simple substitutions, add the match to find_substitutions.



## Rule.__eq__ {lead}
GOTCHA: namedtuple class name not considered!

## manual_diff {doc}
Derivative of f in form expected by find_substitutions

    SymPy's derivatives for some trig functions (like cot) are not in a form
    that works well with finding substitutions; this replaces the
    derivatives for those particular forms with something that works better.

    

## manual_subs {doc}

    A wrapper for `expr.subs(*args)` with additional logic for substitution
    of invertible functions.
    

## manual_subs#for:old, new in sequence/if:isinstance(old, log)/assign:x0 {lead}
If log(x) = y, then exp(a*log(x)) = exp(a*y)
that is, x**a = exp(a*y). Replace nontrivial powers of x
before subs turns them into `exp(y)**a`, but
do not replace x itself yet, to avoid `log(exp(y))`.

## inverse_trig_functions {lead}
Method based on that on SIN, described in "Symbolic Integration: The
Stormy Decade"

## find_substitutions.test_subterm#if:integrand.is_rational_function(symbol) and substituted.is_rational_function(u_var) {lead}
avoid increasing the degree of a rational function

## rewriter {doc}
Strategy that rewrites an integrand.

## proxy_rewriter {doc}
Strategy that rewrites an integrand based on some other criteria.

## multiplexer {doc}
Apply the rule that matches the condition, else None

## alternatives {doc}
Strategy that makes an AlternativeRule out of multiple possible results.

## special_function_rule#if:not _special_function_patterns/assign:linear_pattern {lead}
patterns consist of a SymPy class, a wildcard expr, an optional
condition coded as a lambda (when Wild properties are not enough),
followed by an applicable rule

## inverse_trig_rule {doc}

    Set degenerate=False on recursive call where coefficient of quadratic term
    is assumed non-zero.
    

## inverse_trig_rule.make_inverse_trig#assign:rewritten {trail}
a>0, c>0

## inverse_trig_rule#if:simplify(2*exp + 1) == 0/assign:h, k/item:-b/(2*c) {trail}
rewrite base to k + c*(symbol-h)**2

## inverse_trig_rule#if:simplify(2*exp + 1) == 0/if:k.is_real and c.is_real/assign:possibilities {lead}
list of ((rule, base_exp, a, sign_a, b, sign_b), condition)

## inverse_trig_rule#if:simplify(2*exp + 1) == 0/if:k.is_real and c.is_real/for:args, cond in ( ((ArcsinRule, k, 1, -c, -1, h), And(k > 0, c < 0)), ((ArcsinhRule, k, 1, c, 1, h), And(k > 0, c > 0)), ) {lead~1}
don't apply ArccoshRule to x**2-1

## inverse_trig_rule#if:simplify(2*exp + 1) == 0/if:k.is_real and c.is_real/for:args, cond in ( ((ArcsinRule, k, 1, -c, -1, h), And(k > 0, c < 0)), ((ArcsinhRule, k, 1, c, 1, h), And(k > 0, c > 0)), ) {lead~2}
1-x**2

## inverse_trig_rule#if:simplify(2*exp + 1) == 0/if:k.is_real and c.is_real/for:args, cond in ( ((ArcsinRule, k, 1, -c, -1, h), And(k > 0, c < 0)), ((ArcsinhRule, k, 1, c, 1, h), And(k > 0, c > 0)), ) {lead~3}
1+x**2

## inverse_trig_rule#if:simplify(2*exp + 1) == 0/if:k.is_real and c.is_real/if:possibilities/if:not k.is_positive {trail}
conditions are not thorough, need fall back rule

## mul_rule#assign:coeff, f {lead}
Constant times function case

## _parts_rule.pull_out_algebraic {lead}
LIATE rule:
log, inverse trig, algebraic, trigonometric, exponential

## _parts_rule.pull_out_algebraic#assign:algebraic {lead}
iterating over Piecewise args would not work here

## _parts_rule#if:isinstance(integrand, (log, *inverse_trig_functions)) {lead}
we can integrate log(x) and atan(x) by setting dv = 1

## _parts_rule#for:index, rule in enumerate(liate_rules)/if:result/if:symbol not in u.free_symbols and not u.has(dummy) {lead}
Don't pick u to be a constant if possible

## _parts_rule#for:index, rule in enumerate(liate_rules)/if:result/if:rule == pull_out_algebraic and not u.is_polynomial(symbol) {lead}
Don't pick a non-polynomial algebraic to be differentiated

## _parts_rule#for:index, rule in enumerate(liate_rules)/if:result/if:isinstance(u, log) {lead}
Don't trade one logarithm for another

## _parts_rule#for:index, rule in enumerate(liate_rules)/if:result/if:rule == pull_out_algebraic {lead}
Can integrate a polynomial times OrthogonalPolynomial

## _parts_rule#for:index, rule in enumerate(liate_rules)/if:result/assign:accept {lead}
make sure dv is amenable to integration

## _parts_rule#for:index, rule in enumerate(liate_rules)/if:result/if:index < 2 {trail}
log and inverse trig are usually worth trying

## parts_rule#if:result/if:isinstance(u, (sin, cos, exp, sinh, cosh)) {lead}
Set a limit on the number of times u can be used

## parts_rule#if:result/for:_ in range(4) {lead}
Try cyclic integration by parts a few times

## parts_rule#if:result/for:_ in range(4)/assign:next_constant, next_integrand {lead}
_parts_rule is sensitive to constants, factor it out

## trig_rule#if:isinstance(integrand, (sin, cos))/if:not isinstance(arg, Symbol)/return {trail}
perhaps a substitution can deal with it

## sqrt_linear_rule {doc}

    Substitute common (a+b*x)**(1/n)
    

## sqrt_linear_rule#for:pow_ in integrand.find(Pow) {trail}
collect all (a+b*x)**(p/q)

## sqrt_linear_rule#for:pow_ in integrand.find(Pow)/if:exp_.is_Integer or x not in base.free_symbols {trail}
skip 1/x and sqrt(2)

## sqrt_linear_rule#for:pow_ in integrand.find(Pow)/if:not exp_.is_Rational {trail}
exclude x**pi

## sqrt_linear_rule#for:pow_ in integrand.find(Pow)/if:not match {trail}
skip non-linear

## sqrt_linear_rule#for:pow_ in integrand.find(Pow)/if:not match/continue {trail}
for sqrt(x+sqrt(x)), although base is non-linear, we can still substitute sqrt(x)

## sqrt_linear_rule#for:pow_ in integrand.find(Pow)/if:a0*b1 != a1*b0 or not (b0/b1).is_nonnegative {trail}
cannot transform sqrt(x) to sqrt(x+1) or sqrt(-x)

## sqrt_linear_rule#for:pow_ in integrand.find(Pow)/if:b0 == 0 or (b0/b1 > 1) is S.true {trail}
choose the latter of sqrt(2*x) and sqrt(x) as representative

## sqrt_linear_rule#if:b0 == 0 {trail}
no such pattern found

## sqrt_linear_rule#if:not contains_dont_know(substep)/if:generic_cond is not S.true {trail}
possible degenerate case

## sqrt_quadratic_rule.sqrt_quadratic_denom_rule#if:deg <= 1/assign:e, d {lead}
integrand == (d+e*x)/sqrt(a+b*x+c*x**2)

## sqrt_quadratic_rule.sqrt_quadratic_denom_rule#if:deg <= 1/assign:A {lead}
rewrite numerator to A*(2*c*x+b) + B

## sqrt_quadratic_rule#if:n > 0 {trail}
rewrite poly * sqrt(s)**(2*k-1) to poly*s**k / sqrt(s)

## sqrt_quadratic_rule#if:n > 0/else/return {trail}
todo: handle n < -1 case

## trig_substitution_rule#for:expr in matches/if:a_positive and b_positive/assign:x_func {lead}
a**2 + b*x**2. Assume sec(theta) > 0, -pi/2 < theta < pi/2

## trig_substitution_rule#for:expr in matches/if:a_positive and b_positive/assign:restriction {lead}
Do not restrict the domain: tan(theta) takes on any real
value on the interval -pi/2 < theta < pi/2 so x takes on
any value

## trig_substitution_rule#for:expr in matches/if:a_positive and b_positive/elif:a_positive and b_negative/assign:constant {lead}
a**2 - b*x**2. Assume cos(theta) > 0, -pi/2 < theta < pi/2

## trig_substitution_rule#for:expr in matches/if:a_positive and b_positive/elif:a_negative and b_positive/assign:constant {lead}
b*x**2 - a**2. Assume sin(theta) > 0, 0 < theta < pi

## trig_substitution_rule#for:expr in matches/if:x_func/assign:substitutions {lead}
Manually simplify sqrt(trig(theta)**2) to trig(theta)
Valid due to assumed domain restriction

## heaviside_rule#if:match and 0 != match[g]/assign:v_step {lead}
f = Heaviside(m*x + b)*g

## cancel_rule#arg:lambda integrand, symbol: True {lead}
lambda integrand, symbol: integrand.is_algebraic_expr(),
lambda integrand, symbol: isinstance(integrand, Mul),

## trig_expand_rule#arg:lambda integrand, symbol: ( len({a.args[0] for a in integrand.atoms(TrigonometricFunction)}) > 1) {lead}
If there are trig functions with different arguments, expand them

## _integral_cache {lead}
Cache is used to break cyclic integrals.
Need to use the same dummy variable in cached expressions for them to match.
Also record "u" of integration by parts, to avoid infinite repetition.

## integral_steps#if:cachekey in _integral_cache/if:_integral_cache[cachekey] is None/return {lead}
Stop this attempt, because it leads around in a loop

## integral_steps#if:cachekey in _integral_cache/if:_integral_cache[cachekey] is None/else/return {lead}
TODO: This is for future development, as currently
_integral_cache gets no values other than None

## eval_u#if:u_func.is_Pow and u_func.exp == -1/assign:result {lead}
avoid needless -log(1/x) from substitution

## eval_sqrt_quadratic_denom#assign:result_coeffs {lead}
Integrate poly/sqrt(a+b*x+c*x**2) using recursion.
coeffs are coefficients of the polynomial.
Let I_n = x**n/sqrt(a+b*x+c*x**2), then
I_n = A * x**(n-1)*sqrt(a+b*x+c*x**2) - B * I_{n-1} - C * I_{n-2}
where A = 1/(n*c), B = (2*n-1)*b/(2*n*c), C = (n-1)*a/(n*c)
See https://github.com/sympy/sympy/pull/23608 for proof.

## eval_derivativerule#assign:variable_count {lead}
isinstance(integrand, Derivative) should be True

## eval_heaviside#return {lead}
If we are integrating over x and the integrand has the form
      Heaviside(m*x+b)*g(x) == Heaviside(harg)*g(symbol)
then there needs to be continuity at -b/m == ibnd,
so we subtract the appropriate term.

## manualintegrate#call:_parts_u_cache.clear {lead}
Clear the cache of u-parts

## manualintegrate#if:isinstance(result, Piecewise) and len(result.args) == 2 {lead}
If we got Piecewise with two parts, put generic first
