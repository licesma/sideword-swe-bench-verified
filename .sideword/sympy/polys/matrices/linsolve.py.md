---
style: plain
---

## <module> {lead}

sympy.polys.matrices.linsolve module

This module defines the _linsolve function which is the internal workhorse
used by linsolve. This computes the solution of a system of linear equations
using the SDM sparse matrix implementation in sympy.polys.matrices.sdm. This
is a replacement for solve_lin_sys in sympy.polys.solvers which is
inefficient for large sparse systems due to the use of a PolyRing with many
generators:

    https://github.com/sympy/sympy/issues/20857

The implementation of _linsolve here handles:

- Extracting the coefficients from the Expr/Eq input equations.
- Constructing a domain and converting the coefficients to
  that domain.
- Using the SDM.rref, SDM.nullspace etc methods to generate the full
  solution working with arithmetic only in the domain of the coefficients.

The routines here are particularly designed to be efficient for large sparse
systems of linear equations although as well as dense systems. It is
possible that for some small dense systems solve_lin_sys which uses the
dense matrix implementation DDM will be more efficient. With smaller systems
though the bulk of the time is spent just preprocessing the inputs and the
relative time spent in rref is too small to be noticeable.


## _linsolve#assign:nsyms {lead}
Number of unknowns (columns in the non-augmented matrix)

## _linsolve#assign:eqsdict, rhs {lead}
Convert to sparse augmented matrix (len(eqs) x (nsyms+1))

## _linsolve#if:K.is_RealField or K.is_ComplexField {lead}
sdm_irref has issues with float matrices. This uses the ddm_rref()
function. When sdm_rref() can handle float matrices reasonably this
should be removed...

## _linsolve#assign:Arref, pivots, nzcols {lead}
Compute reduced-row echelon form (RREF)

## _linsolve#if:pivots and pivots[-1] == nsyms {lead}
No solution:

## _linsolve#assign:P {lead}
Particular solution for non-homogeneous system:

## _linsolve#assign:V, nonpivots {lead}
Nullspace - general solution to homogeneous system
Note: using nsyms not nsyms+1 to ignore last column

## _linsolve#assign:sol~1 {lead}
Collect together terms from particular and nullspace:

## _linsolve#assign:sol~2 {lead}
Use a single call to Add for each term:

## _linsolve#assign:zero {lead}
Fill in the zeros:

## _linsolve#return {lead}
All done!

## sympy_dict_to_dm {doc}
Convert a system of dict equations to a sparse augmented matrix

## _expand_eqs_deprecated {doc}
Use expand to cancel nonlinear terms.

    This approach matches previous behaviour of linsolve but should be
    deprecated.
    

## _linear_eq_to_dict {doc}
Convert a system Expr/Eq equations into dict form

## _linear_eq_to_dict#try/except:PolyNonlinearError/assign:eqs {lead}
XXX: This should be deprecated:

## _linear_eq_to_dict_inner {doc}
Convert a system Expr/Eq equations into dict form

## _lin_eq2dict {doc}
Efficiently convert a linear equation to a dict of coefficients
