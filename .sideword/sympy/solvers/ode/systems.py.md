---
style: plain
---

## ODEOrderError {doc}
Raised by linear_ode_to_matrix if the system has the wrong order

## ODENonlinearError {doc}
Raised by linear_ode_to_matrix if the system is nonlinear

## simpsol {doc}
Simplify solutions from dsolve_system.

## simpsol.simprhs {lead}
The parameter sol is the solution as returned by dsolve (list of Eq).

The parameters wrt1 and wrt2 are lists of symbols to be collected for
with those in wrt1 being collected for first. This allows for collecting
on any factors involving the independent variable before collecting on
the integration constants or vice versa using e.g.:

    sol = simpsol(sol, [t], [C1, C2])  # t first, constants after
    sol = simpsol(sol, [C1, C2], [t])  # constants first, t after

If doit=True (default) then simpsol will begin by evaluating any
unevaluated integrals. Since many integrals will appear multiple times
in the solutions this is done intelligently by computing each integral
only once.

The strategy is to first perform simple cancellation with factor_terms
and then multiply out all brackets with expand_mul. This gives an Add
with many terms.

We split each term into two multiplicative factors dep and coeff where
all factors that involve wrt1 are in dep and any constant factors are in
coeff e.g.
        sqrt(2)*C1*exp(t) -> ( exp(t), sqrt(2)*C1 )

The dep factors are simplified using powsimp to combine expanded
exponential factors e.g.
             exp(a*t)*exp(b*t) -> exp(t*(a+b))

We then collect coefficients for all terms having the same (simplified)
dep. The coefficients are then simplified using together and ratsimp and
lastly by recursively applying the same transformation to the
coefficients to collect on wrt2.

Finally the result is recombined into an Add and signsimp is used to
normalise any minus signs.

## simpsol.simprhs {doc}
Simplify the rhs of an ODE solution

## simpsol.simp_coeff_dep {doc}
Split rhs into terms, split terms into dep and coeff and collect on dep

## simpsol.simp_coeff_dep#for:term in terms/assign:dep {lead}
Collect together the coefficients for terms that have the same
dependence on wrt1 (after dep is normalised using simpdep).

## simpsol.simp_coeff_dep#for:term in terms/if:dep is not S.One {lead}
See if the dependence on t cancels out...

## simpsol.simp_coeff_dep#assign:termpairs {lead}
Apply the method recursively to the coefficients but this time
collecting on wrt2 rather than wrt2.

## simpsol.simpdep {doc}
Normalise factors involving t with powsimp and recombine exp

## simpsol.simpdep.canonicalise#assign:a {lead}
Using factor_terms here isn't quite right because it leads to things
like exp(t*(1+t)) that we don't want. We do want to cancel factors
and pull out a common denominator but ideally the numerator would be
expressed as a standard form polynomial in t so we expand_mul
and collect afterwards.

## simpsol.simpcoeff {doc}
Bring to a common fraction and cancel with ratsimp

## simpsol.simpcoeff#if:coeff.is_polynomial()/assign:coeff {lead}
Calling ratsimp can be expensive. The main reason is to simplify
sums of terms with irrational denominators so we limit ourselves
to the case where the expression is polynomial in any symbols.
Maybe there's a better approach...

## simpsol.simpcoeff#if:wrt2 is not None {lead}
collect on secondary variables first and any remaining symbols after

## simpsol#if:doit {lead}
There are often repeated integrals. Collect unique integrals and
evaluate each once and then substitute into the final result to replace
all occurrences in each of the solution equations.

## _first_order_type5_6_subs#if:factor_terms is not None/if:isinstance(inverse, FiniteSet) and not inverse.has(Piecewise) and len(inverse) == 1 {lead}
Note: A simple way to check if a function is invertible
or not.

## linear_ode_to_matrix#for:o in range(order, -1, -1)/assign:funcs_deriv {lead}
Work from the highest derivative down

## linear_ode_to_matrix#for:o in range(order, -1, -1)/assign:rep {lead}
linear_eq_to_matrix expects a proper symbol so substitute e.g.
Derivative(x(t), t) for a Dummy.

## linear_ode_to_matrix#for:o in range(order, -1, -1)/try {lead}
Ai is the matrix for X(t).diff(t, o)
eqs is minus the remainder of the equations.

## matrix_exp_jordan_form.jordan_chains {doc}
Chains from Jordan normal form analogous to M.eigenvects().
        Returns a dict with eignevalues as keys like:
            {e1: [[v111,v112,...], [v121, v122,...]], e2:...}
        where vijk is the kth vector in the jth chain for eigenvalue i.
        

## matrix_exp_jordan_form#assign:eigenchains_iter {lead}
Needed for consistency across Python versions

## linodesolve {lead}
Note: To add a docstring example with tau

## linodesolve#assign:Cvect {lead}
constants = numbered_symbols(prefix='C', cls=Dummy, start=const_idx+1)

