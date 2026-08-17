---
style: plain
---

## <module> {doc}

Setup ufuncs for the legendre polynomials
-----------------------------------------

This example demonstrates how you can use the ufuncify utility in SymPy
to create fast, customized universal functions for use with numpy
arrays. An autowrapped sympy expression can be significantly faster than
what you would get by applying a sequence of the ufuncs shipped with
numpy. [0]

You need to have numpy installed to run this example, as well as a
working fortran compiler.


[0]:
http://ojensen.wordpress.com/2010/08/10/fast-ufunc-ish-hydrogen-solutions/


## main#assign:grid {lead}
a numpy array we can apply the ufuncs to

## main#assign:mpmath.mp.dps {lead}
set mpmath precision to 20 significant numbers for verification

## main#for:n in range(6) {lead}
Let's also plot the ufunc's we generate

## main#for:n in range(6)/assign:expr {lead}
Setup the SymPy expression to ufuncify

## main#for:n in range(6)/assign:binary_poly {lead}
This is where the magic happens:

## main#for:n in range(6)/assign:polyvector {lead}
It's now ready for use with numpy arrays

## main#for:n in range(6)/assign:maxdiff {lead}
let's check the values against mpmath's legendre function

## main#for:n in range(6)/assign:plot1 {lead}
We can also attach the autowrapped legendre polynomial to a sympy
function and plot values as they are calculated by the binary function
