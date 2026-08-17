---
style: plain
---

## <module> {lead}

This is the module for ODE solver classes for single ODEs.


## ODEMatchError {doc}
Raised if a SingleODESolver is asked to solve an ODE it does not match

## cached_property {doc}
Decorator to cache property method

## SingleODEProblem.eq {lead}
Instance attributes:

## SingleODEProblem.get_numbered_constants {doc}

        Returns a list of constants that do not occur
        in eq already.
        

## SingleODEProblem.iter_numbered_constants {doc}

        Returns an iterator of constants that do not occur
        in eq already.
        

## SingleODEProblem.is_autonomous {post}
TODO: Add methods that can be used by many ODE solvers:
order
is_linear()
get_linear_coefficients()
eq_prepared (the ODE in prepared form)

## SingleODESolver.hint {lead}
Subclasses should store the hint name (the argument to dsolve) in this
attribute

## SingleODESolver.has_integral {lead}
Subclasses should define this to indicate if they support an _Integral
hint.

## SingleODESolver.ode_problem {lead}
The ODE to be solved

## SingleODESolver._matched {lead}
Cache whether or not the equation has matched the method

## SingleODESolver.order {lead}
Subclasses should store in this attribute the list of order(s) of ODE
that subclass can solve or leave it to None if not specific to any order

## SinglePatternODESolver {doc}
Superclass for ODE solvers based on pattern matching

## NthAlgebraic.has_integral {trail}
nth_algebraic_Integral hint

## NthAlgebraic._matches {doc}

        Matches any differential equation that nth_algebraic can solve. Uses
        `sympy.solve` but teaches it how to integrate derivatives.

        This involves calling `sympy.solve` and does most of the work of finding a
        solution (apart from evaluating the integrals).
        

## NthAlgebraic._matches#assign:diffx {lead}
Derivative that solve can handle:

## NthAlgebraic._matches.replace {lead}
Replace derivatives wrt the independent variable with diffx

## NthAlgebraic._matches.unreplace {lead}
Restore derivatives in solution afterwards

## NthAlgebraic._matches#try/assign:solns {lead}
turn off simplification to protect Integrals that have
_t instead of fx in them and would otherwise factor
as t_*Integral(1, x)

## NthAlgebraic._diffx_stored {lead}
This needs to produce an invertible function but the inverse depends
which variable we are integrating with respect to. Since the class can
be stored in cached results we need to ensure that we always get the
same class back for each particular integration variable so we store these
classes in a global dict:

## NthAlgebraic._get_diffx.diffx {lead}
A class that behaves like Derivative wrt var but is "invertible".

## NthAlgebraic._get_diffx.diffx.inverse#return {lead}
don't use integrate here because fx has been replaced by _t
in the equation; integrals will not be correct while solve
is at work.

## AlmostLinear._verify#assign:c, b {post}
a, b and c are the function a(x), b(x) and c(x) respectively.
c(x) is obtained by separating out b as terms with and without fx i.e, l(y)
The following conditions checks if the given equation is an almost-linear differential equation using the fact that
a(x)*(l(y))' / l(y)' is independent of l(y)

## AlmostLinear.ly#arg:b {trail}
Gives the term containing fx i.e., l(y)

## AlmostLinear.cx {trail}
cx is taken as -c(x) to simplify expression in the solution integral

## <module>#import:.ode {lead}
Avoid circular import:
