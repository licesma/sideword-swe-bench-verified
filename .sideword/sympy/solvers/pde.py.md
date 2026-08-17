---
style: plain
---

## <module> {doc}

This module contains pdsolve() and different helper functions that it
uses. It is heavily inspired by the ode module and hence the basic
infrastructure remains the same.

**Functions in this module**

    These are the user functions in this module:

    - pdsolve()     - Solves PDE's
    - classify_pde() - Classifies PDEs into possible hints for dsolve().
    - pde_separate() - Separate variables in partial differential equation either by
                       additive or multiplicative separation approach.

    These are the helper functions in this module:

    - pde_separate_add() - Helper function for searching additive separable solutions.
    - pde_separate_mul() - Helper function for searching multiplicative
                           separable solutions.

**Currently implemented solver methods**

The following methods are implemented for solving partial differential
equations.  See the docstrings of the various pde_hint() functions for
more information on each (run help(pde)):

  - 1st order linear homogeneous partial differential equations
    with constant coefficients.
  - 1st order linear general partial differential equations
    with constant coefficients.
  - 1st order linear partial differential equations with
    variable coefficients.



## pdsolve#assign:hints {lead}
See the docstring of _desolve for more details.

## pdsolve#if:all_/assign:pdedict {lead}
TODO : 'best' hint should be implemented when adequate
number of hints are added.

## _helper_simplify {doc}
Helper function of pdsolve that calls the respective
    pde functions to solve for the partial differential
    equations. This minimizes the computation in
    calling _desolve multiple times.
    

## _handle_Integral {doc}

    Converts a solution with integrals in it into an actual solution.

    Simplifies the integral mainly using doit()
    

## classify_pde#assign:order {lead}
TODO : For now pde.py uses support offered by the ode_order function
to find the order with respect to a multi-variable function. An
improvement could be to classify the order of the PDE on the basis of
individual variables.

## classify_pde#assign:matching_hints {lead}
hint:matchdict or hint:(tuple of matchdicts)
Also will contain "default":<default hint> and "order":order items.

## classify_pde#assign:reduced_eq {lead}
Try removing the smallest power of f(x,y)
from the highest partial derivatives of f(x,y)

## classify_pde#if:order == 1/if:r/if:not r[e]/call:r.update {lead}
\# Linear first-order homogeneous partial-differential
\# equation with constant coefficients

## classify_pde#if:order == 1/if:r/if:not r[e]/else/if:r[b]**2 + r[c]**2 != 0/call:r.update {lead}
\# Linear first-order general partial-differential
\# equation with constant coefficients

## classify_pde#assign:retlist {lead}
Order keys based on allhints.

## classify_pde#if:dict/assign:matching_hints["default"] {lead}
Dictionaries are ordered arbitrarily, so make note of which
hint would come first for pdsolve().  Use an ordered dict in Py 3.

## checkpdesol#if:not isinstance(pde, Equality) {lead}
Converting the pde into an equation

## checkpdesol#if:func is None {lead}
If no function is given, try finding the function present.

## checkpdesol#if:is_sequence(sol, set) {lead}
If the given solution is in the form of a list or a set
then return a list or set of tuples.

## checkpdesol#if:not isinstance(sol, Equality) {lead}
Convert solution into an equation

## checkpdesol#assign:solved {lead}
Try solving for the function

## checkpdesol#if:sol.lhs == func {lead}
try direct substitution of the solution into the PDE and simplify

## pde_1st_linear_constant_coeff_homogeneous#assign:f {lead}
TODO : For now homogeneous first order linear PDE's having
two variables are implemented. Once there is support for
solving systems of ODE's, this can be extended to n variables.

## pde_1st_linear_constant_coeff#assign:xi, eta {lead}
TODO : For now homogeneous first order linear PDE's having
two variables are implemented. Once there is support for
solving systems of ODE's, this can be extended to n variables.

## pde_1st_linear_constant_coeff#assign:genterm {lead}
Integral should remain as it is in terms of xi,
doit() should be done in _handle_Integral.

## pde_1st_linear_variable_coeff#if:not d/if:not (b and c) {lead}
To deal with cases like b*ux = e or c*uy = e

## pde_1st_linear_variable_coeff#if:not c/assign:plode {lead}
To deal with cases when c is 0, a simpler method is used.
The PDE reduces to b*(u.diff(x)) + d*u = e, which is a linear ODE in x

## pde_1st_linear_variable_coeff#if:not b/assign:plode {lead}
To deal with cases when b is 0, a simpler method is used.
The PDE reduces to c*(u.diff(y)) + d*u = e, which is a linear ODE in y

## _simplify_variable_coeff {doc}

    Helper function to replace constants by functions in 1st_linear_variable_coeff
    

## pde_separate#assign:orig_args {lead}
Handle arguments

## pde_separate#if:len(subs_args) != len(orig_args) {lead}
Check whether variables match

## pde_separate#if:has_dups(subs_args) {lead}
Check for duplicate arguments like  [X(x), u(x, y)]

## pde_separate#if:set(orig_args) != set(subs_args) {lead}
Check whether the variables match

## pde_separate#assign:result {lead}
Substitute original function with separated...

## pde_separate#if:not do_add {lead}
Divide by terms when doing multiplicative separation

## _separate {doc}
Separate expression into two parts based on dependencies of variables.

## _separate#assign:terms {lead}
FIRST PASS
Extract derivatives depending our separable variable...

## _separate#assign:div~1 {lead}
Find the factor that we need to divide by

## _separate#for:term in terms/if:sep.has(*others) {lead}
Failed?

## _separate#if:len(div) > 0 {lead}
FIXME: Find lcm() of all the divisors and divide with it, instead of
current hack :(
https://github.com/sympy/sympy/issues/4597

## _separate#if:len(div) > 0/assign:eq {lead}
double sum required or some tests will fail

## _separate#assign:div~2 {lead}
SECOND PASS - separate the derivatives

## _separate#for:term in eq.args~2/if:not term.has(*others) {lead}
Check, whether we have already term with independent variable...

## _separate#for:term in eq.args~2/assign:temp, sep {lead}
...otherwise, try to separate

## _separate#for:term in eq.args~2/if:sep.has(*others) {lead}
Failed?

## _separate#for:term in eq.args~2/call:div.add {lead}
Extract the divisors

## _separate#assign:fulldiv {lead}
Do the division

## _separate#if:lhs.has(*others) or rhs.has(dep) {lead}
...and check whether we were successful :)
