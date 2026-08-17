---
style: plain
---

## <module> {doc}
Formal Power Series

## rational_algorithm#assign:ds {trail}
list of diff

## rational_algorithm#for:i in range(order + 1)/if:diff.is_rational_function(x)/for:t in Add.make_args(terms)/if:not den.has(x)/else/if:isinstance(den, Mul)/assign:ind {lead}
m*(n*x - a)**j -> (n*x - a)**j

## rational_algorithm#for:i in range(order + 1)/if:diff.is_rational_function(x)/for:t in Add.make_args(terms)/if:not den.has(x)/else/assign:den, j {lead}
(n*x - a)**j -> (x - b)

## rational_algorithm#for:i in range(order + 1)/if:diff.is_rational_function(x)/for:t in Add.make_args(terms)/if:not den.has(x)/else/if:not a {lead}
term -> m/x**n

## rational_algorithm#for:i in range(order + 1)/if:diff.is_rational_function(x)/if:coeff is S.Zero {lead}
Hacky, better way?

## rational_algorithm#for:i in range(order + 1)/if:diff.is_rational_function(x)/for:j in range(i)/assign:sep~2/arg:x {trail}
constant of integration

## simpleDE {doc}
Generates simple DE.

    DE is of the form

    .. math::
        f^k(x) + \sum\limits_{j=0}^{k-1} A_j f^j(x) = 0

    where :math:`A_j` should be rational function in x.

    Generates DE's upto order 4 (default). DE's can also have free parameters.

    By increasing order, higher order DE's can be found.

    Yields a tuple of (DE, order).
    

## _compute_formula {doc}
Computes the formula for f.

## _rsolve_hypergeometric {doc}
Recursive wrapper to rsolve_hypergeometric.

    Returns a Tuple of (formula, series independent terms,
    maximum power of x in independent terms) if successful
    otherwise ``None``.

    See :func:`rsolve_hypergeometric` for details.
    

## _rsolve_hypergeometric#assign:proots, qroots {lead}
transformation - c

## _rsolve_hypergeometric#assign:qroots~1 {lead}
transformation - a

## _rsolve_hypergeometric#if:not isinstance(l, Limit) and l != 0 {trail}
Ideally should only be l != 0

## _rsolve_hypergeometric#for:i in range(k_max + m + 1)/if:r.is_finite is False/assign:ind~2/arg:x {trail}
constant of integration

## _rsolve_hypergeometric#for:i in range(k_max + m + 1)/if:r.is_finite is False/elif:r/if:pow_x > mp/assign:mp {trail}
maximum power of x

## rsolve_hypergeometric#for:res, cond in sol_list/assign:sol_dict[cond] {trail}
Group together formula for same conditions

## rsolve_hypergeometric#if:s < 0 {lead}
 save all the terms of
 form 1/x**k in ind

## _solve_hyper_RE {doc}
See docstring of :func:`rsolve_hypergeometric` for details.

## _solve_explike_DE {doc}
Solves DE with constant coefficients.

## _solve_simple {doc}
Converts DE into RE and solves using :func:`rsolve`.

## _transform_explike_DE {doc}
Converts DE with free parameters into DE with constant coefficients.

## _transform_DE_RE {doc}
Converts DE with free parameters into RE of hypergeometric type.

## _transform_DE_RE#if:sol/for:i in range(order) {trail}
smallest order should be g(k)

## hyper_algorithm#assign:des {trail}
list of DE's

## hyper_algorithm#for:DE in des {lead}
If nothing works
Try plain rsolve

## _compute_fps {doc}
Recursive wrapper to compute fps.

    See :func:`compute_fps` for details.
    

## _compute_fps#if:isinstance(f, Add) {lead}
 Break instances of Add
 this allows application of different
 algorithms on different terms increasing the
 range of admissible functions.

## _compute_fps#assign:k {lead}
from here on it's x0=0 and dir=1 handling

## compute_fps {doc}
Computes the formula for Formal Power Series of a function.

    Tries to compute the formula by applying the following techniques
    (in order):

    * rational_algorithm
    * Hypergeomitric algorithm

    Parameters
    ==========

    x : Symbol
    x0 : number, optional
        Point to perform series expansion about. Default is 0.
    dir : {1, -1, '+', '-'}, optional
        If dir is 1 or '+' the series is calculated from the right and
        for -1 or '-' the series is calculated from the left. For smooth
        functions this flag will not alter the results. Default is 1.
    hyper : {True, False}, optional
        Set hyper to False to skip the hypergeometric algorithm.
        By default it is set to False.
    order : int, optional
        Order of the derivative of ``f``, Default is 4.
    rational : {True, False}, optional
        Set rational to False to skip rational algorithm. By default it is set
        to True.
    full : {True, False}, optional
        Set full to True to increase the range of rational algorithm.
        See :func:`rational_algorithm` for details. By default it is set to
        False.

    Returns
    =======

    ak : sequence
        Sequence of coefficients.
    xk : sequence
        Sequence of powers of x.
    ind : Expr
        Independent terms.
    mul : Pow
        Common terms.

    See Also
    ========

    sympy.series.formal.rational_algorithm
    sympy.series.formal.hyper_algorithm
    

## FormalPowerSeries {doc}
Represents Formal Power Series of a function.

    No computation is performed. This class should only to be used to represent
    a series. No checks are performed.

    For computing a series use :func:`fps`.

    See Also
    ========

    sympy.series.formal.fps
    

## FormalPowerSeries.infinite {doc}
Returns an infinite representation of the series

## FormalPowerSeries._get_pow_x {doc}
Returns the power of x in a term.

## FormalPowerSeries.polynomial {doc}
Truncated series as polynomial.

        Returns series sexpansion of ``f`` upto order ``O(x**n)``
        as a polynomial(without ``O`` term).
        

## FormalPowerSeries.truncate {doc}
Truncated series.

        Returns truncated series expansion of f upto
        order ``O(x**n)``.

        If n is ``None``, returns an infinite iterator.
        

## FormalPowerSeries._eval_term#try/assign:pt_ak/arg:pt {trail}
Simplify the coefficients

## FormalPowerSeries.integrate#assign:ind~2/arg:x {trail}
constant of integration
