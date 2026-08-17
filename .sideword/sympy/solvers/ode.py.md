---
style: plain
---

## <module> {doc}

This module contains :py:meth:`~sympy.solvers.ode.dsolve` and different helper
functions that it uses.

:py:meth:`~sympy.solvers.ode.dsolve` solves ordinary differential equations.
See the docstring on the various functions for their uses.  Note that partial
differential equations support is in ``pde.py``.  Note that hint functions
have docstrings describing their various methods, but they are intended for
internal use.  Use ``dsolve(ode, func, hint=hint)`` to solve an ODE using a
specific hint.  See also the docstring on
:py:meth:`~sympy.solvers.ode.dsolve`.

**Functions in this module**

    These are the user functions in this module:

    - :py:meth:`~sympy.solvers.ode.dsolve` - Solves ODEs.
    - :py:meth:`~sympy.solvers.ode.classify_ode` - Classifies ODEs into
      possible hints for :py:meth:`~sympy.solvers.ode.dsolve`.
    - :py:meth:`~sympy.solvers.ode.checkodesol` - Checks if an equation is the
      solution to an ODE.
    - :py:meth:`~sympy.solvers.ode.homogeneous_order` - Returns the
      homogeneous order of an expression.
    - :py:meth:`~sympy.solvers.ode.infinitesimals` - Returns the infinitesimals
      of the Lie group of point transformations of an ODE, such that it is
      invariant.
    - :py:meth:`~sympy.solvers.ode_checkinfsol` - Checks if the given infinitesimals
      are the actual infinitesimals of a first order ODE.

    These are the non-solver helper functions that are for internal use.  The
    user should use the various options to
    :py:meth:`~sympy.solvers.ode.dsolve` to obtain the functionality provided
    by these functions:

    - :py:meth:`~sympy.solvers.ode.odesimp` - Does all forms of ODE
      simplification.
    - :py:meth:`~sympy.solvers.ode.ode_sol_simplicity` - A key function for
      comparing solutions by simplicity.
    - :py:meth:`~sympy.solvers.ode.constantsimp` - Simplifies arbitrary
      constants.
    - :py:meth:`~sympy.solvers.ode.constant_renumber` - Renumber arbitrary
      constants.
    - :py:meth:`~sympy.solvers.ode._handle_Integral` - Evaluate unevaluated
      Integrals.

    See also the docstrings of these functions.

**Currently implemented solver methods**

The following methods are implemented for solving ordinary differential
equations.  See the docstrings of the various hint functions for more
information on each (run ``help(ode)``):

  - 1st order separable differential equations.
  - 1st order differential equations whose coefficients or `dx` and `dy` are
    functions homogeneous of the same order.
  - 1st order exact differential equations.
  - 1st order linear differential equations.
  - 1st order Bernoulli differential equations.
  - Power series solutions for first order differential equations.
  - Lie Group method of solving first order differential equations.
  - 2nd order Liouville differential equations.
  - Power series solutions for second order differential equations
    at ordinary and regular singular points.
  - `n`\th order differential equation that can be solved with algebraic
    rearrangement and integration.
  - `n`\th order linear homogeneous differential equation with constant
    coefficients.
  - `n`\th order linear inhomogeneous differential equation with constant
    coefficients using the method of undetermined coefficients.
  - `n`\th order linear inhomogeneous differential equation with constant
    coefficients using the method of variation of parameters.

**Philosophy behind this module**

This module is designed to make it easy to add new ODE solving methods without
having to mess with the solving code for other methods.  The idea is that
there is a :py:meth:`~sympy.solvers.ode.classify_ode` function, which takes in
an ODE and tells you what hints, if any, will solve the ODE.  It does this
without attempting to solve the ODE, so it is fast.  Each solving method is a
hint, and it has its own function, named ``ode_<hint>``.  That function takes
in the ODE and any match expression gathered by
:py:meth:`~sympy.solvers.ode.classify_ode` and returns a solved result.  If
this result has any integrals in it, the hint function will return an
unevaluated :py:class:`~sympy.integrals.Integral` class.
:py:meth:`~sympy.solvers.ode.dsolve`, which is the user wrapper function
around all of this, will then call :py:meth:`~sympy.solvers.ode.odesimp` on
the result, which, among other things, will attempt to solve the equation for
the dependent variable (the function we are solving for), simplify the
arbitrary constants in the expression, and evaluate any integrals, if the hint
allows it.

**How to add new solution methods**

If you have an ODE that you want :py:meth:`~sympy.solvers.ode.dsolve` to be
able to solve, try to avoid adding special case code here.  Instead, try
finding a general method that will solve your ODE, as well as others.  This
way, the :py:mod:`~sympy.solvers.ode` module will become more robust, and
unhindered by special case hacks.  WolphramAlpha and Maple's
DETools[odeadvisor] function are two resources you can use to classify a
specific ODE.  It is also better for a method to work with an `n`\th order ODE
instead of only with specific orders, if possible.

To add a new method, there are a few things that you need to do.  First, you
need a hint name for your method.  Try to name your hint so that it is
unambiguous with all other methods, including ones that may not be implemented
yet.  If your method uses integrals, also include a ``hint_Integral`` hint.
If there is more than one way to solve ODEs with your method, include a hint
for each one, as well as a ``<hint>_best`` hint.  Your ``ode_<hint>_best()``
function should choose the best using min with ``ode_sol_simplicity`` as the
key argument.  See
:py:meth:`~sympy.solvers.ode.ode_1st_homogeneous_coeff_best`, for example.
The function that uses your method will be called ``ode_<hint>()``, so the
hint must only use characters that are allowed in a Python function name
(alphanumeric characters and the underscore '``_``' character).  Include a
function for every hint, except for ``_Integral`` hints
(:py:meth:`~sympy.solvers.ode.dsolve` takes care of those automatically).
Hint names should be all lowercase, unless a word is commonly capitalized
(such as Integral or Bernoulli).  If you have a hint that you do not want to
run with ``all_Integral`` that doesn't have an ``_Integral`` counterpart (such
as a best hint that would defeat the purpose of ``all_Integral``), you will
need to remove it manually in the :py:meth:`~sympy.solvers.ode.dsolve` code.
See also the :py:meth:`~sympy.solvers.ode.classify_ode` docstring for
guidelines on writing a hint name.

Determine *in general* how the solutions returned by your method compare with
other methods that can potentially solve the same ODEs.  Then, put your hints
in the :py:data:`~sympy.solvers.ode.allhints` tuple in the order that they
should be called.  The ordering of this tuple determines which hints are
default.  Note that exceptions are ok, because it is easy for the user to
choose individual hints with :py:meth:`~sympy.solvers.ode.dsolve`.  In
general, ``_Integral`` variants should go at the end of the list, and
``_best`` variants should go before the various hints they apply to.  For
example, the ``undetermined_coefficients`` hint comes before the
``variation_of_parameters`` hint because, even though variation of parameters
is more general than undetermined coefficients, undetermined coefficients
generally returns cleaner results for the ODEs that it can solve than
variation of parameters does, and it does not require integration, so it is
much faster.

Next, you need to have a match expression or a function that matches the type
of the ODE, which you should put in :py:meth:`~sympy.solvers.ode.classify_ode`
(if the match function is more than just a few lines, like
:py:meth:`~sympy.solvers.ode._undetermined_coefficients_match`, it should go
outside of :py:meth:`~sympy.solvers.ode.classify_ode`).  It should match the
ODE without solving for it as much as possible, so that
:py:meth:`~sympy.solvers.ode.classify_ode` remains fast and is not hindered by
bugs in solving code.  Be sure to consider corner cases.  For example, if your
solution method involves dividing by something, make sure you exclude the case
where that division will be 0.

