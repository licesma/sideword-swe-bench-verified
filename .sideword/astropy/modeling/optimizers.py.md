---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Optimization algorithms used in `~astropy.modeling.fitting`.


## DEFAULT_MAXITER {lead}
Maximum number of iterations

## DEFAULT_EPS {lead}
Step for the forward difference approximation of the Jacobian

## DEFAULT_ACC {lead}
Default requested accuracy

## Optimization {doc}

    Base class for optimizers.

    Parameters
    ----------
    opt_method : callable
        Implements optimization method

    Notes
    -----
    The base Optimizer does not support any constraints by default; individual
    optimizers should explicitly set this list to the specific constraints
    it supports.

    

## Optimization.maxiter~1 {doc}
Maximum number of iterations.

## Optimization.maxiter~2 {doc}
Set maxiter.

## Optimization.eps~1 {doc}
Step for the forward difference approximation of the Jacobian.

## Optimization.eps~2 {doc}
Set eps value.

## Optimization.acc~1 {doc}
Requested accuracy.

## Optimization.acc~2 {doc}
Set accuracy.

## Optimization.opt_method {doc}
Return the optimization method.

## SLSQP {doc}

    Sequential Least Squares Programming optimization algorithm.

    The algorithm is described in [1]_. It supports tied and fixed
    parameters, as well as bounded constraints. Uses
    `scipy.optimize.fmin_slsqp`.

    References
    ----------
    .. [1] http://www.netlib.org/toms/733
    

## SLSQP.__call__ {doc}

        Run the solver.

        Parameters
        ----------
        objfunc : callable
            objection function
        initval : iterable
            initial guess for the parameter values
        fargs : tuple
            other arguments to be passed to the statistic function
        kwargs : dict
            other keyword arguments to be passed to the solver

        

## SLSQP.__call__#assign:disp {lead}
Get the verbosity level

## SLSQP.__call__#assign:model {lead}
set the values of constraints to match the requirements of fmin_slsqp

## SLSQP.__call__#assign:bounds~3 {lead}
older versions of scipy require this array to be float

## Simplex {doc}

    Neald-Mead (downhill simplex) algorithm.

    This algorithm [1]_ only uses function values, not derivatives.
    Uses `scipy.optimize.fmin`.

    References
    ----------
    .. [1] Nelder, J.A. and Mead, R. (1965), "A simplex method for function
       minimization", The Computer Journal, 7, pp. 308-313
    

## Simplex.__call__ {doc}

        Run the solver.

        Parameters
        ----------
        objfunc : callable
            objection function
        initval : iterable
            initial guess for the parameter values
        fargs : tuple
            other arguments to be passed to the statistic function
        kwargs : dict
            other keyword arguments to be passed to the solver

        

## Simplex.__call__#assign:disp {lead}
Get the verbosity level
