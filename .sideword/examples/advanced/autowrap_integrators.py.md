---
style: plain
---

## <module> {doc}

Numerical integration with autowrap
-----------------------------------

This example demonstrates how you can use the autowrap module in SymPy
to create fast, numerical integration routines callable from python. See
in the code for detailed explanations of the various steps. An
autowrapped sympy expression can be significantly faster than what you
would get by applying a sequence of the ufuncs shipped with numpy. [0]

We will find the coefficients needed to approximate a quantum mechanical
Hydrogen wave function in terms of harmonic oscillator solutions. For
the sake of demonstration, this will be done by setting up a simple
numerical integration scheme as a SymPy expression, and obtain a binary
implementation with autowrap.

You need to have numpy installed to run this example, as well as a
working fortran compiler. If you have pylab installed, you will be
rewarded with a nice plot in the end.

[0]:
http://ojensen.wordpress.com/2010/08/10/fast-ufunc-ish-hydrogen-solutions/

----


## basis_dimension {lead}
***************************************************************************
calculation parameters to play with
***************************************************************************

## basis_dimension {trail}
Size of h.o. basis (n < basis_dimension)

## omega2 {trail}
in atomic units: twice the oscillator frequency

## orbital_momentum_l {trail}
the quantum number `l` for angular momentum

## hydrogen_n {trail}
the nodal quantum number for the Hydrogen wave

## rmax {trail}
cut off in the radial direction

## gridsize {trail}
number of points in the grid

## main {lead}
***************************************************************************

## main#assign:m {lead}
arrays are represented with IndexedBase, indices with Idx

## main#assign:basis_ho {lead}
setup a basis of ho-solutions  (for l=0)

## main#for:n in range(basis_dimension)~1/assign:expr~1 {lead}
Setup the radial ho solution for this n

## main#for:n in range(basis_dimension)~1/assign:expr~2 {lead}
Reduce the number of operations in the expression by eval to float

## main#for:n in range(basis_dimension)~1/assign:basis_ho[n] {lead}
implement, compile and wrap it as a ufunc

## main#assign:H_ufunc {lead}
now let's see if we can express a hydrogen radial wave in terms of
the ho basis.  Here's the solution we will approximate:

## main#assign:binary_integrator {lead}
The transformation to a different basis can be written like this,

  psi(r) = sum_i c(i) phi_i(r)

where psi(r) is the hydrogen solution, phi_i(r) are the H.O. solutions
and c(i) are scalar coefficients.

So in order to express a hydrogen solution in terms of the H.O. basis, we
need to determine the coefficients c(i).  In position space, it means
that we need to evaluate an integral:

 psi(r) = sum_i Integral(R**2*conj(phi(R))*psi(R), (R, 0, oo)) phi_i(r)

To calculate the integral with autowrap, we notice that it contains an
element-wise sum over all vectors.  Using the Indexed class, it is
possible to generate autowrapped functions that perform summations in
the low-level code.  (In fact, summations are very easy to create, and as
we will see it is often necessary to take extra steps in order to avoid
them.)
we need one integration ufunc for each wave function in the h.o. basis

## main#for:n in range(basis_dimension)~2/assign:psi_ho {lead}

setup basis wave functions

To get inline expressions in the low level code, we attach the
wave function expressions to a regular SymPy function using the
implemented_function utility.  This is an extra step needed to avoid
erroneous summations in the wave function expressions.

Such function objects carry around the expression they represent,
but the expression is not exposed unless explicit measures are taken.
The benefit is that the routines that searches for repeated indices
in order to make contractions will not search through the wave
function expression.

## main#for:n in range(basis_dimension)~2/assign:psi {lead}
We represent the hydrogen function by an array which will be an input
argument to the binary routine.  This will let the integrators find
h.o. basis coefficients for any wave function we throw at them.

## main#for:n in range(basis_dimension)~2/assign:step {lead}

setup expression for the integration


## main#for:n in range(basis_dimension)~2/assign:step/arg:'step' {trail}
use symbolic stepsize for flexibility

## main#for:n in range(basis_dimension)~2/assign:expr {lead}
let i represent an index of the grid array, and let A represent the
grid array.  Then we can approximate the integral by a sum over the
following expression (simplified rectangular rule, ignoring end point
corrections):

## main#for:n in range(basis_dimension)~2/assign:binary_integrator[n] {lead}
Autowrap it.  For functions that take more than one argument, it is
a good idea to use the 'args' keyword so that you know the signature
of the wrapped function.  (The dimension m will be an optional
argument, but it must be present in the args list.)

## main#for:n in range(basis_dimension)~2/call:print {lead}
Lets see how it converges with the grid dimension

## main#assign:grid, stepsize {lead}
Note: We didn't need to specify grid or use gridsize before now

## main#assign:diff {lead}
check error numerically

## main#if:pylab {lead}
Check visually