In most cases, the matching of the ODE will also give you the various parts
that you need to solve it.  You should put that in a dictionary (``.match()``
will do this for you), and add that as ``matching_hints['hint'] = matchdict``
in the relevant part of :py:meth:`~sympy.solvers.ode.classify_ode`.
:py:meth:`~sympy.solvers.ode.classify_ode` will then send this to
:py:meth:`~sympy.solvers.ode.dsolve`, which will send it to your function as
the ``match`` argument.  Your function should be named ``ode_<hint>(eq, func,
order, match)`.  If you need to send more information, put it in the ``match``
dictionary.  For example, if you had to substitute in a dummy variable in
:py:meth:`~sympy.solvers.ode.classify_ode` to match the ODE, you will need to
pass it to your function using the `match` dict to access it.  You can access
the independent variable using ``func.args[0]``, and the dependent variable
(the function you are trying to solve for) as ``func.func``.  If, while trying
to solve the ODE, you find that you cannot, raise ``NotImplementedError``.
:py:meth:`~sympy.solvers.ode.dsolve` will catch this error with the ``all``
meta-hint, rather than causing the whole routine to fail.

Add a docstring to your function that describes the method employed.  Like
with anything else in SymPy, you will need to add a doctest to the docstring,
in addition to real tests in ``test_ode.py``.  Try to maintain consistency
with the other hint functions' docstrings.  Add your method to the list at the
top of this docstring.  Also, add your method to ``ode.rst`` in the
``docs/src`` directory, so that the Sphinx docs will pull its docstring into
the main SymPy documentation.  Be sure to make the Sphinx documentation by
running ``make html`` from within the doc directory to verify that the
docstring formats correctly.

If your solution method involves integrating, use :py:meth:`Integral()
<sympy.integrals.integrals.Integral>` instead of
:py:meth:`~sympy.core.expr.Expr.integrate`.  This allows the user to bypass
hard/slow integration by using the ``_Integral`` variant of your hint.  In
most cases, calling :py:meth:`sympy.core.basic.Basic.doit` will integrate your
solution.  If this is not the case, you will need to write special code in
:py:meth:`~sympy.solvers.ode._handle_Integral`.  Arbitrary constants should be
symbols named ``C1``, ``C2``, and so on.  All solution methods should return
an equality instance.  If you need an arbitrary number of arbitrary constants,
you can use ``constants = numbered_symbols(prefix='C', cls=Symbol, start=1)``.
If it is possible to solve for the dependent function in a general way, do so.
Otherwise, do as best as you can, but do not call solve in your
``ode_<hint>()`` function.  :py:meth:`~sympy.solvers.ode.odesimp` will attempt
to solve the solution for you, so you do not need to do that.  Lastly, if your
ODE has a common simplification that can be applied to your solutions, you can
add a special case in :py:meth:`~sympy.solvers.ode.odesimp` for it.  For
example, solutions returned from the ``1st_homogeneous_coeff`` hints often
have many :py:meth:`~sympy.functions.log` terms, so
:py:meth:`~sympy.solvers.ode.odesimp` calls
:py:meth:`~sympy.simplify.simplify.logcombine` on them (it also helps to write
the arbitrary constant as ``log(C1)`` instead of ``C1`` in this case).  Also
consider common ways that you can rearrange your solution to have
:py:meth:`~sympy.solvers.ode.constantsimp` take better advantage of it.  It is
better to put simplification in :py:meth:`~sympy.solvers.ode.odesimp` than in
your method, because it can then be turned off with the simplify flag in
:py:meth:`~sympy.solvers.ode.dsolve`.  If you have any extraneous
simplification in your function, be sure to only run it using ``if
match.get('simplify', True):``, especially if it can be slow or if it can
reduce the domain of the solution.

Finally, as with every contribution to SymPy, your method will need to be
tested.  Add a test for each method in ``test_ode.py``.  Follow the
conventions there, i.e., test the solver using ``dsolve(eq, f(x),
hint=your_hint)``, and also test the solution using
:py:meth:`~sympy.solvers.ode.checkodesol` (you can put these in a separate
tests and skip/XFAIL if it runs too slow/doesn't work).  Be sure to call your
hint specifically in :py:meth:`~sympy.solvers.ode.dsolve`, that way the test
won't be broken simply by the introduction of another matching hint.  If your
method works for higher order (>1) ODEs, you will need to run ``sol =
constant_renumber(sol, 'C', 1, order)`` for each solution, where ``order`` is
the order of the ODE.  This is because ``constant_renumber`` renumbers the
arbitrary constants by printing order, which is platform dependent.  Try to
test every corner case of your solver, including a range of orders if it is a
`n`\th order solver, but if your solver is slow, such as if it involves hard
integration, try to keep the test run time down.

Feel free to refactor existing hints to avoid duplicating code or creating
inconsistencies.  If you can show that your method exactly duplicates an
existing method, including in the simplicity and speed of obtaining the
solutions, then you can remove the old, less general method.  The existing
code is tested extensively in ``test_ode.py``, so if anything is broken, one
of those tests will surely fail.



## allhints {lead}
: This is a list of hints in the order that they should be preferred by
: :py:meth:`~sympy.solvers.ode.classify_ode`. In general, hints earlier in the
: list should produce simpler solutions than those later in the list (for
: ODEs that fit both).  For now, the order of this list is based on empirical
: observations by the developers of SymPy.
:
: The hint used by :py:meth:`~sympy.solvers.ode.dsolve` for a specific ODE
: can be overridden (see the docstring).
:
: In general, ``_Integral`` hints are grouped at the end of the list, unless
: there is a method that returns an unevaluable integral most of the time
: (which go near the end of the list anyway).  ``default``, ``all``,
: ``best``, and ``all_Integral`` meta-hints should not be included in this
: list, but ``_best`` and ``_Integral`` hints should be included.

## get_numbered_constants {doc}

    Returns a list of constants that do not occur
    in eq already.
    

## iter_numbered_constants {doc}

    Returns an iterator of constants that do not occur
    in eq already.
    

## dsolve#if:iterable(eq)/for:i in range(len(eq)) {lead}
keep highest order term coefficient positive

## dsolve#if:iterable(eq)/else/assign:given_hint {trail}
hint given by the user

## dsolve#if:iterable(eq)/else/assign:hints {lead}
See the docstring of _desolve for more details.

## dsolve#if:iterable(eq)/else/if:all_/else/assign:hint {lead}
The key 'hint' stores the hint needed to be solved for.

## _helper_simplify {doc}

    Helper function of dsolve that calls the respective
    :py:mod:`~sympy.solvers.ode` functions to solve for the ordinary
    differential equations. This minimizes the computation in calling
    :py:meth:`~sympy.solvers.deutils._desolve` multiple times.
    

## _helper_simplify#if:simplify/assign:sols {lead}
odesimp() will attempt to integrate, if necessary, apply constantsimp(),
attempt to solve for func, and apply any other hint specific
simplifications

## _helper_simplify#if:simplify/else/assign:match['simplify'] {lead}
We still want to integrate (you can disable it separately with the hint)

## _helper_simplify#if:simplify/else/assign:match['simplify'] {trail}
Some hints can take advantage of this option

## solve_ics#assign:x {lead}
Assume ics are of the form f(x0): value or Subs(diff(f(x), x, n), (x,
x0)): value (currently checked by classify_ode). To solve, replace x
with x0, f(x0) with value, then solve for constants. For f^(n)(x0),
differentiate the solution n times, so that f^(n)(x) appears.

## solve_ics#for:funcarg, value in ics.items()/if:isinstance(funcarg, AppliedUndef)/elif:isinstance(funcarg, (Subs, Derivative))/if:isinstance(funcarg, Subs)~1/assign:funcarg {lead}
Make sure it stays a subs. Otherwise subs below will produce
a different looking term.

## solve_ics#for:funcarg, value in ics.items()/for:sol in S/if:sol.has(matching_func)/if:not isinstance(sol2, BooleanAtom) or not subs_sols {lead}
This check is necessary because of issue #15724

## solve_ics#try {lead}
TODO: Use solveset here

## solve_ics#if:not solved_constants {lead}
XXX: We can't differentiate between the solution not existing because of
invalid initial conditions, and not existing because solve is not smart
enough. If we could use solveset, this might be improvable, but for now,
we use NotImplementedError in this case.

## classify_ode#assign:matching_hints {lead}
hint:matchdict or hint:(tuple of matchdicts)
Also will contain "default":<default hint> and "order":order items.

## classify_ode#assign:r3/key:xi {trail}
Used for the lie_group hint

## classify_ode#assign:boundary {trail}
Used to extract initial conditions

## classify_ode#if:ics is not None {lead}
Preprocessing to get the initial conditions out

## classify_ode#if:ics is not None/for:funcarg in ics/if:isinstance(funcarg, (Subs, Derivative)) {lead}
Separating derivatives

## classify_ode#if:ics is not None/for:funcarg in ics/if:isinstance(funcarg, (Subs, Derivative))/if:isinstance(funcarg, Subs) {lead}
f(x).diff(x).subs(x, 0) is a Subs, but f(x).diff(x).subs(x,
y) is a Derivative

## classify_ode#if:ics is not None/for:funcarg in ics/if:isinstance(funcarg, (Subs, Derivative))/if:isinstance(funcarg, Subs)/elif:isinstance(funcarg, Derivative)/assign:old {lead}
No information on this. Just assume it was x

## classify_ode#if:ics is not None/for:funcarg in ics/if:isinstance(funcarg, (Subs, Derivative))/elif:isinstance(funcarg, AppliedUndef) {lead}
Separating functions

## classify_ode#assign:reduced_eq {lead}
Precondition to try remove f(x) from highest order derivative

## classify_ode#if:order == 1/if:eq.is_Add {lead}
\# Linear case: a(x)*y'+b(x)*y+c(x) == 0

## classify_ode#if:order == 1/if:not r[a].has(f) and not r[b].has(f) and ( r[a]*df + r[b]*f(x) + r[c]).expand() - reduced_eq == 0 {lead}
double check f[a] since the preconditioning may have failed

## classify_ode#if:order == 1/assign:r~2 {lead}
\# Bernoulli case: a(x)*y'+b(x)*y+c(x)*y**n == 0

## classify_ode#if:order == 1/if:r and r[c] != 0 and r[n] != 1 {trail}
See issue 4676

## classify_ode#if:order == 1/assign:r~3 {lead}
\# Riccati special n == -2 case: a2*y'+b2*y**2+c2*y/x+d2/x**2 == 0

## classify_ode#if:order == 1/assign:r~4 {lead}
NON-REDUCED FORM OF EQUATION matches

## classify_ode#if:order == 1/if:r~1/assign:point {lead}
FIRST ORDER POWER SERIES WHICH NEEDS INITIAL CONDITIONS
TODO: Hint first order series should match only if d/e is analytic.
For now, only d/e and (d/e).diff(arg) is checked for existence at
at a given point.
This is currently done internally in ode_1st_power_series.

## classify_ode#if:order == 1/if:r~1/try {lead}
\# Exact Differential Equation: P(x, y) + Q(x, y)*y' = 0 where
dP/dy == dQ/dx

## classify_ode#if:order == 1/if:r~1/try/if:r[d] != 0/assign:numerator/arg:r[d].diff(y) - r[e].diff(x) {post}
The following few conditions try to convert a non-exact
differential equation into an exact one.
References : Differential equations with applications
and historical notes - George E. Simmons

## classify_ode#if:order == 1/if:r~1/try/if:r[d] != 0/if:numerator/assign:factor {lead}
If (dP/dy - dQ/dx) / Q = f(x)
then exp(integral(f(x))*equation becomes exact

## classify_ode#if:order == 1/if:r~1/try/if:r[d] != 0/if:numerator/if:len(variables) == 1 and x == variables.pop()/else/assign:factor {lead}
If (dP/dy - dQ/dx) / -P = f(y)
then exp(integral(f(y))*equation becomes exact

## classify_ode#if:order == 1/if:r~1/try/except:NotImplementedError/pass {lead}
Differentiating the coefficients might fail because of things
like f(2*x).diff(x).  See issue 4624 and issue 4719.

## classify_ode#if:order == 1/assign:matching_hints["lie_group"] {lead}
Any first order ODE can be ideally solved by the Lie Group
method

## classify_ode#if:order == 1/assign:r~5 {lead}
This match is used for several cases below; we now collect on
f(x) so the matching works.

## classify_ode#if:order == 1/if:r~2/assign:num, den {lead}
Using r[d] and r[e] without any modification for hints
linear-coefficients and separable-reduced.

## classify_ode#if:order == 1/if:r~2/assign:num, den/item:r[d] {trail}
ODE = d/e + df

## classify_ode#if:order == 1/if:r~2/assign:r[d]~2 {lead}
\# Separable Case: y' == P(y)*Q(x)

## classify_ode#if:order == 1/if:r~2/assign:m1 {lead}
m1[coeff]*m1[x]*m1[y] + m2[coeff]*m2[x]*m2[y]*y'

## classify_ode#if:order == 1/if:r~2/assign:ordera {lead}
\# First order equation with homogeneous coefficients:
dy/dx == F(y/x) or dy/dx == F(x/y)

## classify_ode#if:order == 1/if:r~2/if:ordera is not None/if:ordera == orderb/assign:u1 {lead}
u1=y/x and u2=x/y

## classify_ode#if:order == 1/if:r~2/assign:F {lead}
\# Linear coefficients of the form
y'+ F((a*x + b*y + c)/(a'*x + b'y + c')) = 0
that can be reduced to homogeneous form.

## classify_ode#if:order == 1/if:r~2/if:params/assign:dummy_eq~1 {lead}
Dummy substitution for df and f(x).

## classify_ode#if:order == 1/if:r~2/if:params/assign:r2 {lead}
get the re-cast values for e and d

## classify_ode#if:order == 1/if:r~2/if:params/if:r2/if:orderd is not None/if:orderd == ordere/assign:r2[d] {lead}
Match arguments are passed in such a way that it
is coherent with the already existing homogeneous
functions.

## classify_ode#if:order == 1/if:r~2/assign:factor {lead}
\# Equation of the form y' + (y/x)*H(x^n*y) = 0
that can be reduced to separable form

## classify_ode#if:order == 1/if:r~2/assign:u {lead}
Try representing factor in terms of x^n*y
where n is lowest power of x in factor;
first remove terms like sqrt(2)*3 from factor.atoms(Mul)

## classify_ode#if:order == 1/assign:r~6 {lead}
\# Almost-linear equation of the form f(x)*g(y)*y' + k(x)*l(y) + m(x) = 0

## classify_ode#if:order == 1/if:r~3/if:r2[d].is_Add/assign:no_f, r2[d] {lead}
Separate the terms having f(x) to r[d] and
remaining to r[c]

## classify_ode#if:order == 1/elif:order == 2/assign:s {lead}
Liouville ODE in the form
f(x).diff(x, 2) + g(f(x))*(f(x).diff(x))**2 + h(x)*f(x).diff(x)
See Goldstein and Braun, "Advanced Methods for the Solution of
Differential Equations", pg. 98

## classify_ode#if:order == 1/elif:order == 2/assign:deq {lead}
Homogeneous second order differential equation of the form
a3*f(x).diff(x, 2) + b3*f(x).diff(x) + c3, where
for simplicity, a3, b3 and c3 are assumed to be polynomials.
It has a definite power series solution at point x0 if, b3/a3 and c3/a3
are analytic at x0.

## classify_ode#if:order == 1/elif:order == 2/if:r and r[a3] != 0/if:all([r[key].is_polynomial() for key in r])/assign:p/arg:r[b3]/r[a3] {trail}
Used below

## classify_ode#if:order == 1/elif:order == 2/if:r and r[a3] != 0/if:all([r[key].is_polynomial() for key in r])/assign:q/arg:r[c3]/r[a3] {trail}
Used below

## classify_ode#if:order == 1/elif:order == 2/if:r and r[a3] != 0/if:all([r[key].is_polynomial() for key in r])/if:not ordinary {lead}
Checking if the differential equation has a regular singular point
at x0. It has a regular singular point at x0, if (b3/a3)*(x - x0)
and (c3/a3)*((x - x0)**2) are analytic at x0.

## classify_ode#if:order > 0/assign:r~1 {lead}
Any ODE that can be solved with a substitution and
repeated integration e.g.:
`d^2/dx^2(y) + x*d/dx(y) = constant
f'(x) must be finite for this to work

## classify_ode#if:order > 0/assign:r~2 {lead}
Any ODE that can be solved with a combination of algebra and
integrals e.g.:
d^3/dx^3(x y) = F(x)

## classify_ode#if:order > 0/assign:r~3 {lead}
nth order linear ODE
a_n(x)y^(n) + ... + a_1(x)y' + a_0(x)y = F(x) = b

## classify_ode#if:order > 0/if:r and not any(r[i].has(x) for i in r if i >= 0) {lead}
Constant coefficient case (a_i is constant for all i)

## classify_ode#if:order > 0/if:r and not any(r[i].has(x) for i in r if i >= 0)/if:r[-1] {lead}
Inhomogeneous case: F(x) is not identically 0

## classify_ode#if:order > 0/if:r and not any(r[i].has(x) for i in r if i >= 0)/if:r[-1]/else {lead}
Homogeneous case: F(x) is identically 0

## classify_ode._test_term {lead}
nth order Euler equation a_n*x**n*y^(n) + ... + a_1*x*y' + a_0*y = F(x)
In case of Homogeneous euler equation F(x) = 0

## classify_ode._test_term {doc}

            Linear Euler ODEs have the form  K*x**order*diff(y(x),x,order) = F(x),
            where K is independent of x and y(x), order>= 0.
            So we need to check that for each term, coeff == K*x**order from
            some K.  We have a few cases, since coeff may have several
            different types.
            

## classify_ode#if:order > 0/assign:r_rescaled {lead}
Find coefficient for higest derivative, multiply coefficients to
bring the equation into Euler form if possible

## classify_ode#assign:retlist {lead}
Order keys based on allhints.

## classify_ode#if:dict/assign:matching_hints["default"] {lead}
Dictionaries are ordered arbitrarily, so make note of which
hint would come first for dsolve().  Use an ordered dict in Py 3.

## classify_sysode._sympify {lead}
Sympify equations and convert iterables of equations into
a list of equations

## classify_sysode#assign:order {lead}
find all the functions if not given

## classify_sysode#assign:matching_hints["order"] {lead}
find the order of all equation in system of odes

## classify_sysode.linearity_check {lead}
find coefficients of terms f(t), diff(f(t),t) and higher derivatives
and similarly for other functions g(t), diff(g(t),t) in all equations.
Here j denotes the equation number, funcs[l] denotes the function about
which we are talking about and k denotes the order of function funcs[l]
whose coefficient we are calculating.

## check_linear_2eq_order1#assign:r['a1'] {lead}
for equations Eq(a1*diff(x(t),t), b1*x(t) + c1*y(t) + d1)
and Eq(a2*diff(y(t),t), b2*x(t) + c2*y(t) + d2)

## check_linear_2eq_order1#if:not (forcing[0].has(t) or forcing[1].has(t))/assign:r['d1'] {lead}
We can handle homogeneous case and simple constant forcings

## check_linear_2eq_order1#if:not (forcing[0].has(t) or forcing[1].has(t))/else/return {lead}
Issue #9244: nonhomogeneous linear systems are not supported

## check_linear_2eq_order1#assign:p {lead}
Conditions to check for type 6 whose equations are Eq(diff(x(t),t), f(t)*x(t) + g(t)*y(t)) and
Eq(diff(y(t),t), a*[f(t) + a*h(t)]x(t) + a*[g(t) - h(t)]*y(t))

## check_linear_2eq_order1#for:n, i in enumerate([p1, p2]) {post}
End of condition for type 6

## check_linear_2eq_order1#if:r['d1']!=0 or r['d2']!=0/if:not r['d1'].has(t) and not r['d2'].has(t)/if:all(not r[k].has(t) for k in 'a1 a2 b1 b2 c1 c2'.split())/return {lead}
Equations for type 2 are Eq(a1*diff(x(t),t),b1*x(t)+c1*y(t)+d1) and Eq(a2*diff(y(t),t),b2*x(t)+c2*y(t)+d2)

## check_linear_2eq_order1#if:r['d1']!=0 or r['d2']!=0/if:not r['d1'].has(t) and not r['d2'].has(t)/else/return {post}
Equations for type 1 are Eq(a1*diff(x(t),t),b1*x(t)+c1*y(t)) and Eq(a2*diff(y(t),t),b2*x(t)+c2*y(t))

## check_linear_2eq_order1#if:r['d1']!=0 or r['d2']!=0/else/if:all(not r[k].has(t) for k in 'a1 a2 b1 b2 c1 c2'.split())/else/if:(r['b1'] == r['c2']) and (r['c1'] == r['b2'])/return {lead}
Equation for type 3 are Eq(diff(x(t),t), f(t)*x(t) + g(t)*y(t)) and Eq(diff(y(t),t), g(t)*x(t) + f(t)*y(t))

## check_linear_2eq_order1#if:r['d1']!=0 or r['d2']!=0/else/if:all(not r[k].has(t) for k in 'a1 a2 b1 b2 c1 c2'.split())/else/if:(r['b1'] == r['c2']) and (r['c1'] == r['b2'])/elif:(r['b1'] == r['c2']) and (r['c1'] == -r['b2']) or (r['b1'] == -r['c2']) and (r['c1'] == r['b2'])/return {lead}
Equation for type 4 are Eq(diff(x(t),t), f(t)*x(t) + g(t)*y(t)) and Eq(diff(y(t),t), -g(t)*x(t) + f(t)*y(t))

