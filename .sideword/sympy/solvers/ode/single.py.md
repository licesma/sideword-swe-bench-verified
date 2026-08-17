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

## SingleODEProblem.eq_high_order_free#assign:reduced_eq {lead}
Precondition to try remove f(x) from highest order derivative

## SingleODEProblem.get_numbered_constants {doc}

        Returns a list of constants that do not occur
        in eq already.
        

## SingleODEProblem.iter_numbered_constants {doc}

        Returns an iterator of constants that do not occur
        in eq already.
        

## SingleODEProblem.get_linear_coefficients {post}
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

## FirstExact._verify#if:numerator.is_zero/return {lead}
Is exact

## FirstExact._verify#if:numerator.is_zero/return {post}
The following few conditions try to convert a non-exact
differential equation into an exact one.
References:
1. Differential equations with applications
and historical notes - George E. Simmons
2. https://math.okstate.edu/people/binegar/2233-S99/2233-l12.pdf

## FirstExact._verify#if:numerator.is_zero/else/if:y not in factor_n.free_symbols/assign:factor {lead}
If (dP/dy - dQ/dx) / Q = f(x)
then exp(integral(f(x))*equation becomes exact

## FirstExact._verify#if:numerator.is_zero/else/if:y not in factor_n.free_symbols/elif:x not in factor_m.free_symbols/assign:factor {lead}
If (dP/dy - dQ/dx) / -P = f(y)
then exp(integral(f(y))*equation becomes exact

## FirstExact._verify#if:numerator.is_zero/else/if:y not in factor_n.free_symbols/else/return {lead}
Couldn't convert to exact

## AlmostLinear._verify#assign:c, b {post}
a, b and c are the function a(x), b(x) and c(x) respectively.
c(x) is obtained by separating out b as terms with and without fx i.e, l(y)
The following conditions checks if the given equation is an almost-linear differential equation using the fact that
a(x)*(l(y))' / l(y)' is independent of l(y)

## AlmostLinear.ly#arg:b {trail}
Gives the term containing fx i.e., l(y)

## AlmostLinear.cx {trail}
cx is taken as -c(x) to simplify expression in the solution integral

## Factorable._matches#if:len(roots)>0/assign:matches {lead}
Avoid infinite recursion

## RationalRiccati._get_general_solution#assign:b0, b1, b2 {lead}
Match the equation

## Liouville._equation#assign:d, e, k {lead}
Liouville ODE in the form
f(x).diff(x, 2) + g(f(x))*(f(x).diff(x))**2 + h(x)*f(x).diff(x)
See Goldstein and Braun, "Advanced Methods for the Solution of
Differential Equations", pg. 98

## Separable.m1 {lead}
m1[coeff]*m1[x]*m1[y] + m2[coeff]*m2[x]*m2[y]*y'

## SeparableReduced._degree#for:val in expr {lead}
Made this function to calculate the degree of
x in an expression. If expr will be of form
x**p*y, (wheare p can be variables/rationals) then it
will return p.

## SeparableReduced._powers#assign:pows {lead}
this function will return all the different relative power of x w.r.t f(x).
expr = x**p * f(x)**q then it will return {p/q}.

## SeparableReduced._verify#assign:num, dem {lead}
Try representing factor in terms of x^n*y
where n is lowest power of x in factor;
first remove terms like sqrt(2)*3 from factor.atoms(Mul)

## HomogeneousCoeffBest._get_general_solution#assign:sol1 {lead}
There are two substitutions that solve the equation, u1=y/x and u2=x/y
\# They produce different integrals, so try them both and see which
\# one is easier

## LinearCoefficients._verify#if:params/assign:dummy_eq~1 {lead}
Dummy substitution for df and f(x).

## LinearCoefficients._verify#if:params/assign:r2 {lead}
get the re-cast values for e and d

## LinearCoefficients._linear_coeff_match.abc {doc}

            Internal function of _linear_coeff_match
            that returns Rationals a, b, c
            if eq is a*x + b*f(x) + c, else None.
            

## LinearCoefficients._linear_coeff_match.match {doc}

            Internal function of _linear_coeff_match that returns Rationals a1,
            b1, c1, a2, b2, c2 and a2*b1 - a1*b2 of the expression (a1*x + b1*f(x)
            + c1)/(a2*x + b2*f(x) + c2) if one of c1 or c2 and a2*b1 - a1*b2 is
            non-zero, else None.
            

## NthOrderReducible._matches#assign:eq {lead}
Any ODE that can be solved with a substitution and
repeated integration e.g.:
`d^2/dx^2(y) + x*d/dx(y) = constant
f'(x) must be finite for this to work

## NthOrderReducible._matches#assert:len(func.args) == 1 {lead}
ODE only handles functions of 1 variable so this affirms that state

## NthOrderReducible._matches#assign:D {lead}
make sure func does not appear outside of derivatives

## NthOrderReducible._get_general_solution#assign:names {lead}
get a unique function name for g

## NthOrderReducible._get_general_solution#assign:fsol {lead}
Might be multiple solutions to the reduced ODE:

## NthOrderReducible._get_general_solution#for:gsoli in gsol/assign:fsoli/arg:gsoli.subs(g(x), w)/arg:g(x)/arg:x {trail}
or do integration n times

## SecondHypergeometric._matches#if:r/if:d {post}
We can extend it for 1F1 and 0F1 type also.

## NthLinearConstantCoeffHomogeneous._get_general_solution#assign:constants {lead}
A generator of constants

## NthLinearConstantCoeffVariationOfParameters._get_general_solution#assign:constants {lead}
A generator of constants

## NthLinearConstantCoeffUndeterminedCoefficients._get_general_solution#assign:constants {lead}
A generator of constants

## SecondLinearBessel._matches#if:r and r[a3] != 0/assign:coeff {lead}
leading coeff of f(x).diff(x, 2)

## SecondLinearBessel._matches#if:r and r[a3] != 0/if:coeff/if:coeff[b4] == 0 {lead}
if coeff[b4] = 0 means constant coefficient

## SecondLinearBessel._matches#if:r and r[a3] != 0/assign:r[a3] {lead}
making a3 in the form of x**2

## SecondLinearBessel._matches#if:r and r[a3] != 0/assign:coeff1 {lead}
checking if b3 is of form c*(x-b)

## SecondLinearBessel._matches#if:r and r[a3] != 0/assign:_coeff2 {lead}
c3 maybe of very complex form so I am simply checking (a - b) form
if yes later I will match with the standerd form of bessel in a and b
a, b are wild variable defined above.

## SecondLinearBessel._matches#if:r and r[a3] != 0/assign:coeff2 {lead}
matching with standerd form for c3

## <module>#import:.ode {lead}
Avoid circular import:
