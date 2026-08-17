---
style: plain
---

## <module> {doc}

This File contains helper functions for nth_linear_constant_coeff_undetermined_coefficients,
nth_linear_euler_eq_nonhomogeneous_undetermined_coefficients,
nth_linear_constant_coeff_variation_of_parameters,
and nth_linear_euler_eq_nonhomogeneous_variation_of_parameters.

All the functions in this file are used by more than one solvers so, instead of creating
instances in other classes for using them it is better to keep it here as separate helpers.



## _test_term {doc}

    Linear Euler ODEs have the form  K*x**order*diff(y(x), x, order) = F(x),
    where K is independent of x and y(x), order>= 0.
    So we need to check that for each term, coeff == K*x**order from
    some K.  We have a few cases, since coeff may have several
    different types.
    

## _get_euler_characteristic_eq_sols {doc}

    Returns the solution of homogeneous part of the linear euler ODE and
    the list of roots of characteristic equation.

    The parameter ``match_obj`` is a dict of order:coeff terms, where order is the order
    of the derivative on each term, and coeff is the coefficient of that derivative.

    

## _get_euler_characteristic_eq_sols#assign:chareq, symbol {lead}
First, set up characteristic equation.

## _get_euler_characteristic_eq_sols#assign:constants {lead}
A generator of constants

## _get_euler_characteristic_eq_sols#assign:charroots {lead}
Create a dict root: multiplicity or charroots

## _get_euler_characteristic_eq_sols#for:i, reroot, imroot in collectterms {lead}
Keep track of when to use sin or cos for nonzero imroot

## _solve_variation_of_parameters {doc}

    Helper function for the method of variation of parameters and nonhomogeneous euler eq.

    See the
    :py:meth:`~sympy.solvers.ode.single.NthLinearConstantCoeffVariationOfParameters`
    docstring for more information on this method.

    The parameter are ``match_obj`` should be a dictionary that has the following
    keys:

    ``list``
    A list of solutions to the homogeneous equation.

    ``sol``
    The general solution.

    

## _solve_variation_of_parameters#if:simplify_flag~1/assign:wr~1/arg:wr {trail}
We need much better simplification for

## _solve_variation_of_parameters#if:simplify_flag~1/assign:wr~1/arg:wr {post}
some ODEs. See issue 4662, for example.

## _solve_variation_of_parameters#if:simplify_flag~1/assign:wr~2 {lead}
To reduce commonly occurring sin(x)**2 + cos(x)**2 to 1

## _solve_variation_of_parameters#if:not wr/raise:NotImplementedError {lead}
The wronskian will be 0 iff the solutions are not linearly
independent.

## _get_const_characteristic_eq_sols {doc}

    Returns the roots of characteristic equation of constant coefficient
    linear ODE and list of collectterms which is later on used by simplification
    to use collect on solution.

    The parameter `r` is a dict of order:coeff terms, where order is the order of the
    derivative on each term, and coeff is the coefficient of that derivative.

    

## _get_const_characteristic_eq_sols#assign:chareq, symbol {lead}
First, set up characteristic equation.

## _get_const_characteristic_eq_sols#assign:chareqroots {lead}
Can't just call roots because it doesn't return rootof for unsolveable
polynomials.

## _get_const_characteristic_eq_sols#assign:charroots {lead}
Create a dict root: multiplicity or charroots

## _get_const_characteristic_eq_sols#assign:collectterms {lead}
We need to keep track of terms so we can run collect() at the end.
This is necessary for constantsimp to work properly.

## _get_const_characteristic_eq_sols#assign:conjugate_roots {trail}
used to prevent double-use of conjugate roots

## _get_const_characteristic_eq_sols#for:root in chareqroots~2 {lead}
Loop over roots in theorder provided by roots/rootof...

## _get_const_characteristic_eq_sols#for:root in chareqroots~2/if:root not in charroots {lead}
but don't repoeat multiple roots.

## _get_const_characteristic_eq_sols#for:root in chareqroots~2/for:i in range(multiplicity)/if:imroot.has(atan2) and reroot.has(atan2)/call:gensols.append {lead}
Remove this condition when re and im stop returning
circular atan2 usages.

## _get_const_characteristic_eq_sols#for:root in chareqroots~2/for:i in range(multiplicity)/if:imroot.has(atan2) and reroot.has(atan2)/else/assign:collectterms {lead}
This ordering is important

## _get_simplified_sol {lead}
Ideally these kind of simplification functions shouldn't be part of solvers.
odesimp should be improved to handle these kind of specific simplifications.

## _get_simplified_sol {doc}

    Helper function which collects the solution on
    collectterms. Ideally this should be handled by odesimp.It is used
    only when the simplify is set to True in dsolve.

    The parameter ``collectterms`` is a list of tuple (i, reroot, imroot) where `i` is
    the multiplicity of the root, reroot is real part and imroot being the imaginary part.

    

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

## _undetermined_coefficients_match.is_homogeneous_solution {doc}
 This function checks whether the given trialset contains any root
            of homogenous equation

## _undetermined_coefficients_match#if:retdict['test']/assign:temp_set {lead}
Try to generate a list of trial solutions that will have the
undetermined coefficients. Note that if any of these are not linearly
independent with any of the solutions to the homogeneous equation,
then they will need to be multiplied by sufficient x to make them so.
This function DOES NOT do that (it doesn't even look at the
homogeneous equation).

## _solve_undetermined_coefficients {doc}

    Helper function for the method of undetermined coefficients.

    See the
    :py:meth:`~sympy.solvers.ode.single.NthLinearConstantCoeffUndeterminedCoefficients`
    docstring for more information on this method.

    The parameter ``trialset`` is the set of trial functions as returned by
    ``_undetermined_coefficients_match()['trialset']``.

    The parameter ``match`` should be a dictionary that has the following
    keys:

    ``list``
    A list of solutions to the homogeneous equation.

    ``sol``
    The general solution.

    