## check_linear_2eq_order1#if:r['d1']!=0 or r['d2']!=0/else/if:all(not r[k].has(t) for k in 'a1 a2 b1 b2 c1 c2'.split())/else/if:(r['b1'] == r['c2']) and (r['c1'] == r['b2'])/elif:(not cancel(r['b2']/r['c1']).has(t) and not cancel((r['c2']-r['b1'])/r['c1']).has(t)) or (not cancel(r['b1']/r['c2']).has(t) and not cancel((r['c1']-r['b2'])/r['c2']).has(t))/return {lead}
Equations for type 5 are Eq(diff(x(t),t), f(t)*x(t) + g(t)*y(t)) and Eq(diff(y(t),t), a*g(t)*x(t) + [f(t) + b*g(t)]*y(t)

## check_linear_2eq_order1#if:r['d1']!=0 or r['d2']!=0/else/if:all(not r[k].has(t) for k in 'a1 a2 b1 b2 c1 c2'.split())/else/if:(r['b1'] == r['c2']) and (r['c1'] == r['b2'])/else/return {lead}
Equations for type 7 are Eq(diff(x(t),t), f(t)*x(t) + g(t)*y(t)) and Eq(diff(y(t),t), h(t)*x(t) + p(t)*y(t))

## check_linear_3eq_order1#if:forcing[0].has(t) or forcing[1].has(t) or forcing[2].has(t)/return {lead}
We can handle homogeneous case and simple constant forcings.
Issue #9244: nonhomogeneous linear systems are not supported

## check_nonlinear_2eq_order1#if:R1 and R2 {lead}
phi = (r1[f].subs(x(t),u).subs(y(t),v))/num

## odesimp#assign:eq~1 {lead}
First, integrate if the hint allows it.

## odesimp#assign:eq~2 {lead}
Second, clean up the arbitrary constants.
Right now, nth linear hints can put as many as 2*order constants in an
expression.  If that number grows with another hint, the third argument
here should be raised accordingly, or constantsimp() rewritten to handle
an arbitrary number of constants.

## odesimp#if:eq.rhs == func and not eq.lhs.has(func) {lead~1}
Lastly, now that we have cleaned up the expression, try solving for func.
When CRootOf is implemented in solve(), we will want to return a CRootOf
every time instead of an Equality.

## odesimp#if:eq.rhs == func and not eq.lhs.has(func) {lead~2}
Get the f(x) on the left if possible.

## odesimp#if:eq.lhs == func and not eq.rhs.has(func) {lead}
make sure we are working with lists of solutions in simplified form.

## odesimp#if:eq.lhs == func and not eq.rhs.has(func)/assign:eq {lead}
The solution is already solved

## odesimp#if:eq.lhs == func and not eq.rhs.has(func)/if:hint.startswith("nth_linear_constant_coeff") {lead}
special simplification of the rhs

## odesimp#if:eq.lhs == func and not eq.rhs.has(func)/if:hint.startswith("nth_linear_constant_coeff")/global:collectterms {lead}
Collect terms to make the solution look nice.
This is also necessary for constantsimp to remove unnecessary
terms from the particular solution from variation of parameters

Collect is not behaving reliably here.  The results for
some linear constant-coefficient equations with repeated
roots do not properly simplify all constants sometimes.
'collectterms' gives different orders sometimes, and results
differ in collect based on that order.  The
sort-reverse trick fixes things, but may fail in the
future. In addition, collect is splitting exponentials with
rational powers for no reason.  We have to do a match
to fix this using Wilds.

## odesimp#if:eq.lhs == func and not eq.rhs.has(func)/if:hint.startswith("nth_linear_constant_coeff")/assign:sol~3 {lead}
Collect is splitting exponentials with rational powers for
no reason.  We call powsimp to fix.

## odesimp#if:eq.lhs == func and not eq.rhs.has(func)/else/try {lead}
The solution is not solved, so try to solve it

## odesimp#if:eq.lhs == func and not eq.rhs.has(func)/else/try/else/assign:eq {lead}
XXX: the rest of odesimp() expects each ``t`` to be in a
specific normal form: rational expression with numerator
expanded, but with combined exponential functions (at
least in this setup all tests pass).

## odesimp#if:eq.lhs == func and not eq.rhs.has(func)/else/if:hint.startswith("1st_homogeneous_coeff") {lead}
special simplification of the lhs.

## odesimp#for:i, eqi in enumerate(eq) {lead}
We cleaned up the constants before solving to help the solve engine with
a simpler expression, but the solved expression could have introduced
things like -C1, so rerun constantsimp() one last time before returning.

## odesimp#if:len(eq) == 1 {lead}
If there is only 1 solution, return it;
otherwise return the list of solutions.

## checkodesol#while:s/if:testnum == 0/assign:ode_diff {lead}
First pass, try substituting a solved solution directly into the
ODE. This has the highest chance of succeeding.

## checkodesol#while:s/if:testnum == 0/if:ss/assign:s {lead}
with the new numer_denom in power.py, if we do a simple
expansion then testnum == 0 verifies all solutions.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 1/assign:s {lead}
Second pass. If we cannot substitute f, try seeing if the nth
derivative is equal, this will only work for odes that are exact,
by definition.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 1/assign:testnum {lead}
s2 = simplify(
    diff(sol.lhs, x, order) - diff(sol.rhs, x, order) - \
    ode.lhs + ode.rhs)

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:sol.lhs == func and not sol.rhs.has(func) {lead}
Third pass. Try solving for df/dx and substituting that into the
ODE. Thanks to Chris Smith for suggesting this method.  Many of
the comments below are his, too.
The method:
- Take each of 1..n derivatives of the solution.
- Solve each nth derivative for d^(n)f/dx^(n)
  (the differential of that order)
- Back substitute into the ODE in decreasing order
  (i.e., n, n-1, ...)
- Check the result for zero equivalence

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/for:i in range(1, order + 1)/if:i == 1 {lead}
Differentiation is a linear operator, so there should always
be 1 solution. Nonetheless, we test just to make sure.
We only need to solve once.  After that, we automatically
have the solution to the differential in the order we want.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/for:i in range(1, order + 1)/if:i == 1/else/assign:diffsols[i] {lead}
This is what the solution says df/dx should be.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2 {lead}
Make sure the above didn't fail.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/assign:lhs, rhs {lead}
Substitute it into ODE to check for self consistency.

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/for:i in range(order, -1, -1)/if:i == 0 and 0 not in diffsols/break {lead}
We can only substitute f(x) if the solution was
solved for f(x).

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/assign:num~1 {lead}
No sense in overworking simplify -- just prove that the
numerator goes to zero

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/assign:_func {lead}
since solutions are obtained using force=True we test
using the same level of assumptions
\# replace function with dummy so assumptions will work

## checkodesol#while:s/if:testnum == 0/elif:testnum == 2/if:testnum > 2/else/assign:num, reps {lead}
\# posify the expression

## checkodesol#if:not s/elif:s is True {trail}
The code above never was able to change s

## ode_sol_simplicity#if:iterable(sol) {lead~1}
TODO: if two solutions are solved for f(x), we still want to be
able to get the simpler of the two

## ode_sol_simplicity#if:iterable(sol) {lead~2}
See the docstring for the coercion rules.  We check easier (faster)
things here first, to save time.

## ode_sol_simplicity#if:iterable(sol)/for:i in sol {lead}
See if there are Integrals

## ode_sol_simplicity#if:sol.lhs == func and not sol.rhs.has(func) or sol.rhs == func and not sol.lhs.has(func) {lead~1}
Next, try to solve for func.  This code will change slightly when CRootOf
is implemented in solve().  Probably a CRootOf solution should fall
somewhere between a normal solution and an unsolvable expression.

## ode_sol_simplicity#if:sol.lhs == func and not sol.rhs.has(func) or sol.rhs == func and not sol.lhs.has(func) {lead~2}
First, see if they are already solved

## ode_sol_simplicity#if:trysolving {lead}
We are not so lucky, try solving manually

## ode_sol_simplicity#return {lead~1}
Finally, a naive computation based on the length of the string version
of the expression.  This may favor combined fractions because they
will not have duplicate denominators, and may slightly favor expressions
with fewer additions and subtractions, as those are separated by spaces
by the printer.

## ode_sol_simplicity#return {lead~2}
Additional ideas for simplicity heuristics are welcome, like maybe
checking if a equation has a larger domain, or if constantsimp has
introduced arbitrary constants numbered higher than the order of a
given ODE that sol is a solution of.

## __remove_linear_redundancies#if:isinstance(expr, Equality)/if:lhs.func in (Add, Symbol) and rhs.func in (Add, Symbol)/assign:lhs {lead}
this calculation can be simplified

## constantsimp#assign:Cs {lead}
This function works recursively.  The idea is that, for Mul,
Add, Pow, and Function, if the class has a constant in it, then
we can simplify it, which we do by recursing down and
simplifying up.  Otherwise, we can skip that part of the
expression.

## constantsimp#try {lead}
try to perform common sub-expression elimination of constant terms

## constantsimp._conditional_term_factoring#if:new_expr.is_Mul {lead}
we do not want to factor exponentials, so handle this separately

## constantsimp#if:orig_expr != expr {lead}
call recursively if more simplification is possible

## constant_renumber#if:variables is not None {lead}
Symbols in solution but not ODE are constants

## constant_renumber#if:variables is not None/else {lead}
Any Cn is a constant...

## constant_renumber#if:newconstants is None {lead}
Find new constants checking that they aren't alread in the ODE

## constant_renumber#assign:C_1 {lead}
make a mapping to send all constantsymbols to S.One and use
that to make sure that term ordering is not dependent on
the indexed value of C

## constant_renumber._constant_renumber {doc}

        We need to have an internal recursive function so that
        newstartnumber maintains its values throughout recursive calls.

        

## constant_renumber._constant_renumber#global:newstartnumber {lead}
FIXME: Use nonlocal here when support for Py2 is dropped:

## constant_renumber._constant_renumber#if:type(expr) not in (Mul, Add, Pow) and not expr.is_Function and not expr.has(*constantsymbols)/return {lead}
Base case, as above.  Hope there aren't constants inside
of some other class, because they won't be renumbered.

## constant_renumber#assign:constants_found~2 {lead}
Don't renumber symbols present in the ODE.

## constant_renumber#assign:expr~2 {lead}
Renumbering happens here

## _handle_Integral {doc}

    Converts a solution with Integrals in it into an actual solution.

    For most hints, this simply runs ``expr.doit()``.

    

## ode_1st_exact {lead}
FIXME: replace the general solution in the docstring with
dsolve(equation, hint='1st_exact_Integral').  You will need to be able
to have assumptions on P and Q that dP/dy = dQ/dx.

## ode_1st_exact#assign:r {trail}
d+e*diff(f(x),x)

## ode_1st_exact#global:y {trail}
This is the only way to pass dummy y to _handle_Integral

## ode_1st_exact#assign:sol {lead}
Refer Joel Moses, "Symbolic Integration - The Stormy Decade",
Communications of the ACM, Volume 14, Number 8, August 1971, pp. 558
which gives the method to solve an exact differential equation.

## ode_1st_homogeneous_coeff_best#assign:sol1 {lead}
There are two substitutions that solve the equation, u1=y/x and u2=x/y
They produce different integrals, so try them both and see which
one is easier.

## ode_1st_homogeneous_coeff_best#if:simplify/assign:sol1 {lead}
why is odesimp called here?  Should it be at the usual spot?

## ode_1st_homogeneous_coeff_subs_dep_div_indep#assign:u1/arg:'u1' {trail}
u1 == f(x)/x

## ode_1st_homogeneous_coeff_subs_dep_div_indep#assign:r {trail}
d+e*diff(f(x),x)

## ode_1st_homogeneous_coeff_subs_indep_div_dep#assign:u2/arg:'u2' {trail}
u2 == x/f(x)

## ode_1st_homogeneous_coeff_subs_indep_div_dep#assign:r {trail}
d+e*diff(f(x),x)

## ode_1st_homogeneous_coeff_subs_indep_div_dep#assign:xarg/arg:'xarg' {trail}
If xarg present take xarg, else zero

## ode_1st_homogeneous_coeff_subs_indep_div_dep#assign:yarg/arg:'yarg' {trail}
If yarg present take yarg, else zero

## homogeneous_order {lead}
XXX: Should this function maybe go somewhere else?

## homogeneous_order#if:eq.has(Order, Derivative) {lead}
The following are not supported

## homogeneous_order#if:eq.is_Number or eq.is_NumberSymbol or eq.is_number {lead}
These are all constants

## homogeneous_order#assign:dum {lead}
Replace all functions with dummy variables

## homogeneous_order#if:isinstance(eq, Function) {lead}
assuming order of a nested function can only be equal to zero

## homogeneous_order#assign:t {lead}
make the replacement of x with x*t and see if t can be factored out

## homogeneous_order#assign:t/arg:'t' {trail}
It is sufficient that t > 0

## homogeneous_order#if:eqs is S.One/return {trail}
there was no term with only t

## ode_1st_linear#assign:r {trail}
a*diff(f(x),x) + b*f(x) + c

## ode_1st_linear#assign:f~2/arg:f(x)/arg:x {trail}
take almost-linear u if present, else f(x)

## ode_Bernoulli#assign:r {trail}
a*diff(f(x),x) + b*f(x) + c*f(x)**n, n != 1

## ode_Riccati_special_minus2#assign:r {trail}
a2*diff(f(x),x) + b2*f(x) + c2*f(x)/x + d2/x**2

## ode_Liouville#assign:x {lead}
Liouville ODE:
 f(x).diff(x, 2) + g(f(x))*(f(x).diff(x, 2))**2 + h(x)*f(x).diff(x)
See Goldstein and Braun, "Advanced Methods for the Solution of
Differential Equations", pg. 98, as well as
http://www.maplesoft.com/support/help/view.aspx?path=odeadvisor/Liouville

## ode_Liouville#assign:r {trail}
f(x).diff(x, 2) + g*f(x).diff(x)**2 + h*f(x).diff(x)

## ode_2nd_power_series_ordinary#assign:coefflist {lead}
Generating the recurrence relation which works this way:
for the second order term the summation begins at n = 2. The coefficients
p is multiplied with an*(n - 1)*(n - 2)*x**n-2 and a substitution is made such that
the exponent of x becomes n.
For example, if p is x, then the second degree recurrence term is
an*(n - 1)*(n - 2)*x**n-1, substituting (n - 1) as n, it transforms to
an+1*n*(n - 1)*x**n.
A similar process is done with the first order and zeroth order term.

## ode_2nd_power_series_ordinary#for:index, coeff in enumerate(coefflist)/if:coeff[1]/for:arg in addargs/if:startind {lead}
Seeing if the startterm can be reduced further.
If it vanishes for n lesser than startind, it is
equal to summation from n.

## ode_2nd_power_series_ordinary#assign:teq {lead}
Stripping of terms so that the sum starts with the same number.

## ode_2nd_power_series_ordinary#assign:fargs {lead}
Finding the recurrence relation in terms of the largest term.

## ode_2nd_power_series_ordinary#assign:tcounter {lead}
Checking how many values are already present

## ode_2nd_power_series_ordinary#for:_ in range(tcounter, terms - 3) {trail}
Assuming c0 and c1 to be arbitrary

## ode_2nd_power_series_ordinary#assign:series~1 {lead}
Post processing

## ode_2nd_power_series_regular#assign:m/arg:"m" {trail}
for solving the indicial equation

## ode_2nd_power_series_regular#assign:indicial {lead}
Generating the indicial equation

## ode_2nd_power_series_regular#if:sollist and isinstance(sollist, list) and all( [sol.is_real for sol in sollist])/if:len(sollist) == 1/assign:m1 {lead}
Only one series solution exists in this case.

## ode_2nd_power_series_regular#if:sollist and isinstance(sollist, list) and all( [sol.is_real for sol in sollist])/if:len(sollist) == 1/else/assign:serdict1 {lead}
Irrespective of whether m1 - m2 is an integer or not, one
Frobenius series solution exists.

## ode_2nd_power_series_regular#if:sollist and isinstance(sollist, list) and all( [sol.is_real for sol in sollist])/if:len(sollist) == 1/else/if:not (m1 - m2).is_integer/assign:serdict2 {lead}
Second frobenius series solution exists.

## ode_2nd_power_series_regular#if:sollist and isinstance(sollist, list) and all( [sol.is_real for sol in sollist])/if:len(sollist) == 1/else/if:not (m1 - m2).is_integer/else/assign:serdict2 {lead}
Check if second frobenius series solution exists.

## _frobenius {doc}

    Returns a dict with keys as coefficients and values as their values in terms of C0
    

## _frobenius#assign:m2 {lead}
In cases where m1 - m2 is not an integer

## _frobenius#for:ser in [p, q]/if:ser.is_polynomial(x) and Poly(ser, x).degree() <= n {lead}
Order term not present

## _frobenius#for:ser in [p, q]/if:ser.is_polynomial(x) and Poly(ser, x).degree() <= n/else {lead}
Order term present

## _frobenius#for:ser in [p, q]/if:ser.is_polynomial(x) and Poly(ser, x).degree() <= n/else/assign:dict_ {lead}
Removing order

## _frobenius#for:ser in [p, q]/for:i in range(n + 1) {lead}
Fill in with zeros, if coefficients are zero.

## _frobenius#for:i in range(1, n + 1)/if:m2 is not None and i == m2 - m {lead}
Checking for cases when m1 - m2 is an integer. If num equals zero
then a second Frobenius series solution cannot be found. If num is not zero
then set constant as zero and proceed.

## _nth_order_reducible_match {doc}

    Matches any differential equation that can be rewritten with a smaller
    order. Only derivatives of ``func`` alone, wrt a single variable,
    are considered, and only in them should ``func`` appear.
    

## _nth_order_reducible_match#assert:len(func.args) == 1 {lead}
ODE only handles functions of 1 variable so this affirms that state

## _nth_order_reducible_match#assign:D {lead}
make sure func does not appear outside of derivatives

## ode_nth_order_reducible#assign:names {lead}
get a unique function name for g

## ode_nth_order_reducible#assign:fsol {lead}
Might be multiple solutions to the reduced ODE:

## ode_nth_order_reducible#for:gsoli in gsol/assign:fsoli/arg:gsoli.subs(g(x), w)/arg:g(x)/arg:x {trail}
or do integration n times

## _nth_algebraic_match {doc}

    Matches any differential equation that nth_algebraic can solve. Uses
    `sympy.solve` but teaches it how to integrate derivatives.

    This involves calling `sympy.solve` and does most of the work of finding a
    solution (apart from evaluating the integrals).
    

## _nth_algebraic_match#assign:constants {lead}
Each integration should generate a different constant

## _nth_algebraic_match.diffx {lead}
Like Derivative but "invertible"

## _nth_algebraic_match.diffx.inverse#return {lead}
We mustn't use integrate here because fx has been replaced by _t
in the equation so integrals will not be correct while solve is
still working.

## _nth_algebraic_match.replace {lead}
Replace derivatives wrt the independent variable with diffx

## _nth_algebraic_match.unreplace {lead}
Restore derivatives in solution afterwards

## _nth_algebraic_match#assign:var {lead}
The independent variable

## _nth_algebraic_remove_redundant_solutions {lead}
FIXME: Maybe something like this function should be applied to the solutions
returned by dsolve in general rather than just for nth_algebraic...

## _nth_algebraic_remove_redundant_solutions {doc}

    Remove redundant solutions from the set of solutions returned by
    nth_algebraic.

    This function is needed because otherwise nth_algebraic can return
    redundant solutions where both algebraic solutions and integral
    solutions are found to the ODE. As an example consider:

        eq = Eq(f(x) * f(x).diff(x), 0)

    There are two ways to find solutions to eq. The first is the algebraic
    solution f(x)=0. The second is to solve the equation f(x).diff(x) = 0
    leading to the solution f(x) = C1. In this particular case we then see
    that the first solution is a special case of the second and we don't
    want to return it.

    This does not always happen for algebraic solutions though since if we
    have

        eq = Eq(f(x)*(1 + f(x).diff(x)), 0)

    then we get the algebraic solution f(x) = 0 and the integral solution
    f(x) = -x + C1 and in this case the two solutions are not equivalent wrt
    initial conditions so both should be returned.
    

## _nth_algebraic_is_special_case_of {doc}

    True if soln1 is found to be a special case of soln2 wrt some value of the
    constants that appear in soln2. False otherwise.
    

## _nth_algebraic_is_special_case_of#param:soln1 {post}
The solutions returned by nth_algebraic should be given explicitly as in
Eq(f(x), expr). We will equate the RHSs of the two solutions giving an
equation f1(x) = f2(x).

Since this is supposed to hold for all x it also holds for derivatives
f1'(x) and f2'(x). For an order n ode we should be able to differentiate
each solution n times to get n+1 equations.

We then try to solve those n+1 equations for the integrations constants
in f2(x). If we can find a solution that doesn't depend on x then it
means that some value of the constants in f1(x) is a special case of
f2(x) corresponding to a paritcular choice of the integration constants.

## _nth_algebraic_is_special_case_of#assign:lhs {lead}
n equations for f1(x)=f2(x), f1'(x)=f2'(x), ...

## _nth_algebraic_is_special_case_of#if:any(isinstance(eq, BooleanFalse) for eq in eqns) {lead}
BooleanTrue/False awkwardly show up for trivial equations

## _nth_algebraic_is_special_case_of#if:isinstance(constant_solns, dict) {lead}
Sometimes returns a dict and sometimes a list of dicts

## _nth_algebraic_is_special_case_of#for:constant_soln in constant_solns {lead}
If any solution gives all constants as expressions that don't depend on
x then there exists constants for soln2 that give soln1

## ode_nth_linear_euler_eq_homogeneous#assign:chareq, symbol {lead}
First, set up characteristic equation.

## ode_nth_linear_euler_eq_homogeneous#assign:constants {lead}
A generator of constants

## ode_nth_linear_euler_eq_homogeneous#assign:charroots {lead}
Create a dict root: multiplicity or charroots

## ode_nth_linear_euler_eq_homogeneous#assign:ln {lead}
We need keep track of terms so we can run collect() at the end.
This is necessary for constantsimp to work properly.

## ode_nth_linear_euler_eq_homogeneous#for:root, multiplicity in charroots.items()/for:i in range(multiplicity)/if:isinstance(root, RootOf)/else/assign:collectterms {lead}
Preserve ordering (multiplicity, real part, imaginary part)
It will be assumed implicitly when constructing
fundamental solution sets.

## ode_nth_linear_euler_eq_homogeneous#if:returns == 'sol'/elif:returns in ('list' 'both')/assign:gensols {lead}
HOW TO TEST THIS CODE? (dsolve does not pass 'returns' through)
Create a list of (hopefully) linearly independent solutions

## ode_nth_linear_euler_eq_homogeneous#if:returns == 'sol'/elif:returns in ('list' 'both')/for:i, reroot, imroot in collectterms {lead}
Keep track of when to use sin or cos for nonzero imroot

## ode_almost_linear#return {lead}
Since ode_1st_linear has already been implemented, and the
coefficients have been modified to the required form in
classify_ode, just passing eq, func, order and match to
ode_1st_linear will give the required output.

## _linear_coeff_match.abc {doc}

        Internal function of _linear_coeff_match
        that returns Rationals a, b, c
        if eq is a*x + b*f(x) + c, else None.
        

## _linear_coeff_match.match {doc}

        Internal function of _linear_coeff_match that returns Rationals a1,
        b1, c1, a2, b2, c2 and a2*b1 - a1*b2 of the expression (a1*x + b1*f(x)
        + c1)/(a2*x + b2*f(x) + c2) if one of c1 or c2 and a2*b1 - a1*b2 is
        non-zero, else None.
        

## ode_separable_reduced#assign:x {lead}
Arguments are passed in a way so that they are coherent with the
ode_separable function

## ode_1st_power_series#assign:F {lead}
First term

## ode_1st_power_series#assign:series~1 {lead}
Initialization

## ode_1st_power_series#if:terms > 1/if:hc.has(oo) or hc.has(NaN) or hc.has(zoo)/return {lead}
Derivative does not exist, not analytic

## ode_1st_power_series#for:factcount in range(2, terms)/if:Fnewc.has(oo) or Fnewc.has(NaN) or Fnewc.has(-oo) or Fnewc.has(zoo) {lead}
Same logic as above

## ode_nth_linear_constant_coeff_homogeneous#assign:chareq, symbol {lead}
First, set up characteristic equation.

## ode_nth_linear_constant_coeff_homogeneous#assign:chareqroots {lead}
Can't just call roots because it doesn't return rootof for unsolveable
polynomials.

## ode_nth_linear_constant_coeff_homogeneous#assign:constants {lead}
A generator of constants

## ode_nth_linear_constant_coeff_homogeneous#assign:charroots {lead}
Create a dict root: multiplicity or charroots

## ode_nth_linear_constant_coeff_homogeneous#global:collectterms {lead}
We need to keep track of terms so we can run collect() at the end.
This is necessary for constantsimp to work properly.

## ode_nth_linear_constant_coeff_homogeneous#assign:conjugate_roots {trail}
used to prevent double-use of conjugate roots

## ode_nth_linear_constant_coeff_homogeneous#for:root in chareqroots~2 {lead}
Loop over roots in theorder provided by roots/rootof...

## ode_nth_linear_constant_coeff_homogeneous#for:root in chareqroots~2/if:root not in charroots {lead}
but don't repoeat multiple roots.

## ode_nth_linear_constant_coeff_homogeneous#for:root in chareqroots~2/for:i in range(multiplicity)/if:imroot.has(atan2) and reroot.has(atan2)/call:gensols.append {lead}
Remove this condition when re and im stop returning
circular atan2 usages.

## ode_nth_linear_constant_coeff_homogeneous#for:root in chareqroots~2/for:i in range(multiplicity)/if:imroot.has(atan2) and reroot.has(atan2)/else/assign:collectterms {lead}
This ordering is important

## _solve_undetermined_coefficients {doc}

    Helper function for the method of undetermined coefficients.

    See the
    :py:meth:`~sympy.solvers.ode.ode_nth_linear_constant_coeff_undetermined_coefficients`
    docstring for more information on this method.

    The parameter ``match`` should be a dictionary that has the following
    keys:

    ``list``
      A list of solutions to the homogeneous equation, such as the list
      returned by
      ``ode_nth_linear_constant_coeff_homogeneous(returns='list')``.

    ``sol``
      The general solution, such as the solution returned by
      ``ode_nth_linear_constant_coeff_homogeneous(returns='sol')``.

    ``trialset``
      The set of trial functions as returned by
      ``_undetermined_coefficients_match()['trialset']``.

    

## _solve_undetermined_coefficients#assign:mult {trail}
The multiplicity of the root

## _solve_undetermined_coefficients#for:i, reroot, imroot in collectterms/if:imroot/if:(i, reroot) in usedsin {lead}
Alternate between sin and cos

## _solve_undetermined_coefficients#for:i, reroot, imroot in collectterms/if:check in trialset/while:True {lead}
If an element of the trial function is already part of the
homogeneous solution, we need to multiply by sufficient x to
make it linearly independent.  We also don't need to bother
checking for the coefficients on those elements, since we
already know it will be 0.

## _undetermined_coefficients_match#assign:expr/arg:expr {trail}
exp(x)*exp(2*x + 1) => exp(3*x + 1)

## _undetermined_coefficients_match._test_term {doc}

        Test if ``expr`` fits the proper form for undetermined coefficients.
        

## _undetermined_coefficients_match._test_term#if:not expr.has(x)/elif:expr.is_Mul/if:expr.has(sin, cos)/for:i in expr.args {lead}
Make sure that there is only one trig function in the args.
See the docstring.

## _undetermined_coefficients_match._get_trial_set {doc}

        Returns a set of trial terms for undetermined coefficients.

        The idea behind undetermined coefficients is that the terms expression
        repeat themselves after a finite number of derivatives, except for the
        coefficients (they are linearly dependent).  So if we collect these,
        we should have the terms of our trial function.
        

## _undetermined_coefficients_match._get_trial_set._remove_coefficient {doc}

            Returns the expression without a coefficient.

            Similar to expr.as_independent(x)[1], except it only works
            multiplicatively.
            

## _undetermined_coefficients_match._get_trial_set#if:expr.is_Add/else/while:tmpset != oldset/assign:oldset {lead}
If you get stuck in this loop, then _test_term is probably
broken

## _undetermined_coefficients_match#if:retdict['test']/assign:retdict['trialset'] {lead}
Try to generate a list of trial solutions that will have the
undetermined coefficients. Note that if any of these are not linearly
independent with any of the solutions to the homogeneous equation,
then they will need to be multiplied by sufficient x to make them so.
This function DOES NOT do that (it doesn't even look at the
homogeneous equation).

## _solve_variation_of_parameters {doc}

    Helper function for the method of variation of parameters and nonhomogeneous euler eq.

    See the
    :py:meth:`~sympy.solvers.ode.ode_nth_linear_constant_coeff_variation_of_parameters`
    docstring for more information on this method.

    The parameter ``match`` should be a dictionary that has the following
    keys:

    ``list``
      A list of solutions to the homogeneous equation, such as the list
      returned by
      ``ode_nth_linear_constant_coeff_homogeneous(returns='list')``.

    ``sol``
      The general solution, such as the solution returned by
      ``ode_nth_linear_constant_coeff_homogeneous(returns='sol')``.

    

## _solve_variation_of_parameters#if:r.get('simplify', True)~1/assign:wr~1/arg:wr {trail}
We need much better simplification for

## _solve_variation_of_parameters#if:r.get('simplify', True)~1/assign:wr~1/arg:wr {post}
some ODEs. See issue 4662, for example.

## _solve_variation_of_parameters#if:r.get('simplify', True)~1/assign:wr~2 {lead}
To reduce commonly occurring sin(x)**2 + cos(x)**2 to 1

## _solve_variation_of_parameters#if:not wr/raise:NotImplementedError {lead}
The wronskian will be 0 iff the solutions are not linearly
independent.

## ode_separable#assign:r {trail}
{'m1':m1, 'm2':m2, 'y':y}

## ode_separable#assign:u/arg:f(x)/arg:x {trail}
get u from separable_reduced else get f(x)

## checkinfsol {doc}

    This function is used to check if the given infinitesimals are the
    actual infinitesimals of the given first order differential equation.
    This method is specific to the Lie Group Solver of ODEs.

    As of now, it simply checks, by substituting the infinitesimals in the
    partial differential equation.


    .. math:: \frac{\partial \eta}{\partial x} + \left(\frac{\partial \eta}{\partial y}
                - \frac{\partial \xi}{\partial x}\right)*h
                - \frac{\partial \xi}{\partial y}*h^{2}
                - \xi\frac{\partial h}{\partial x} - \eta\frac{\partial h}{\partial y} = 0


    where `\eta`, and `\xi` are the infinitesimals and `h(x,y) = \frac{dy}{dx}`

    The infinitesimals should be given in the form of a list of dicts
    ``[{xi(x, y): inf, eta(x, y): inf}]``, corresponding to the
    output of the function infinitesimals. It returns a list
    of values of the form ``[(True/False, sol)]`` where ``sol`` is the value
    obtained after substituting the infinitesimals in the PDE. If it
    is ``True``, then ``sol`` would be 0.

    

## checkinfsol#if:len(variables) != 1/else/if:order != 1/else/if:match/else/try/else/assign:h {trail}
Find infinitesimals for one solution

## ode_lie_group#assign:tempsol {lead}
This is done so that if:
a] solve raises a NotImplementedError.
b] any heuristic raises a ValueError
another heuristic can be used.