## _matrix_is_constant {doc}
Checks if the matrix M is independent of t or not.

## _match_second_order_type {doc}

    Works only for second order system in its canonical form.

    Type 0: Constant coefficient matrix, can be simply solved by
            introducing dummy variables.
    Type 1: When the substitution: $U = t*X' - X$ works for reducing
            the second order system to first order system.
    Type 2: When the system is of the form: $poly * X'' = A*X$ where
            $poly$ is square of a quadratic polynomial with respect to
            *t* and $A$ is a constant coefficient matrix.

    

## _second_order_subs_type1 {doc}

    For a linear, second order system of ODEs, a particular substitution.

    A system of the below form can be reduced to a linear first order system of
    ODEs:
    .. math::
        X'' = A(t) * (t*X' - X) + b(t)

    By substituting:
    .. math::  U = t*X' - X

    To get the system:
    .. math::  U' = t*(A(t)*U + b(t))

    Where $U$ is the vector of dependent variables, $X$ is the vector of dependent
    variables in `funcs` and $X'$ is the first order derivative of $X$ with respect to
    $t$. It may or may not reduce the system into linear first order system of ODEs.

    Then a check is made to determine if the system passed can be reduced or not, if
    this substitution works, then the system is reduced and its solved for the new
    substitution. After we get the solution for $U$:

    .. math::  U = a(t)

    We substitute and return the reduced system:

    .. math::
        a(t) = t*X' - X

    Parameters
    ==========

    A: Matrix
        Coefficient matrix($A(t)*t$) of the second order system of this form.
    b: Matrix
        Non-homogeneous term($b(t)$) of the system of ODEs.
    funcs: List
        List of dependent variables
    t: Symbol
        Independent variable of the system of ODEs.

    Returns
    =======

    List

    

## _second_order_subs_type2 {doc}

    Returns a second order system based on the coefficient matrix passed.

    Explanation
    ===========

    This function returns a system of second order ODE of the following form:

    .. math::
        X'' = A * X

    Here, $X$ is the vector of dependent variables, but a bit modified, $A$ is the
    coefficient matrix passed.

    Along with returning the second order system, this function also returns the new
    dependent variables with the new independent variable `t_` passed.

    Parameters
    ==========

    A: Matrix
        Coefficient matrix of the system
    funcs: List
        List of old dependent variables
    t_: Symbol
        New independent variable

    Returns
    =======

    List, List

    

## _classify_linear_system {doc}

    Returns a dictionary with details of the eqs if the system passed is linear
    and can be classified by this function else returns None

    Explanation
    ===========

    This function takes the eqs, converts it into a form Ax = b where x is a vector of terms
    containing dependent variables and their derivatives till their maximum order. If it is
    possible to convert eqs into Ax = b, then all the equations in eqs are linear otherwise
    they are non-linear.

    To check if the equations are constant coefficient, we need to check if all the terms in
    A obtained above are constant or not.

    To check if the equations are homogeneous or not, we need to check if b is a zero matrix
    or not.

    Parameters
    ==========

    eqs: List
        List of ODEs
    funcs: List
        List of dependent variables
    t: Symbol
        Independent variable of the equations in eqs
    is_canon: Boolean
        If True, then this function will not try to get the
        system in canonical form. Default value is False

    Returns
    =======

    match = {
        'no_of_equation': len(eqs),
        'eq': eqs,
        'func': funcs,
        'order': order,
        'is_linear': is_linear,
        'is_constant': is_constant,
        'is_homogeneous': is_homogeneous,
    }

    Dict or list of Dicts or None
        Dict with values for keys:
            1. no_of_equation: Number of equations
            2. eq: The set of equations
            3. func: List of dependent variables
            4. order: A dictionary that gives the order of the
                      dependent variable in eqs
            5. is_linear: Boolean value indicating if the set of
                          equations are linear or not.
            6. is_constant: Boolean value indicating if the set of
                          equations have constant coefficients or not.
            7. is_homogeneous: Boolean value indicating if the set of
                          equations are homogeneous or not.
            8. commutative_antiderivative: Antiderivative of the coefficient
                          matrix if the coefficient matrix is non-constant
                          and commutative with its antiderivative. This key
                          may or may not exist.
            9. is_general: Boolean value indicating if the system of ODEs is
                           solvable using one of the general case solvers or not.
            10. rhs: rhs of the non-homogeneous system of ODEs in Matrix form. This
                     key may or may not exist.
            11. is_higher_order: True if the system passed has an order greater than 1.
                                 This key may or may not exist.
            12. is_second_order: True if the system passed is a second order ODE. This
                                 key may or may not exist.
        This Dict is the answer returned if the eqs are linear and constant
        coefficient. Otherwise, None is returned.

    

## _classify_linear_system#if:len(funcs) != len(eqs) {lead~1}
Error for i == 0 can be added but isn't for now

## _classify_linear_system#if:len(funcs) != len(eqs) {lead~2}
Check for len(funcs) == len(eqs)

## _classify_linear_system#for:func in funcs {lead}
ValueError when functions have more than one arguments

## _classify_linear_system#assign:order {lead}
Getting the func_dict and order using the helper
function

## _classify_linear_system#try {lead~1}
Not adding the check if the len(func.args) for
every func in funcs is 1

## _classify_linear_system#try {lead~2}
Linearity check

## _classify_linear_system#try/except:ODENonlinearError {lead}
When the system of ODEs is non-linear, an ODENonlinearError is raised.
This function catches the error and None is returned.

## _classify_linear_system#assign:is_homogeneous {lead}
Homogeneous check

## _classify_linear_system#assign:match {lead}
Is general key is used to identify if the system of ODEs can be solved by
one of the general case solvers or not.

## _classify_linear_system#if:not is_higher_order {lead}
The match['is_linear'] check will be added in the future when this
function becomes ready to deal with non-linear systems of ODEs

## _classify_linear_system#if:not is_higher_order/assign:is_constant {lead}
Constant coefficient check

## _classify_linear_system#if:not is_higher_order/else/if:match['type_of_equation'] == "type0" and not is_constant {lead}
If system is constant, then no need to check if its in euler
form or not. It will be easier and faster to directly proceed
to solve it.

## _component_division#assign:eqsmap, eqsorig {lead}
Assuming that each eq in eqs is in canonical form,
that is, [f(x).diff(x) = .., g(x).diff(x) = .., etc]
and that the system passed is in its first order

## _linear_ode_solver {lead}
Returns: List of equations

## _linear_ode_solver#assign:B {lead}
Note: To make B None when the matrix has constant
coefficient

## _higher_order_ode_solver#try {lead}
NotImplementedError may be raised when the system may be actually
solvable if it can be just divided into sub-systems

## _higher_order_ode_solver#if:sol is None~1 {lead}
Dividing the system only when it becomes essential

## _strong_component_solver {lead}
Returns: List of equations or None
If None is returned by this solver, then the system
of ODEs cannot be solved directly by dsolve_system.

## _strong_component_solver#if:match {lead}
Assuming that we can't get an implicit system
since we are already canonical equations from
dsolve_system

## _strong_component_solver#if:match/if:sol is None and len(eqs) == 1 {lead}
Note: For now, only linear systems are handled by this function
hence, the match condition is added. This can be removed later.

## _strong_component_solver#if:match/if:sol is None and len(eqs) == 1 {post}
To add non-linear case here in future

## _weak_component_solver {lead}
Returns: List of Equations(a solution)

## _weak_component_solver#assign:eqs {lead}
We will divide the systems into sccs
only when the wcc cannot be solved as
a whole

## _weak_component_solver#for:j, scc in enumerate(wcc)/assign:comp_eqs {lead}
Substituting solutions for the dependent
variables solved in previous SCC, if any solved.

## _weak_component_solver#for:j, scc in enumerate(wcc)/assign:sol {lead}
scc_sol: List of equations
scc_sol is a solution

## _component_solver {lead}
Returns: List of Equations(a solution)

## _component_solver#for:wcc in components/assign:sol {lead}
wcc_sol: List of Equations

## _component_solver#return {lead}
sol: List of Equations

## _second_order_to_first_order {doc}

    Expects the system to be in second order and in canonical form

    Explanation
    ===========

    Reduces a second order system into a first order one depending on the type of second
    order system.
    1. "type0": If this is passed, then the system will be reduced to first order by
                introducing dummy variables.
    2. "type1": If this is passed, then a particular substitution will be used to reduce the
                the system into first order.
    3. "type2": If this is passed, then the system will be transformed with new dependent
                variables and independent variables. This transformation is a part of solving
                the corresponding system of ODEs.

    `A1` and `A0` are the coefficient matrices from the system and it is assumed that the
    second order system has the form given below:

    .. math::
        A2 * X'' = A1 * X' + A0 * X + b

    Here, $A2$ is the coefficient matrix for the vector $X''$ and $b$ is the non-homogeneous
    term.

    Default value for `b` is None but if `A1` and `A0` are passed and `b` is not passed, then the
    system will be assumed homogeneous.

    

## _higher_order_type2_to_sub_systems#if:J is None or f_t is None or not _matrix_is_constant(J, t) {lead}
Note: To add a test for this ValueError

## _higher_order_to_first_order#if:type == "type1" {lead}
Standard Cauchy Euler system

## _higher_order_to_first_order#if:type == "type2" {lead}
Systems of the form: X(n)(t) = f(t)*A*X + b
where X(n)(t) is the nth derivative of the vector of dependent variables
with respect to the independent variable and A is a constant matrix.

## _higher_order_to_first_order#if:type == "type2"/return/arg:J {post}
Note: To be changed to this after doit option is disabled for default cases
new_sysorder = _get_func_order(new_eqs, new_funcs)

return _higher_order_to_first_order(new_eqs, new_sysorder, t, funcs=new_funcs)
