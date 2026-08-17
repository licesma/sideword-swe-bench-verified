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

    SymPy's derivatives for some trig functions (like cot) aren't in a form
    that works well with finding substitutions; this replaces the
    derivatives for those particular forms with something that works better.

    

## find_substitutions {lead}
Method based on that on SIN, described in "Symbolic Integration: The
Stormy Decade"

## find_substitutions.test_subterm#if:symbol not in substituted.free_symbols~1/return {lead}
replaced everything already

## rewriter {doc}
Strategy that rewrites an integrand.

## proxy_rewriter {doc}
Strategy that rewrites an integrand based on some other criteria.

## multiplexer {doc}
Apply the rule that matches the condition, else None

## alternatives {doc}
Strategy that makes an AlternativeRule out of multiple possible results.

## inverse_trig_rule#assign:possibilities~1 {lead}
list of (rule, base_exp, a, sign_a, b, sign_b, condition)

## mul_rule#assign:coeff, f {lead}
Constant times function case

## _parts_rule.pull_out_algebraic {lead}
LIATE rule:
log, inverse trig, algebraic, trigonometric, exponential

## _parts_rule#if:isinstance(integrand, (sympy.log, sympy.atan, sympy.asin, sympy.acos)) {lead}
we can integrate log(x) and atan(x) by setting dv = 1

## _parts_rule#for:index, rule in enumerate(liate_rules)/if:result/if:symbol not in u.free_symbols and not u.has(dummy) {lead}
Don't pick u to be a constant if possible

## _parts_rule#for:index, rule in enumerate(liate_rules)/if:result/for:rule in liate_rules[index + 1:]/if:r and sympy.simplify(r[0].subs(dummy, 1)) == sympy.simplify(dv) {lead}
make sure dv is amenable to integration

## trig_rule#if:isinstance(integrand, sympy.sin) or isinstance(integrand, sympy.cos)/if:not isinstance(arg, sympy.Symbol)/return {trail}
perhaps a substitution can deal with it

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
lambda integrand, symbol: isinstance(integrand, sympy.Mul),

## _integral_cache {lead}
Cache is used to break cyclic integrals

## integral_steps#if:cachekey in _integral_cache/if:_integral_cache[cachekey] is None/return {lead}
cyclic integral! null_safe will eliminate that path

## eval_derivativerule#if:len(integrand.args) == 2 {lead}
isinstance(integrand, Derivative) should be True

## eval_heaviside#return {lead}
If we are integrating over x and the integrand has the form
      Heaviside(m*x+b)*g(x) == Heaviside(harg)*g(symbol)
then there needs to be continuity at -b/m == ibnd,
so we subtract the appropriate term.