## ode_lie_group#assign:tempsol {trail}
Used by solve below

## ode_lie_group#for:heuristic in heuristics/try/else/for:infsim in inf/if:simplify(etainf/xiinf) == h {lead}
This condition creates recursion while using pdsolve.
Since the first step while solving a PDE of form
a*(f(x, y).diff(x)) + b*(f(x, y).diff(y)) + c = 0
is to solve the ODE dy/dx = b/a

## ode_lie_group#for:heuristic in heuristics/try/else/for:infsim in inf/try/else/if:num and denom/if:sep/assign:deq~1 {lead}
Trying to separate, r and s coordinates

## ode_lie_group#for:heuristic in heuristics/try/else/for:infsim in inf/try/else/if:num and denom/if:sep/assign:deq~2 {lead}
Substituting and reverting back to original coordinates

## ode_lie_group#for:heuristic in heuristics/try/else/for:infsim in inf/try/else/if:num and denom/elif:denom {trail}
(ds/dr) is zero which means s is constant

## ode_lie_group#for:heuristic in heuristics/try/else/for:infsim in inf/try/else/if:num and denom/elif:num {trail}
(dr/ds) is zero which means r is constant

## ode_lie_group#if:tempsol {lead}
If nothing works, return solution as it is, without solving for y

## infinitesimals#if:len(variables) != 1/else/if:order != 1/else/assign:a {lead}
Matching differential equation of the form a*df + b

