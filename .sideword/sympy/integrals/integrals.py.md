---
style: plain
---

## Integral {doc}
Represents unevaluated integral.

## Integral.__new__#if:hasattr(function, '_eval_Integral') {lead}
This will help other classes define their own definitions
of behaviour with Integral.

## Integral._eval_is_zero#if:self.function.is_zero {lead}
This is a very naive and quick test, not intended to do the integral to
answer whether it is zero or not, e.g. Integral(sin(x), (x, 0, 2*pi))
is zero but this routine should return None for that case. But, like
Mul, there are trivial situations for which the integral will be
zero so we check for those.

## Integral._eval_is_zero#for:xab in self.limits/call:free.discard {lead}
take integration symbol out of free since it will be replaced
with the free symbols in the limits

## Integral._eval_is_zero#for:xab in self.limits/for:i in xab[1:] {lead}
add in the new symbols

## Integral.transform#if:isinstance(u, Expr)/else/if:not isinstance(uvar, Symbol)/raise:ValueError {lead}
This probably never evaluates to True

## Integral.transform._calc_limit_1 {doc}

            replace d with a, using subs if possible, otherwise limit
            where sign of b is considered
            

## Integral.transform._calc_limit {doc}

            replace d with a, using subs if possible, otherwise limit
            where sign of b is considered
            

## Integral.doit#if:self.is_zero {lead}
check for the trivial zero

## Integral.doit#import:sympy.concrete.summations {lead}
hacks to handle integrals of
nested summations

## Integral.doit#assign:function {lead}
now compute and check the function

## Integral.doit#if:isinstance(function, MatrixBase) {lead}
hacks to handle special cases

## Integral.doit#assign:reps {lead~1}
There is no trivial answer and special handling
is done so continue

## Integral.doit#assign:reps {lead~2}
first make sure any definite limits have integration
variables with matching assumptions

## Integral.doit#for:xab in self.limits~1/if:len(xab) != 3/continue {lead}
it makes sense to just make
all x real but in practice with the
current state of integration...this
doesn't work out well
x = xab[0]
if x not in reps and not x.is_real:
    reps[x] = Dummy(real=True)

## Integral.doit#if:reps/if:isinstance(did, tuple) {trail}
when separate=True

## Integral.doit#assign:undone_limits {lead}
continue with existing assumptions

## Integral.doit#assign:ulj {lead}
ulj = free symbols of any undone limits' upper and lower limits

## Integral.doit#for:xab in self.limits~2/if:len(xab) == 1 {lead}
compute uli, the free symbols in the
Upper and Lower limits of limit I

## Integral.doit#for:xab in self.limits~2/if:xab[0] in ulj or any(v[0] in uli for v in undone_limits) {lead}
this integral can be done as long as there is no blocking
limit that has been undone. An undone limit is blocking if
it contains an integration variable that is in this limit's
upper or lower free symbols or vice versa

## Integral.doit#for:xab in self.limits~2/if:function.has(Abs, sign) and ( (len(xab) < 3 and all(x.is_extended_real for x in xab)) or (len(xab) == 3 and all(x.is_extended_real and not x.is_infinite for x in xab[1:])))/assign:xr {lead}
some improper integrals are better off with Abs

## Integral.doit.try_meijerg {lead}
There are a number of tradeoffs in using the
Meijer G method. It can sometimes be a lot faster
than other methods, and sometimes slower. And
there are certain types of integrals for which it
is more likely to work than others. These
heuristics are incorporated in deciding what
integration methods to try, in what order. See the
integrate() docstring for details.

## Integral.doit.try_meijerg#if:len(xab) == 3 and meijerg is not False/if:res is not None/if:conds == 'piecewise'/return {lead}
if Piecewise modifies cond too
much it may not be recognized by
_condsimp pattern matching so just
turn off all evaluation

## Integral.doit#for:xab in self.limits~2/if:isinstance(function, Piecewise)/else/if:meijerg1 is False and meijerg is True {lead}
If the special meijerg code did not succeed in
finding a definite integral, then the code using
meijerint_indefinite will not either (it might
find an antiderivative, but the answer is likely
to be nonsensical). Thus if we are requested to
only use Meijer G-function methods, we give up at
this stage. Otherwise we just disable G-function
methods.

## Integral.doit#for:xab in self.limits~2/if:final and not isinstance(antideriv, Integral) and antideriv is not None {lead}
dotit may be iterated but floor terms making atan and acot
continous should only be added in the final round

## Integral.doit#for:xab in self.limits~2/if:final and not isinstance(antideriv, Integral) and antideriv is not None/for:atan_term in antideriv.atoms(atan)/for:tan_part in atan_arg.atoms(tan) {lead}
Checking `atan_arg` to be linear combination of `tan` or `cot`

## Integral.doit#for:xab in self.limits~2/if:final and not isinstance(antideriv, Integral) and antideriv is not None/for:atan_term in antideriv.atoms(atan)/for:tan_part in atan_arg.atoms(tan)/assign:coeff {lead}
The coefficient of `tan` should be constant