## infinitesimals#if:len(variables) != 1/else/if:order != 1/else/if:match {trail}
Used by lie_group hint

## infinitesimals#if:len(variables) != 1/else/if:order != 1/else/if:match/else/if:match/else/try/else/assign:h {trail}
Find infinitesimals for one solution

## infinitesimals#if:len(variables) != 1/else/if:order != 1/else/assign:hinv/arg:[(x, u), (y, x)]/item:(x, u)/item:x {trail}
Inverse ODE

## lie_heuristic_abaco1_simple {doc}

    The first heuristic uses the following four sets of
    assumptions on `\xi` and `\eta`

    .. math:: \xi = 0, \eta = f(x)

    .. math:: \xi = 0, \eta = f(y)

    .. math:: \xi = f(x), \eta = 0

    .. math:: \xi = f(y), \eta = 0

    The success of this heuristic is determined by algebraic factorisation.
    For the first assumption `\xi = 0` and `\eta` to be a function of `x`, the PDE

    .. math:: \frac{\partial \eta}{\partial x} + (\frac{\partial \eta}{\partial y}
                - \frac{\partial \xi}{\partial x})*h
                - \frac{\partial \xi}{\partial y}*h^{2}
                - \xi*\frac{\partial h}{\partial x} - \eta*\frac{\partial h}{\partial y} = 0

    reduces to `f'(x) - f\frac{\partial h}{\partial y} = 0`
    If `\frac{\partial h}{\partial y}` is a function of `x`, then this can usually
    be integrated easily. A similar idea is applied to the other 3 assumptions as well.


    References
    ==========

    - E.S Cheb-Terrab, L.G.S Duarte and L.A,C.P da Mota, Computer Algebra
      Solving of First Order ODEs Using Symmetry Methods, pp. 8


    

## lie_heuristic_abaco1_product {doc}

    The second heuristic uses the following two assumptions on `\xi` and `\eta`

    .. math:: \eta = 0, \xi = f(x)*g(y)

    .. math:: \eta = f(x)*g(y), \xi = 0

    The first assumption of this heuristic holds good if
    `\frac{1}{h^{2}}\frac{\partial^2}{\partial x \partial y}\log(h)` is
    separable in `x` and `y`, then the separated factors containing `x`
    is `f(x)`, and `g(y)` is obtained by

    .. math:: e^{\int f\frac{\partial}{\partial x}\left(\frac{1}{f*h}\right)\,dy}

    provided `f\frac{\partial}{\partial x}\left(\frac{1}{f*h}\right)` is a function
    of `y` only.

    The second assumption holds good if `\frac{dy}{dx} = h(x, y)` is rewritten as
    `\frac{dy}{dx} = \frac{1}{h(y, x)}` and the same properties of the first assumption
    satisfies. After obtaining `f(x)` and `g(y)`, the coordinates are again
    interchanged, to get `\eta` as `f(x)*g(y)`


    References
    ==========
    - E.S. Cheb-Terrab, A.D. Roche, Symmetries and First Order
      ODE Patterns, pp. 7 - pp. 8

    

## lie_heuristic_bivariate {doc}

    The third heuristic assumes the infinitesimals `\xi` and `\eta`
    to be bi-variate polynomials in `x` and `y`. The assumption made here
    for the logic below is that `h` is a rational function in `x` and `y`
    though that may not be necessary for the infinitesimals to be
    bivariate polynomials. The coefficients of the infinitesimals
    are found out by substituting them in the PDE and grouping similar terms
    that are polynomials and since they form a linear system, solve and check
    for non trivial solutions. The degree of the assumed bivariates
    are increased till a certain maximum value.

    References
    ==========
    - Lie Groups and Differential Equations
      pp. 327 - pp. 329

    

## lie_heuristic_bivariate#if:h.is_rational_function()/assign:etax, etay, etad, xix, xiy, xid {lead}
The maximum degree that the infinitesimals can take is
calculated by this technique.

## lie_heuristic_bivariate#if:h.is_rational_function()/for:i in range(deg + 1)/if:pden.is_polynomial(x, y) and pden.is_Add {lead}
If the individual terms are monomials, the coefficients
are grouped

## lie_heuristic_bivariate#if:h.is_rational_function()/for:i in range(deg + 1)/if:polyy/if:any(soldict.values())/assign:dict_ {lead}
Scaling is done by substituting one for the parameters
This can be any number except zero.

## lie_heuristic_chi {doc}

    The aim of the fourth heuristic is to find the function `\chi(x, y)`
    that satisfies the PDE `\frac{d\chi}{dx} + h\frac{d\chi}{dx}
    - \frac{\partial h}{\partial y}\chi = 0`.

    This assumes `\chi` to be a bivariate polynomial in `x` and `y`. By intuition,
    `h` should be a rational function in `x` and `y`. The method used here is
    to substitute a general binomial for `\chi` up to a certain maximum degree
    is reached. The coefficients of the polynomials, are calculated by by collecting
    terms of the same order in `x` and `y`.

    After finding `\chi`, the next step is to use `\eta = \xi*h + \chi`, to
    determine `\xi` and `\eta`. This can be done by dividing `\chi` by `h`
    which would give `-\xi` as the quotient and `\eta` as the remainder.


    References
    ==========
    - E.S Cheb-Terrab, L.G.S Duarte and L.A,C.P da Mota, Computer Algebra
      Solving of First Order ODEs Using Symmetry Methods, pp. 8

    

## lie_heuristic_chi#if:h.is_rational_function()/for:i in range(1, deg + 1)/if:cnum.is_polynomial(x, y) and cnum.is_Add/if:cpoly/if:any(soldict.values())/assign:xic, etac {lead}
After finding chi, the main aim is to find out
eta, xi by the equation eta = xi*h + chi
One method to set xi, would be rearranging it to
(eta/h) - xi = (chi/h). This would mean dividing
chi by h would give -xi as the quotient and eta
as the remainder. Thanks to Sean Vig for suggesting
this method.

## lie_heuristic_function_sum {doc}

    This heuristic uses the following two assumptions on `\xi` and `\eta`

    .. math:: \eta = 0, \xi = f(x) + g(y)

    .. math:: \eta = f(x) + g(y), \xi = 0

    The first assumption of this heuristic holds good if

    .. math:: \frac{\partial}{\partial y}[(h\frac{\partial^{2}}{
                \partial x^{2}}(h^{-1}))^{-1}]

    is separable in `x` and `y`,

    1. The separated factors containing `y` is `\frac{\partial g}{\partial y}`.
       From this `g(y)` can be determined.
    2. The separated factors containing `x` is `f''(x)`.
    3. `h\frac{\partial^{2}}{\partial x^{2}}(h^{-1})` equals
       `\frac{f''(x)}{f(x) + g(y)}`. From this `f(x)` can be determined.

    The second assumption holds good if `\frac{dy}{dx} = h(x, y)` is rewritten as
    `\frac{dy}{dx} = \frac{1}{h(y, x)}` and the same properties of the first
    assumption satisfies. After obtaining `f(x)` and `g(y)`, the coordinates
    are again interchanged, to get `\eta` as `f(x) + g(y)`.

    For both assumptions, the constant factors are separated among `g(y)`
    and `f''(x)`, such that `f''(x)` obtained from 3] is the same as that
    obtained from 2]. If not possible, then this heuristic fails.


    References
    ==========
    - E.S. Cheb-Terrab, A.D. Roche, Symmetries and First Order
      ODE Patterns, pp. 7 - pp. 8

    

## lie_heuristic_function_sum#for:odefac in [h, hinv]/if:sep and sep['coeff'] and sep[x].has(x) and sep[y].has(y)/try/else/if:fx/if:odefac == hinv~1 {trail}
Inverse ODE

## lie_heuristic_function_sum#for:odefac in [h, hinv]/if:sep and sep['coeff'] and sep[x].has(x) and sep[y].has(y)/try/else/if:fx/if:odefac == hinv~2 {trail}
Inverse ODE

## lie_heuristic_abaco2_similar {doc}

    This heuristic uses the following two assumptions on `\xi` and `\eta`

    .. math:: \eta = g(x), \xi = f(x)

    .. math:: \eta = f(y), \xi = g(y)

    For the first assumption,

    1. First `\frac{\frac{\partial h}{\partial y}}{\frac{\partial^{2} h}{
       \partial yy}}` is calculated. Let us say this value is A

    2. If this is constant, then `h` is matched to the form `A(x) + B(x)e^{
       \frac{y}{C}}` then, `\frac{e^{\int \frac{A(x)}{C} \,dx}}{B(x)}` gives `f(x)`
       and `A(x)*f(x)` gives `g(x)`

    3. Otherwise `\frac{\frac{\partial A}{\partial X}}{\frac{\partial A}{
       \partial Y}} = \gamma` is calculated. If

       a] `\gamma` is a function of `x` alone

       b] `\frac{\gamma\frac{\partial h}{\partial y} - \gamma'(x) - \frac{
       \partial h}{\partial x}}{h + \gamma} = G` is a function of `x` alone.
       then, `e^{\int G \,dx}` gives `f(x)` and `-\gamma*f(x)` gives `g(x)`

    The second assumption holds good if `\frac{dy}{dx} = h(x, y)` is rewritten as
    `\frac{dy}{dx} = \frac{1}{h(y, x)}` and the same properties of the first assumption
    satisfies. After obtaining `f(x)` and `g(x)`, the coordinates are again
    interchanged, to get `\xi` as `f(x^*)` and `\eta` as `g(y^*)`

    References
    ==========
    - E.S. Cheb-Terrab, A.D. Roche, Symmetries and First Order
      ODE Patterns, pp. 10 - pp. 12

    

## lie_heuristic_abaco2_unique_unknown {doc}

    This heuristic assumes the presence of unknown functions or known functions
    with non-integer powers.

    1. A list of all functions and non-integer powers containing x and y
    2. Loop over each element `f` in the list, find `\frac{\frac{\partial f}{\partial x}}{
       \frac{\partial f}{\partial x}} = R`

       If it is separable in `x` and `y`, let `X` be the factors containing `x`. Then

       a] Check if `\xi = X` and `\eta = -\frac{X}{R}` satisfy the PDE. If yes, then return
          `\xi` and `\eta`
       b] Check if `\xi = \frac{-R}{X}` and `\eta = -\frac{1}{X}` satisfy the PDE.
           If yes, then return `\xi` and `\eta`

       If not, then check if

       a] :math:`\xi = -R,\eta = 1`

       b] :math:`\xi = 1, \eta = -\frac{1}{R}`

       are solutions.

    References
    ==========
    - E.S. Cheb-Terrab, A.D. Roche, Symmetries and First Order
      ODE Patterns, pp. 10 - pp. 12

    

## lie_heuristic_abaco2_unique_general {doc}

    This heuristic finds if infinitesimals of the form `\eta = f(x)`, `\xi = g(y)`
    without making any assumptions on `h`.

    The complete sequence of steps is given in the paper mentioned below.

    References
    ==========
    - E.S. Cheb-Terrab, A.D. Roche, Symmetries and First Order
      ODE Patterns, pp. 10 - pp. 12

    

## lie_heuristic_linear {doc}

    This heuristic assumes

    1. `\xi = ax + by + c` and
    2. `\eta = fx + gy + h`

    After substituting the following assumptions in the determining PDE, it
    reduces to

    .. math:: f + (g - a)h - bh^{2} - (ax + by + c)\frac{\partial h}{\partial x}
                 - (fx + gy + c)\frac{\partial h}{\partial y}

    Solving the reduced PDE obtained, using the method of characteristics, becomes
    impractical. The method followed is grouping similar terms and solving the system
    of linear equations obtained. The difference between the bivariate heuristic is that
    `h` need not be a rational function in this case.

    References
    ==========
    - E.S. Cheb-Terrab, A.D. Roche, Symmetries and First Order
      ODE Patterns, pp. 10 - pp. 12

    

## sysode_linear_2eq_order1#assign:r['a'] {lead}
for equations Eq(a1*diff(x(t),t), a*x(t) + b*y(t) + k1)
and Eq(a2*diff(x(t),t), c*x(t) + d*y(t) + k2)

## _linear_2eq_order1_type1 {doc}

    It is classified under system of two linear homogeneous first-order constant-coefficient
    ordinary differential equations.

    The equations which come under this type are

    .. math:: x' = ax + by,

    .. math:: y' = cx + dy

    The characteristics equation is written as

    .. math:: \lambda^{2} + (a+d) \lambda + ad - bc = 0

    and its discriminant is `D = (a-d)^{2} + 4bc`. There are several cases

    1. Case when `ad - bc \neq 0`. The origin of coordinates, `x = y = 0`,
    is the only stationary point; it is
    - a node if `D = 0`
    - a node if `D > 0` and `ad - bc > 0`
    - a saddle if `D > 0` and `ad - bc < 0`
    - a focus if `D < 0` and `a + d \neq 0`
    - a centre if `D < 0` and `a + d \neq 0`.

    1.1. If `D > 0`. The characteristic equation has two distinct real roots
    `\lambda_1` and `\lambda_ 2` . The general solution of the system in question is expressed as

    .. math:: x = C_1 b e^{\lambda_1 t} + C_2 b e^{\lambda_2 t}

    .. math:: y = C_1 (\lambda_1 - a) e^{\lambda_1 t} + C_2 (\lambda_2 - a) e^{\lambda_2 t}

    where `C_1` and `C_2` being arbitrary constants

    1.2. If `D < 0`. The characteristics equation has two conjugate
    roots, `\lambda_1 = \sigma + i \beta` and `\lambda_2 = \sigma - i \beta`.
    The general solution of the system is given by

    .. math:: x = b e^{\sigma t} (C_1 \sin(\beta t) + C_2 \cos(\beta t))

    .. math:: y = e^{\sigma t} ([(\sigma - a) C_1 - \beta C_2] \sin(\beta t) + [\beta C_1 + (\sigma - a) C_2 \cos(\beta t)])

    1.3. If `D = 0` and `a \neq d`. The characteristic equation has
    two equal roots, `\lambda_1 = \lambda_2`. The general solution of the system is written as

    .. math:: x = 2b (C_1 + \frac{C_2}{a-d} + C_2 t) e^{\frac{a+d}{2} t}

    .. math:: y = [(d - a) C_1 + C_2 + (d - a) C_2 t] e^{\frac{a+d}{2} t}

    1.4. If `D = 0` and `a = d \neq 0` and `b = 0`

    .. math:: x = C_1 e^{a t} , y = (c C_1 t + C_2) e^{a t}

    1.5. If `D = 0` and `a = d \neq 0` and `c = 0`

    .. math:: x = (b C_1 t + C_2) e^{a t} , y = C_1 e^{a t}

    2. Case when `ad - bc = 0` and `a^{2} + b^{2} > 0`. The whole straight
    line `ax + by = 0` consists of singular points. The original system of differential
    equations can be rewritten as

    .. math:: x' = ax + by , y' = k (ax + by)

    2.1 If `a + bk \neq 0`, solution will be

    .. math:: x = b C_1 + C_2 e^{(a + bk) t} , y = -a C_1 + k C_2 e^{(a + bk) t}

    2.2 If `a + bk = 0`, solution will be

    .. math:: x = C_1 (bk t - 1) + b C_2 t , y = k^{2} b C_1 t + (b k^{2} t + 1) C_2

    

## _linear_2eq_order1_type1#assign:exponential_form {lead}
Solutions have exponential form if either D > 0 with real coefficients
or D != 0 with complex coefficients. Eigenvalues are distinct.
For each eigenvalue lam, pick an eigenvector, making sure we don't get (0, 0)
The candidates are (b, lam-a) and (lam-d, c).

## _linear_2eq_order1_type1#assign:trigonometric_form {lead}
Solutions have trigonometric form for real coefficients with D < 0
Both b and c are nonzero in this case, so (b, lam-a) is an eigenvector
It splits into real/imag parts as (b, sigma-a) and (0, beta). Then
multiply it by C1(cos(beta*t) + I*C2*sin(beta*t)) and separate real/imag

## _linear_2eq_order1_type1#assign:scalar_matrix {lead}
Final case is D == 0, a single eigenvalue. If the eigenspace is 2-dimensional
then we have a scalar matrix, deal with this case first.

## _linear_2eq_order1_type1#assign:vector1~4 {lead}
Have one eigenvector. Get a generalized eigenvector from (A-lam)*vector2 = vector1

## _linear_2eq_order1_type2 {doc}

    The equations of this type are

    .. math:: x' = ax + by + k1 , y' = cx + dy + k2

    The general solution of this system is given by sum of its particular solution and the
    general solution of the corresponding homogeneous system is obtained from type1.

    1. When `ad - bc \neq 0`. The particular solution will be
    `x = x_0` and `y = y_0` where `x_0` and `y_0` are determined by solving linear system of equations

    .. math:: a x_0 + b y_0 + k1 = 0 , c x_0 + d y_0 + k2 = 0

    2. When `ad - bc = 0` and `a^{2} + b^{2} > 0`. In this case, the system of equation becomes

    .. math:: x' = ax + by + k_1 , y' = k (ax + by) + k_2

    2.1 If `\sigma = a + bk \neq 0`, particular solution is given by

    .. math:: x = b \sigma^{-1} (c_1 k - c_2) t - \sigma^{-2} (a c_1 + b c_2)

    .. math:: y = kx + (c_2 - c_1 k) t

    2.2 If `\sigma = a + bk = 0`, particular solution is given by

    .. math:: x = \frac{1}{2} b (c_2 - c_1 k) t^{2} + c_1 t

    .. math:: y = kx + (c_2 - c_1 k) t

    

## _linear_2eq_order1_type2#if:(r['a']*r['d'] - r['b']*r['c']) != 0/elif:(r['a']*r['d'] - r['b']*r['c']) == 0 and (r['a']**2+r['b']**2) > 0/if:sigma != 0/else/assign:sol1 {lead}
FIXME: a previous typo fix shows this is not covered by tests

## _linear_2eq_order1_type3 {doc}

    The equations of this type of ode are

    .. math:: x' = f(t) x + g(t) y

    .. math:: y' = g(t) x + f(t) y

    The solution of such equations is given by

    .. math:: x = e^{F} (C_1 e^{G} + C_2 e^{-G}) , y = e^{F} (C_1 e^{G} - C_2 e^{-G})

    where `C_1` and `C_2` are arbitrary constants, and

    .. math:: F = \int f(t) \,dt , G = \int g(t) \,dt

    

## _linear_2eq_order1_type4 {doc}

    The equations of this type of ode are .

    .. math:: x' = f(t) x + g(t) y

    .. math:: y' = -g(t) x + f(t) y

    The solution is given by

    .. math:: x = F (C_1 \cos(G) + C_2 \sin(G)), y = F (-C_1 \sin(G) + C_2 \cos(G))

    where `C_1` and `C_2` are arbitrary constants, and

    .. math:: F = \int f(t) \,dt , G = \int g(t) \,dt

    

## _linear_2eq_order1_type5 {doc}

    The equations of this type of ode are .

    .. math:: x' = f(t) x + g(t) y

    .. math:: y' = a g(t) x + [f(t) + b g(t)] y

    The transformation of

    .. math:: x = e^{\int f(t) \,dt} u , y = e^{\int f(t) \,dt} v , T = \int g(t) \,dt

    leads to a system of constant coefficient linear differential equations

    .. math:: u'(T) = v , v'(T) = au + bv

    

## _linear_2eq_order1_type6 {doc}

    The equations of this type of ode are .

    .. math:: x' = f(t) x + g(t) y

    .. math:: y' = a [f(t) + a h(t)] x + a [g(t) - h(t)] y

    This is solved by first multiplying the first equation by `-a` and adding
    it to the second equation to obtain

    .. math:: y' - a x' = -a h(t) (y - a x)

    Setting `U = y - ax` and integrating the equation we arrive at

    .. math:: y - ax = C_1 e^{-a \int h(t) \,dt}

    and on substituting the value of y in first equation give rise to first order ODEs. After solving for
    `x`, we can obtain `y` by substituting the value of `x` in second equation.

    