## Integral.doit#for:xab in self.limits~2/if:final and not isinstance(antideriv, Integral) and antideriv is not None/for:atan_term in antideriv.atoms(atan)/for:cot_part in atan_arg.atoms(cot)/assign:coeff {lead}
The coefficient of `cot` should be constant

## Integral.doit.eval_factored#assign:args {lead}
_eval_interval for integrals with
(constant) factors
a single indefinite integral is assumed

## Integral.doit#for:xab in self.limits~2/if:antideriv is None/else/if:len(xab) == 1/else/if:antideriv.is_Poly/else/try/except:NotImplementedError/call:undone_limits.append {lead}
This can happen if _eval_interval depends in a
complicated way on limits that cannot be computed

## Integral._eval_derivative#assign:f, limits {lead~1}
differentiate under the integral sign; we do not
check for regularity conditions (TODO), see issue 4215

## Integral._eval_derivative#assign:f, limits {lead~2}
get limits and the function

## Integral._eval_derivative#assign:limit {lead}
the order matters if variables of integration appear in the limits
so work our way in from the outside to the inside.

## Integral._eval_derivative#if:limits {trail}
f is the argument to an integral

## Integral._eval_derivative._do {lead}
assemble the pieces

## Integral._eval_derivative#if:len(limit) == 1 and sym == x/assign:arg {lead}
the dummy variable *is* also the real-world variable

## Integral._eval_derivative#if:len(limit) == 1 and sym == x/else/assign:u {lead}
the dummy variable might match sym but it's
only a dummy and the actual variable is determined
by the limits, so mask off the variable of integration
while differentiating

## Integral._eval_integral {doc}

        Calculate the anti-derivative to the function f(x).

        Explanation
        ===========

        The following algorithms are applied (roughly in this order):

        1. Simple heuristics (based on pattern matching and integral table):

           - most frequently used functions (e.g. polynomials, products of
             trig functions)

        2. Integration of rational functions:

           - A complete algorithm for integrating rational functions is
             implemented (the Lazard-Rioboo-Trager algorithm).  The algorithm
             also uses the partial fraction decomposition algorithm
             implemented in apart() as a preprocessor to make this process
             faster.  Note that the integral of a rational function is always
             elementary, but in general, it may include a RootSum.

        3. Full Risch algorithm:

           - The Risch algorithm is a complete decision
             procedure for integrating elementary functions, which means that
             given any elementary function, it will either compute an
             elementary antiderivative, or else prove that none exists.
             Currently, part of transcendental case is implemented, meaning
             elementary integrals containing exponentials, logarithms, and
             (soon!) trigonometric functions can be computed.  The algebraic
             case, e.g., functions containing roots, is much more difficult
             and is not implemented yet.

           - If the routine fails (because the integrand is not elementary, or
             because a case is not implemented yet), it continues on to the
             next algorithms below.  If the routine proves that the integrals
             is nonelementary, it still moves on to the algorithms below,
             because we might be able to find a closed-form solution in terms
             of special functions.  If risch=True, however, it will stop here.

        4. The Meijer G-Function algorithm:

           - This algorithm works by first rewriting the integrand in terms of
             very general Meijer G-Function (meijerg in SymPy), integrating
             it, and then rewriting the result back, if possible.  This
             algorithm is particularly powerful for definite integrals (which
             is actually part of a different method of Integral), since it can
             compute closed-form solutions of definite integrals even when no
             closed-form indefinite integral exists.  But it also is capable
             of computing many indefinite integrals as well.

           - Another advantage of this method is that it can use some results
             about the Meijer G-Function to give a result in terms of a
             Piecewise expression, which allows to express conditionally
             convergent integrals.

           - Setting meijerg=True will cause integrate() to use only this
             method.

        5. The "manual integration" algorithm:

           - This algorithm tries to mimic how a person would find an
             antiderivative by hand, for example by looking for a
             substitution or applying integration by parts. This algorithm
             does not handle as many integrands but can return results in a
             more familiar form.

           - Sometimes this algorithm can evaluate parts of an integral; in
             this case integrate() will try to evaluate the rest of the
             integrand using the other methods here.

           - Setting manual=True will cause integrate() to use only this
             method.

        6. The Heuristic Risch algorithm:

           - This is a heuristic version of the Risch algorithm, meaning that
             it is not deterministic.  This is tried as a last resort because
             it can be very slow.  It is still used because not enough of the
             full Risch algorithm is implemented, so that there are still some
             integrals that can only be computed using this method.  The goal
             is to implement enough of the Risch and Meijer G-function methods
             so that this can be deleted.

             Setting heurisch=True will cause integrate() to use only this
             method. Set heurisch=False to not use it.

        

## Integral._eval_integral#if:isinstance(f, Poly) and not (manual or meijerg or risch) {lead}
if it is a poly(x) then let the polynomial integrate itself (fast)

It is important to make this check first, otherwise the other code
will return a SymPy expression instead of a Polynomial.

see Polynomial for details.

## Integral._eval_integral#if:isinstance(f, Poly) and not (manual or meijerg or risch)/return {lead}
Note: this is deprecated, but the deprecation warning is already
issued in the Integral constructor.