## _linear_2eq_order1_type7 {doc}

    The equations of this type of ode are .

    .. math:: x' = f(t) x + g(t) y

    .. math:: y' = h(t) x + p(t) y

    Differentiating the first equation and substituting the value of `y`
    from second equation will give a second-order linear equation

    .. math:: g x'' - (fg + gp + g') x' + (fgp - g^{2} h + f g' - f' g) x = 0

    This above equation can be easily integrated if following conditions are satisfied.

    1. `fgp - g^{2} h + f g' - f' g = 0`

    2. `fgp - g^{2} h + f g' - f' g = ag, fg + gp + g' = bg`

    If first condition is satisfied then it is solved by current dsolve solver and in second case it becomes
    a constant coefficient differential equation which is also solved by current solver.

    Otherwise if the above condition fails then,
    a particular solution is assumed as `x = x_0(t)` and `y = y_0(t)`
    Then the general solution is expressed as

    .. math:: x = C_1 x_0(t) + C_2 x_0(t) \int \frac{g(t) F(t) P(t)}{x_0^{2}(t)} \,dt

    .. math:: y = C_1 y_0(t) + C_2 [\frac{F(t) P(t)}{x_0(t)} + y_0(t) \int \frac{g(t) F(t) P(t)}{x_0^{2}(t)} \,dt]

    where C1 and C2 are arbitrary constants and

    .. math:: F(t) = e^{\int f(t) \,dt} , P(t) = e^{\int p(t) \,dt}

    

## _linear_2eq_order1_type7#if:e1 == 0/else/assign:x0/arg:'x0' {trail}
x0 and y0 being particular solutions

## sysode_linear_2eq_order2#assign:r['a1'] {lead}
for equations Eq(diff(x(t),t,t), a1*diff(x(t),t)+b1*diff(y(t),t)+c1*x(t)+d1*y(t)+e1)
and Eq(a2*diff(y(t),t,t), a2*diff(x(t),t)+b2*diff(y(t),t)+c2*x(t)+d2*y(t)+e2)

## _linear_2eq_order2_type1 {doc}

    System of two constant-coefficient second-order linear homogeneous differential equations

    .. math:: x'' = ax + by

    .. math:: y'' = cx + dy

    The characteristic equation for above equations

    .. math:: \lambda^4 - (a + d) \lambda^2 + ad - bc = 0

    whose discriminant is `D = (a - d)^2 + 4bc \neq 0`

    1. When `ad - bc \neq 0`

    1.1. If `D \neq 0`. The characteristic equation has four distinct roots, `\lambda_1, \lambda_2, \lambda_3, \lambda_4`.
    The general solution of the system is

    .. math:: x = C_1 b e^{\lambda_1 t} + C_2 b e^{\lambda_2 t} + C_3 b e^{\lambda_3 t} + C_4 b e^{\lambda_4 t}

    .. math:: y = C_1 (\lambda_1^{2} - a) e^{\lambda_1 t} + C_2 (\lambda_2^{2} - a) e^{\lambda_2 t} + C_3 (\lambda_3^{2} - a) e^{\lambda_3 t} + C_4 (\lambda_4^{2} - a) e^{\lambda_4 t}

    where `C_1,..., C_4` are arbitrary constants.

    1.2. If `D = 0` and `a \neq d`:

    .. math:: x = 2 C_1 (bt + \frac{2bk}{a - d}) e^{\frac{kt}{2}} + 2 C_2 (bt + \frac{2bk}{a - d}) e^{\frac{-kt}{2}} + 2b C_3 t e^{\frac{kt}{2}} + 2b C_4 t e^{\frac{-kt}{2}}

    .. math:: y = C_1 (d - a) t e^{\frac{kt}{2}} + C_2 (d - a) t e^{\frac{-kt}{2}} + C_3 [(d - a) t + 2k] e^{\frac{kt}{2}} + C_4 [(d - a) t - 2k] e^{\frac{-kt}{2}}

    where `C_1,..., C_4` are arbitrary constants and `k = \sqrt{2 (a + d)}`

    1.3. If `D = 0` and `a = d \neq 0` and `b = 0`:

    .. math:: x = 2 \sqrt{a} C_1 e^{\sqrt{a} t} + 2 \sqrt{a} C_2 e^{-\sqrt{a} t}

    .. math:: y = c C_1 t e^{\sqrt{a} t} - c C_2 t e^{-\sqrt{a} t} + C_3 e^{\sqrt{a} t} + C_4 e^{-\sqrt{a} t}

    1.4. If `D = 0` and `a = d \neq 0` and `c = 0`:

    .. math:: x = b C_1 t e^{\sqrt{a} t} - b C_2 t e^{-\sqrt{a} t} + C_3 e^{\sqrt{a} t} + C_4 e^{-\sqrt{a} t}

    .. math:: y = 2 \sqrt{a} C_1 e^{\sqrt{a} t} + 2 \sqrt{a} C_2 e^{-\sqrt{a} t}

    2. When `ad - bc = 0` and `a^2 + b^2 > 0`. Then the original system becomes

    .. math:: x'' = ax + by

    .. math:: y'' = k (ax + by)

    2.1. If `a + bk \neq 0`:

    .. math:: x = C_1 e^{t \sqrt{a + bk}} + C_2 e^{-t \sqrt{a + bk}} + C_3 bt + C_4 b

    .. math:: y = C_1 k e^{t \sqrt{a + bk}} + C_2 k e^{-t \sqrt{a + bk}} - C_3 at - C_4 a

    2.2. If `a + bk = 0`:

    .. math:: x = C_1 b t^3 + C_2 b t^2 + C_3 t + C_4

    .. math:: y = kx + 6 C_1 t + 2 C_2

    

## _linear_2eq_order2_type2 {doc}

    The equations in this type are

    .. math:: x'' = a_1 x + b_1 y + c_1

    .. math:: y'' = a_2 x + b_2 y + c_2

    The general solution of this system is given by the sum of its particular solution
    and the general solution of the homogeneous system. The general solution is given
    by the linear system of 2 equation of order 2 and type 1

    1. If `a_1 b_2 - a_2 b_1 \neq 0`. A particular solution will be `x = x_0` and `y = y_0`
    where the constants `x_0` and `y_0` are determined by solving the linear algebraic system

    .. math:: a_1 x_0 + b_1 y_0 + c_1 = 0, a_2 x_0 + b_2 y_0 + c_2 = 0

    2. If `a_1 b_2 - a_2 b_1 = 0` and `a_1^2 + b_1^2 > 0`. In this case, the system in question becomes

    .. math:: x'' = ax + by + c_1, y'' = k (ax + by) + c_2

    2.1. If `\sigma = a + bk \neq 0`, the particular solution will be

    .. math:: x = \frac{1}{2} b \sigma^{-1} (c_1 k - c_2) t^2 - \sigma^{-2} (a c_1 + b c_2)

    .. math:: y = kx + \frac{1}{2} (c_2 - c_1 k) t^2

    2.2. If `\sigma = a + bk = 0`, the particular solution will be

    .. math:: x = \frac{1}{24} b (c_2 - c_1 k) t^4 + \frac{1}{2} c_1 t^2

    .. math:: y = kx + \frac{1}{2} (c_2 - c_1 k) t^2

    

## _linear_2eq_order2_type3 {doc}

    These type of equation is used for describing the horizontal motion of a pendulum
    taking into account the Earth rotation.
    The solution is given with `a^2 + 4b > 0`:

    .. math:: x = C_1 \cos(\alpha t) + C_2 \sin(\alpha t) + C_3 \cos(\beta t) + C_4 \sin(\beta t)

    .. math:: y = -C_1 \sin(\alpha t) + C_2 \cos(\alpha t) - C_3 \sin(\beta t) + C_4 \cos(\beta t)

    where `C_1,...,C_4` and

    .. math:: \alpha = \frac{1}{2} a + \frac{1}{2} \sqrt{a^2 + 4b}, \beta = \frac{1}{2} a - \frac{1}{2} \sqrt{a^2 + 4b}

    

## _linear_2eq_order2_type4 {doc}

    These equations are found in the theory of oscillations

    .. math:: x'' + a_1 x' + b_1 y' + c_1 x + d_1 y = k_1 e^{i \omega t}

    .. math:: y'' + a_2 x' + b_2 y' + c_2 x + d_2 y = k_2 e^{i \omega t}

    The general solution of this linear nonhomogeneous system of constant-coefficient
    differential equations is given by the sum of its particular solution and the
    general solution of the corresponding homogeneous system (with `k_1 = k_2 = 0`)

    1. A particular solution is obtained by the method of undetermined coefficients:

    .. math:: x = A_* e^{i \omega t}, y = B_* e^{i \omega t}

    On substituting these expressions into the original system of differential equations,
    one arrive at a linear nonhomogeneous system of algebraic equations for the
    coefficients `A` and `B`.

    2. The general solution of the homogeneous system of differential equations is determined
    by a linear combination of linearly independent particular solutions determined by
    the method of undetermined coefficients in the form of exponentials:

    .. math:: x = A e^{\lambda t}, y = B e^{\lambda t}

    On substituting these expressions into the original system and collecting the
    coefficients of the unknown `A` and `B`, one obtains

    .. math:: (\lambda^{2} + a_1 \lambda + c_1) A + (b_1 \lambda + d_1) B = 0

    .. math:: (a_2 \lambda + c_2) A + (\lambda^{2} + b_2 \lambda + d_2) B = 0

    The determinant of this system must vanish for nontrivial solutions A, B to exist.
    This requirement results in the following characteristic equation for `\lambda`

    .. math:: (\lambda^2 + a_1 \lambda + c_1) (\lambda^2 + b_2 \lambda + d_2) - (b_1 \lambda + d_1) (a_2 \lambda + c_2) = 0

    If all roots `k_1,...,k_4` of this equation are distinct, the general solution of the original
    system of the differential equations has the form

    .. math:: x = C_1 (b_1 \lambda_1 + d_1) e^{\lambda_1 t} - C_2 (b_1 \lambda_2 + d_1) e^{\lambda_2 t} - C_3 (b_1 \lambda_3 + d_1) e^{\lambda_3 t} - C_4 (b_1 \lambda_4 + d_1) e^{\lambda_4 t}

    .. math:: y = C_1 (\lambda_1^{2} + a_1 \lambda_1 + c_1) e^{\lambda_1 t} + C_2 (\lambda_2^{2} + a_1 \lambda_2 + c_1) e^{\lambda_2 t} + C_3 (\lambda_3^{2} + a_1 \lambda_3 + c_1) e^{\lambda_3 t} + C_4 (\lambda_4^{2} + a_1 \lambda_4 + c_1) e^{\lambda_4 t}

    

## _linear_2eq_order2_type4#assign:peq1 {lead}
The particular solution is assumed to be (Ra+I*Ca)*exp(I*w*t) and
(Rb+I*Cb)*exp(I*w*t) for x(t) and y(t) respectively

## _linear_2eq_order2_type4#assign:psol {lead}
FIXME: solve for what in what?  Ra, Rb, etc I guess
but then psol not used for anything?

## _linear_2eq_order2_type5 {doc}

    The equation which come under this category are

    .. math:: x'' = a (t y' - y)

    .. math:: y'' = b (t x' - x)

    The transformation

    .. math:: u = t x' - x, b = t y' - y

    leads to the first-order system

    .. math:: u' = atv, v' = btu

    The general solution of this system is given by

    If `ab > 0`:

    .. math:: u = C_1 a e^{\frac{1}{2} \sqrt{ab} t^2} + C_2 a e^{-\frac{1}{2} \sqrt{ab} t^2}

    .. math:: v = C_1 \sqrt{ab} e^{\frac{1}{2} \sqrt{ab} t^2} - C_2 \sqrt{ab} e^{-\frac{1}{2} \sqrt{ab} t^2}

    If `ab < 0`:

    .. math:: u = C_1 a \cos(\frac{1}{2} \sqrt{\left|ab\right|} t^2) + C_2 a \sin(-\frac{1}{2} \sqrt{\left|ab\right|} t^2)

    .. math:: v = C_1 \sqrt{\left|ab\right|} \sin(\frac{1}{2} \sqrt{\left|ab\right|} t^2) + C_2 \sqrt{\left|ab\right|} \cos(-\frac{1}{2} \sqrt{\left|ab\right|} t^2)

    where `C_1` and `C_2` are arbitrary constants. On substituting the value of `u` and `v`
    in above equations and integrating the resulting expressions, the general solution will become

    .. math:: x = C_3 t + t \int \frac{u}{t^2} \,dt, y = C_4 t + t \int \frac{u}{t^2} \,dt

    where `C_3` and `C_4` are arbitrary constants.

    

## _linear_2eq_order2_type6 {doc}

    The equations are

    .. math:: x'' = f(t) (a_1 x + b_1 y)

    .. math:: y'' = f(t) (a_2 x + b_2 y)

    If `k_1` and `k_2` are roots of the quadratic equation

    .. math:: k^2 - (a_1 + b_2) k + a_1 b_2 - a_2 b_1 = 0

    Then by multiplying appropriate constants and adding together original equations
    we obtain two independent equations:

    .. math:: z_1'' = k_1 f(t) z_1, z_1 = a_2 x + (k_1 - a_1) y

    .. math:: z_2'' = k_2 f(t) z_2, z_2 = a_2 x + (k_2 - a_1) y

    Solving the equations will give the values of `x` and `y` after obtaining the value
    of `z_1` and `z_2` by solving the differential equation and substituting the result.

    

## _linear_2eq_order2_type7 {doc}

    The equations are given as

    .. math:: x'' = f(t) (a_1 x' + b_1 y')

    .. math:: y'' = f(t) (a_2 x' + b_2 y')

    If `k_1` and 'k_2` are roots of the quadratic equation

    .. math:: k^2 - (a_1 + b_2) k + a_1 b_2 - a_2 b_1 = 0

    Then the system can be reduced by adding together the two equations multiplied
    by appropriate constants give following two independent equations:

    .. math:: z_1'' = k_1 f(t) z_1', z_1 = a_2 x + (k_1 - a_1) y

    .. math:: z_2'' = k_2 f(t) z_2', z_2 = a_2 x + (k_2 - a_1) y

    Integrating these and returning to the original variables, one arrives at a linear
    algebraic system for the unknowns `x` and `y`:

    .. math:: a_2 x + (k_1 - a_1) y = C_1 \int e^{k_1 F(t)} \,dt + C_2

    .. math:: a_2 x + (k_2 - a_1) y = C_3 \int e^{k_2 F(t)} \,dt + C_4

    where `C_1,...,C_4` are arbitrary constants and `F(t) = \int f(t) \,dt`

    

## _linear_2eq_order2_type8 {doc}

    The equation of this category are

    .. math:: x'' = a f(t) (t y' - y)

    .. math:: y'' = b f(t) (t x' - x)

    The transformation

    .. math:: u = t x' - x, v = t y' - y

    leads to the system of first-order equations

    .. math:: u' = a t f(t) v, v' = b t f(t) u

    The general solution of this system has the form

    If `ab > 0`:

    .. math:: u = C_1 a e^{\sqrt{ab} \int t f(t) \,dt} + C_2 a e^{-\sqrt{ab} \int t f(t) \,dt}

    .. math:: v = C_1 \sqrt{ab} e^{\sqrt{ab} \int t f(t) \,dt} - C_2 \sqrt{ab} e^{-\sqrt{ab} \int t f(t) \,dt}

    If `ab < 0`:

    .. math:: u = C_1 a \cos(\sqrt{\left|ab\right|} \int t f(t) \,dt) + C_2 a \sin(-\sqrt{\left|ab\right|} \int t f(t) \,dt)

    .. math:: v = C_1 \sqrt{\left|ab\right|} \sin(\sqrt{\left|ab\right|} \int t f(t) \,dt) + C_2 \sqrt{\left|ab\right|} \cos(-\sqrt{\left|ab\right|} \int t f(t) \,dt)

    where `C_1` and `C_2` are arbitrary constants. On substituting the value of `u` and `v`
    in above equations and integrating the resulting expressions, the general solution will become

    .. math:: x = C_3 t + t \int \frac{u}{t^2} \,dt, y = C_4 t + t \int \frac{u}{t^2} \,dt

    where `C_3` and `C_4` are arbitrary constants.

    

## _linear_2eq_order2_type9 {doc}

    .. math:: t^2 x'' + a_1 t x' + b_1 t y' + c_1 x + d_1 y = 0

    .. math:: t^2 y'' + a_2 t x' + b_2 t y' + c_2 x + d_2 y = 0

    These system of equations are euler type.

    The substitution of `t = \sigma e^{\tau} (\sigma \neq 0)` leads to the system of constant
    coefficient linear differential equations

    .. math:: x'' + (a_1 - 1) x' + b_1 y' + c_1 x + d_1 y = 0

    .. math:: y'' + a_2 x' + (b_2 - 1) y' + c_2 x + d_2 y = 0

    The general solution of the homogeneous system of differential equations is determined
    by a linear combination of linearly independent particular solutions determined by
    the method of undetermined coefficients in the form of exponentials

    .. math:: x = A e^{\lambda t}, y = B e^{\lambda t}

    On substituting these expressions into the original system and collecting the
    coefficients of the unknown `A` and `B`, one obtains

    .. math:: (\lambda^{2} + (a_1 - 1) \lambda + c_1) A + (b_1 \lambda + d_1) B = 0

    .. math:: (a_2 \lambda + c_2) A + (\lambda^{2} + (b_2 - 1) \lambda + d_2) B = 0

    The determinant of this system must vanish for nontrivial solutions A, B to exist.
    This requirement results in the following characteristic equation for `\lambda`

    .. math:: (\lambda^2 + (a_1 - 1) \lambda + c_1) (\lambda^2 + (b_2 - 1) \lambda + d_2) - (b_1 \lambda + d_1) (a_2 \lambda + c_2) = 0

    If all roots `k_1,...,k_4` of this equation are distinct, the general solution of the original
    system of the differential equations has the form

    .. math:: x = C_1 (b_1 \lambda_1 + d_1) e^{\lambda_1 t} - C_2 (b_1 \lambda_2 + d_1) e^{\lambda_2 t} - C_3 (b_1 \lambda_3 + d_1) e^{\lambda_3 t} - C_4 (b_1 \lambda_4 + d_1) e^{\lambda_4 t}

    .. math:: y = C_1 (\lambda_1^{2} + (a_1 - 1) \lambda_1 + c_1) e^{\lambda_1 t} + C_2 (\lambda_2^{2} + (a_1 - 1) \lambda_2 + c_1) e^{\lambda_2 t} + C_3 (\lambda_3^{2} + (a_1 - 1) \lambda_3 + c_1) e^{\lambda_3 t} + C_4 (\lambda_4^{2} + (a_1 - 1) \lambda_4 + c_1) e^{\lambda_4 t}

    

## _linear_2eq_order2_type10 {doc}

    The equation of this category are

    .. math:: (\alpha t^2 + \beta t + \gamma)^{2} x'' = ax + by

    .. math:: (\alpha t^2 + \beta t + \gamma)^{2} y'' = cx + dy

    The transformation

    .. math:: \tau = \int \frac{1}{\alpha t^2 + \beta t + \gamma} \,dt , u = \frac{x}{\sqrt{\left|\alpha t^2 + \beta t + \gamma\right|}} , v = \frac{y}{\sqrt{\left|\alpha t^2 + \beta t + \gamma\right|}}

    leads to a constant coefficient linear system of equations

    .. math:: u'' = (a - \alpha \gamma + \frac{1}{4} \beta^{2}) u + b v

    .. math:: v'' = c u + (d - \alpha \gamma + \frac{1}{4} \beta^{2}) v

    These system of equations obtained can be solved by type1 of System of two
    constant-coefficient second-order linear homogeneous differential equations.

    

## _linear_2eq_order2_type11 {doc}

    The equations which comes under this type are

    .. math:: x'' = f(t) (t x' - x) + g(t) (t y' - y)

    .. math:: y'' = h(t) (t x' - x) + p(t) (t y' - y)

    The transformation

    .. math:: u = t x' - x, v = t y' - y

    leads to the linear system of first-order equations

    .. math:: u' = t f(t) u + t g(t) v, v' = t h(t) u + t p(t) v

    On substituting the value of `u` and `v` in transformed equation gives value of `x` and `y` as

    .. math:: x = C_3 t + t \int \frac{u}{t^2} \,dt , y = C_4 t + t \int \frac{v}{t^2} \,dt.

    where `C_3` and `C_4` are arbitrary constants.

    

## sysode_linear_3eq_order1#assign:r['a1'] {lead}
for equations:
  Eq(g1*diff(x(t),t), a1*x(t)+b1*y(t)+c1*z(t)+d1),
  Eq(g2*diff(y(t),t), a2*x(t)+b2*y(t)+c2*z(t)+d2), and
  Eq(g3*diff(z(t),t), a3*x(t)+b3*y(t)+c3*z(t)+d3)

## _linear_3eq_order1_type1 {doc}

    .. math:: x' = ax

    .. math:: y' = bx + cy

    .. math:: z' = dx + ky + pz

    Solution of such equations are forward substitution. Solving first equations
    gives the value of `x`, substituting it in second and third equation and
    solving second equation gives `y` and similarly substituting `y` in third
    equation give `z`.

    .. math:: x = C_1 e^{at}

    .. math:: y = \frac{b C_1}{a - c} e^{at} + C_2 e^{ct}

    .. math:: z = \frac{C_1}{a - p} (d + \frac{bk}{a - c}) e^{at} + \frac{k C_2}{c - p} e^{ct} + C_3 e^{pt}

    where `C_1, C_2` and `C_3` are arbitrary constants.

    

## _linear_3eq_order1_type2 {doc}

    The equations of this type are

    .. math:: x' = cy - bz

    .. math:: y' = az - cx

    .. math:: z' = bx - ay

    1. First integral:

    .. math:: ax + by + cz = A             \qquad - (1)

    .. math:: x^2 + y^2 + z^2 = B^2        \qquad - (2)

    where `A` and `B` are arbitrary constants. It follows from these integrals
    that the integral lines are circles formed by the intersection of the planes
    `(1)` and sphere `(2)`

    2. Solution:

    .. math:: x = a C_0 + k C_1 \cos(kt) + (c C_2 - b C_3) \sin(kt)

    .. math:: y = b C_0 + k C_2 \cos(kt) + (a C_2 - c C_3) \sin(kt)

    .. math:: z = c C_0 + k C_3 \cos(kt) + (b C_2 - a C_3) \sin(kt)

    where `k = \sqrt{a^2 + b^2 + c^2}` and the four constants of integration,
    `C_1,...,C_4` are constrained by a single relation,

    .. math:: a C_1 + b C_2 + c C_3 = 0

    

## _linear_3eq_order1_type3 {doc}

    Equations of this system of ODEs

    .. math:: a x' = bc (y - z)

    .. math:: b y' = ac (z - x)

    .. math:: c z' = ab (x - y)

    1. First integral:

    .. math:: a^2 x + b^2 y + c^2 z = A

    where A is an arbitrary constant. It follows that the integral lines are plane curves.

    2. Solution:

    .. math:: x = C_0 + k C_1 \cos(kt) + a^{-1} bc (C_2 - C_3) \sin(kt)

    .. math:: y = C_0 + k C_2 \cos(kt) + a b^{-1} c (C_3 - C_1) \sin(kt)

    .. math:: z = C_0 + k C_3 \cos(kt) + ab c^{-1} (C_1 - C_2) \sin(kt)

    where `k = \sqrt{a^2 + b^2 + c^2}` and the four constants of integration,
    `C_1,...,C_4` are constrained by a single relation

    .. math:: a^2 C_1 + b^2 C_2 + c^2 C_3 = 0

    

## _linear_3eq_order1_type4 {doc}

    Equations:

    .. math:: x' = (a_1 f(t) + g(t)) x + a_2 f(t) y + a_3 f(t) z

    .. math:: y' = b_1 f(t) x + (b_2 f(t) + g(t)) y + b_3 f(t) z

    .. math:: z' = c_1 f(t) x + c_2 f(t) y + (c_3 f(t) + g(t)) z

    The transformation

    .. math:: x = e^{\int g(t) \,dt} u, y = e^{\int g(t) \,dt} v, z = e^{\int g(t) \,dt} w, \tau = \int f(t) \,dt

    leads to the system of constant coefficient linear differential equations

    .. math:: u' = a_1 u + a_2 v + a_3 w

    .. math:: v' = b_1 u + b_2 v + b_3 w

    .. math:: w' = c_1 u + c_2 v + c_3 w

    These system of equations are solved by homogeneous linear system of constant
    coefficients of `n` equations of first order. Then substituting the value of
    `u, v` and `w` in transformed equation gives value of `x, y` and `z`.

    

## _linear_neq_order1_type1 {doc}

    System of n first-order constant-coefficient linear nonhomogeneous differential equation

    .. math:: y'_k = a_{k1} y_1 + a_{k2} y_2 +...+ a_{kn} y_n; k = 1,2,...,n

    or that can be written as `\vec{y'} = A . \vec{y}`
    where `\vec{y}` is matrix of `y_k` for `k = 1,2,...n` and `A` is a `n \times n` matrix.

    Since these equations are equivalent to a first order homogeneous linear
    differential equation. So the general solution will contain `n` linearly
    independent parts and solution will consist some type of exponential
    functions. Assuming `y = \vec{v} e^{rt}` is a solution of the system where
    `\vec{v}` is a vector of coefficients of `y_1,...,y_n`. Substituting `y` and
    `y' = r v e^{r t}` into the equation `\vec{y'} = A . \vec{y}`, we get

    .. math:: r \vec{v} e^{rt} = A \vec{v} e^{rt}

    .. math:: r \vec{v} = A \vec{v}

    where `r` comes out to be eigenvalue of `A` and vector `\vec{v}` is the eigenvector
    of `A` corresponding to `r`. There are three possibilities of eigenvalues of `A`

    - `n` distinct real eigenvalues
    - complex conjugate eigenvalues
    - eigenvalues with multiplicity `k`

    1. When all eigenvalues `r_1,..,r_n` are distinct with `n` different eigenvectors
    `v_1,...v_n` then the solution is given by

    .. math:: \vec{y} = C_1 e^{r_1 t} \vec{v_1} + C_2 e^{r_2 t} \vec{v_2} +...+ C_n e^{r_n t} \vec{v_n}

    where `C_1,C_2,...,C_n` are arbitrary constants.

    2. When some eigenvalues are complex then in order to make the solution real,
    we take a linear combination: if `r = a + bi` has an eigenvector
    `\vec{v} = \vec{w_1} + i \vec{w_2}` then to obtain real-valued solutions to
    the system, replace the complex-valued solutions `e^{rx} \vec{v}`
    with real-valued solution `e^{ax} (\vec{w_1} \cos(bx) - \vec{w_2} \sin(bx))`
    and for `r = a - bi` replace the solution `e^{-r x} \vec{v}` with
    `e^{ax} (\vec{w_1} \sin(bx) + \vec{w_2} \cos(bx))`

    3. If some eigenvalues are repeated. Then we get fewer than `n` linearly
    independent eigenvectors, we miss some of the solutions and need to
    construct the missing ones. We do this via generalized eigenvectors, vectors
    which are not eigenvectors but are close enough that we can use to write
    down the remaining solutions. For a eigenvalue `r` with eigenvector `\vec{w}`
    we obtain `\vec{w_2},...,\vec{w_k}` using

    .. math:: (A - r I) . \vec{w_2} = \vec{w}

    .. math:: (A - r I) . \vec{w_3} = \vec{w_2}

    .. math:: \vdots

    .. math:: (A - r I) . \vec{w_k} = \vec{w_{k-1}}

    Then the solutions to the system for the eigenspace are `e^{rt} [\vec{w}],
    e^{rt} [t \vec{w} + \vec{w_2}], e^{rt} [\frac{t^2}{2} \vec{w} + t \vec{w_2} + \vec{w_3}],
    ...,e^{rt} [\frac{t^{k-1}}{(k-1)!} \vec{w} + \frac{t^{k-2}}{(k-2)!} \vec{w_2} +...+ t \vec{w_{k-1}}
    + \vec{w_k}]`

    So, If `\vec{y_1},...,\vec{y_n}` are `n` solution of obtained from three
    categories of `A`, then general solution to the system `\vec{y'} = A . \vec{y}`

    .. math:: \vec{y} = C_1 \vec{y_1} + C_2 \vec{y_2} + \cdots + C_n \vec{y_n}

    

## _linear_neq_order1_type1#for:evects in evector/if:evects[0] not in conjugate_root/if:len(evects[2])!=evects[1] {lead}
If number of column of an eigenvector is not equal to the multiplicity
of its eigenvalue then the legt eigenvectors are calculated

## _nonlinear_2eq_order1_type1 {doc}

    Equations:

    .. math:: x' = x^n F(x,y)

    .. math:: y' = g(y) F(x,y)

    Solution:

    .. math:: x = \varphi(y), \int \frac{1}{g(y) F(\varphi(y),y)} \,dy = t + C_2

    where

    if `n \neq 1`

    .. math:: \varphi = [C_1 + (1-n) \int \frac{1}{g(y)} \,dy]^{\frac{1}{1-n}}

    if `n = 1`

    .. math:: \varphi = C_1 e^{\int \frac{1}{g(y)} \,dy}

    where `C_1` and `C_2` are arbitrary constants.

    

## _nonlinear_2eq_order1_type2 {doc}

    Equations:

    .. math:: x' = e^{\lambda x} F(x,y)

    .. math:: y' = g(y) F(x,y)

    Solution:

    .. math:: x = \varphi(y), \int \frac{1}{g(y) F(\varphi(y),y)} \,dy = t + C_2

    where

    if `\lambda \neq 0`

    .. math:: \varphi = -\frac{1}{\lambda} log(C_1 - \lambda \int \frac{1}{g(y)} \,dy)

    if `\lambda = 0`

    .. math:: \varphi = C_1 + \int \frac{1}{g(y)} \,dy

    where `C_1` and `C_2` are arbitrary constants.

    

## _nonlinear_2eq_order1_type3 {doc}

    Autonomous system of general form

    .. math:: x' = F(x,y)

    .. math:: y' = G(x,y)

    Assuming `y = y(x, C_1)` where `C_1` is an arbitrary constant is the general
    solution of the first-order equation

    .. math:: F(x,y) y'_x = G(x,y)

    Then the general solution of the original system of equations has the form

    .. math:: \int \frac{1}{F(x,y(x,C_1))} \,dx = t + C_1

    

## _nonlinear_2eq_order1_type4 {doc}

    Equation:

    .. math:: x' = f_1(x) g_1(y) \phi(x,y,t)

    .. math:: y' = f_2(x) g_2(y) \phi(x,y,t)

    First integral:

    .. math:: \int \frac{f_2(x)}{f_1(x)} \,dx - \int \frac{g_1(y)}{g_2(y)} \,dy = C

    where `C` is an arbitrary constant.

    On solving the first integral for `x` (resp., `y` ) and on substituting the
    resulting expression into either equation of the original solution, one
    arrives at a first-order equation for determining `y` (resp., `x` ).

    

## _nonlinear_2eq_order1_type5 {doc}

    Clairaut system of ODEs

    .. math:: x = t x' + F(x',y')

    .. math:: y = t y' + G(x',y')

    The following are solutions of the system

    `(i)` straight lines:

    .. math:: x = C_1 t + F(C_1, C_2), y = C_2 t + G(C_1, C_2)

    where `C_1` and `C_2` are arbitrary constants;

    `(ii)` envelopes of the above lines;

    `(iii)` continuously differentiable lines made up from segments of the lines
    `(i)` and `(ii)`.

    

## _nonlinear_3eq_order1_type1 {doc}

    Equations:

    .. math:: a x' = (b - c) y z, \enspace b y' = (c - a) z x, \enspace c z' = (a - b) x y

    First Integrals:

    .. math:: a x^{2} + b y^{2} + c z^{2} = C_1

    .. math:: a^{2} x^{2} + b^{2} y^{2} + c^{2} z^{2} = C_2

    where `C_1` and `C_2` are arbitrary constants. On solving the integrals for `y` and
    `z` and on substituting the resulting expressions into the first equation of the
    system, we arrives at a separable first-order equation on `x`. Similarly doing that
    for other two equations, we will arrive at first order equation on `y` and `z` too.

    References
    ==========
    -http://eqworld.ipmnet.ru/en/solutions/sysode/sode0401.pdf

    

## _nonlinear_3eq_order1_type2 {doc}

    Equations:

    .. math:: a x' = (b - c) y z f(x, y, z, t)

    .. math:: b y' = (c - a) z x f(x, y, z, t)

    .. math:: c z' = (a - b) x y f(x, y, z, t)

    First Integrals:

    .. math:: a x^{2} + b y^{2} + c z^{2} = C_1

    .. math:: a^{2} x^{2} + b^{2} y^{2} + c^{2} z^{2} = C_2

    where `C_1` and `C_2` are arbitrary constants. On solving the integrals for `y` and
    `z` and on substituting the resulting expressions into the first equation of the
    system, we arrives at a first-order differential equations on `x`. Similarly doing
    that for other two equations we will arrive at first order equation on `y` and `z`.

    References
    ==========
    -http://eqworld.ipmnet.ru/en/solutions/sysode/sode0402.pdf

    

## _nonlinear_3eq_order1_type3 {doc}

    Equations:

    .. math:: x' = c F_2 - b F_3, \enspace y' = a F_3 - c F_1, \enspace z' = b F_1 - a F_2

    where `F_n = F_n(x, y, z, t)`.

    1. First Integral:

    .. math:: a x + b y + c z = C_1,

    where C is an arbitrary constant.

    2. If we assume function `F_n` to be independent of `t`,i.e, `F_n` = `F_n (x, y, z)`
    Then, on eliminating `t` and `z` from the first two equation of the system, one
    arrives at the first-order equation

    .. math:: \frac{dy}{dx} = \frac{a F_3 (x, y, z) - c F_1 (x, y, z)}{c F_2 (x, y, z) -
                b F_3 (x, y, z)}

    where `z = \frac{1}{c} (C_1 - a x - b y)`

    References
    ==========
    -http://eqworld.ipmnet.ru/en/solutions/sysode/sode0404.pdf

    

## _nonlinear_3eq_order1_type4 {doc}

    Equations:

    .. math:: x' = c z F_2 - b y F_3, \enspace y' = a x F_3 - c z F_1, \enspace z' = b y F_1 - a x F_2

    where `F_n = F_n (x, y, z, t)`

    1. First integral:

    .. math:: a x^{2} + b y^{2} + c z^{2} = C_1

    where `C` is an arbitrary constant.

    2. Assuming the function `F_n` is independent of `t`: `F_n = F_n (x, y, z)`. Then on
    eliminating `t` and `z` from the first two equations of the system, one arrives at
    the first-order equation

    .. math:: \frac{dy}{dx} = \frac{a x F_3 (x, y, z) - c z F_1 (x, y, z)}
                {c z F_2 (x, y, z) - b y F_3 (x, y, z)}

    where `z = \pm \sqrt{\frac{1}{c} (C_1 - a x^{2} - b y^{2})}`

    References
    ==========
    -http://eqworld.ipmnet.ru/en/solutions/sysode/sode0405.pdf

    

## _nonlinear_3eq_order1_type5 {doc}

    .. math:: x' = x (c F_2 - b F_3), \enspace y' = y (a F_3 - c F_1), \enspace z' = z (b F_1 - a F_2)

    where `F_n = F_n (x, y, z, t)` and are arbitrary functions.

    First Integral:

    .. math:: \left|x\right|^{a} \left|y\right|^{b} \left|z\right|^{c} = C_1

    where `C` is an arbitrary constant. If the function `F_n` is independent of `t`,
    then, by eliminating `t` and `z` from the first two equations of the system, one
    arrives at a first-order equation.

    References
    ==========
    -http://eqworld.ipmnet.ru/en/solutions/sysode/sode0406.pdf

    