## Integral._eval_integral#if:isinstance(f, Piecewise) {lead}
Piecewise antiderivatives need to call special integrate.

## Integral._eval_integral#if:not f.has(x) {lead}
let's cut it short if `f` does not depend on `x`; if
x is only a dummy, that will be handled below

## Integral._eval_integral#assign:poly {lead}
try to convert to poly(x) and then integrate if successful (fast)

## Integral._eval_integral#if:risch is not False/try/except:NotImplementedError/pass {post}
There was a nonelementary integral. Try integrating it.

## Integral._eval_integral#if:risch is not False/try/else/if:i/if:result == 0 {lead}
if no part of the NonElementaryIntegral is integrated by
the Risch algorithm, then use the original function to
integrate, instead of re-written one

## Integral._eval_integral#import:sympy.simplify.fu {lead~1}
since Integral(f=g1+g2+...) == Integral(g1) + Integral(g2) + ...
we are going to handle Add terms separately,
if `f` is not Add -- we only have one term

## Integral._eval_integral#import:sympy.simplify.fu {lead~2}
Note that in general, this is a bad idea, because Integral(g1) +
Integral(g2) might not be computable, even if Integral(g1 + g2) is.
For example, Integral(x**x + x**x*log(x)).  But many heuristics only
work term-wise.  So we compute this step last, after trying
risch_integrate.  We also try risch_integrate again in this loop,
because maybe the integral is a sum of an elementary part and a
nonelementary part (like erf(x) + exp(x)).  risch_integrate() is
quite fast, so this is acceptable.

## Integral._eval_integral#for:g in args/if:g is S.One and not meijerg {lead}
g(x) = const

## Integral._eval_integral#for:g in args/assign:order_term {lead}
g(x) = expr + O(x**n)

## Integral._eval_integral#for:g in args/if:order_term is not None/return {lead}
NOTE: if there is O(x**n) and we fail to integrate then
there is no point in trying other methods because they
will fail, too.

## Integral._eval_integral#for:g in args/if:g.is_Pow and not g.exp.has(x) and not meijerg {lead}
              c
g(x) = (a*x+b)

## Integral._eval_integral#for:g in args/if:g.is_rational_function(x) and not (manual or meijerg or risch) {lead}
       poly(x)
g(x) = -------
       poly(x)

## Integral._eval_integral#for:g in args/if:not (manual or meijerg or risch)/assign:h~1 {lead}
g(x) = Mul(trig)

## Integral._eval_integral#for:g in args/if:not (manual or meijerg or risch)/assign:h~2 {lead}
g(x) has at least a DiracDelta term

## Integral._eval_integral#for:g in args/if:not (manual or meijerg or risch)/assign:h~3 {lead}
g(x) has at least a Singularity Function term

## Integral._eval_integral#for:g in args/if:not (manual or meijerg or risch)/if:risch is not False {lead}
Try risch again.

## Integral._eval_integral#for:g in args/if:not (manual or meijerg or risch)/if:heurisch is not False {lead}
fall back to heurisch

## Integral._eval_integral#for:g in args/if:not (manual or meijerg or risch)/if:heurisch is not False/try/except:PolynomialError/assign:h {lead}
XXX: this exception means there is a bug in the
implementation of heuristic Risch integration
algorithm.

## Integral._eval_integral#for:g in args/if:meijerg is not False and h is None/try {lead}
rewrite using G functions

## Integral._eval_integral#for:g in args/if:h is None and manual is not False/try/if:result is not None and not isinstance(result, Integral)/if:result.has(Integral) and not manual/assign:new_eval_kwargs {lead}
Try to have other algorithms do the integrals
manualintegrate can't handle,
unless we were asked to use manual only.
Keep the rest of eval_kwargs in case another
method was set to False already

## Integral._eval_integral#for:g in args/if:h is None and manual is not False/try/except:(ValueError, PolynomialError)/pass {lead}
can't handle some SymPy expressions

## Integral._eval_integral#for:g in args/if:not h and len(args) == 1 {lead}
if we failed maybe it was because we had
a product that could have been expanded,
so let's try an expansion of the whole
thing before giving up; we don't try this
at the outset because there are things
that cannot be solved unless they are
NOT expanded e.g., x**x*(1+log(x)). There
should probably be a checker somewhere in this
routine to look for such cases and try to do
collection on the expressions if they are already
in an expanded form

## Integral._eval_integral#for:g in args/if:not h and len(args) == 1/if:f.is_Add/return {lead}
Note: risch will be identical on the expanded
expression, but maybe it will be able to pick out parts,
like x*(exp(x) + erf(x)).

## line_integrate#assign:Ft~1 {lead}
Calculate derivatives for line parameter functions
F(r) -> F(r(t)) and finally F(r(t)*r'(t))

## line_integrate#for:i, var in enumerate(vars)/assign:dldt {lead}
...arc length

## _#decorator:shape.register {lead}
\## Property function dispatching ###

## <module>#import:.deltafunctions {lead}
Delayed imports
