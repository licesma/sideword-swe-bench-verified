---
style: plain
---

## _eigenvals_eigenvects_mpmath#raise:PrecisionExhausted {lead}
we get here because the next step would have taken us
past MAXPREC or because we never took a step; in case
of the latter, we refuse to send back a solution since
it would not have been verified; we also resist taking
a small step to arrive exactly at MAXPREC since then
the two calculations might be artificially close.

## _eigenvals_mpmath {doc}
Compute eigenvalues using mpmath

## _eigenvals {lead}
This function is a candidate for caching if it gets implemented for matrices.

## _eigenvals#if:M._rep.domain not in (ZZ, QQ)/if:all(x.is_number for x in M) and M.has(Float) {lead}
Skip this check for ZZ/QQ because it can be slow

## _eigenvals_list#for:b in iblocks/if:is_dom and len(b) == 1 {lead}
Fast path for a 1x1 block:

## _eigenvals_dict#for:b in iblocks/if:is_dom and len(b) == 1 {lead}
Fast path for a 1x1 block:

## _eigenspace {doc}
Get a basis for the eigenspace for a particular eigenvalue

## _eigenspace#if:len(ret) == 0 and simplify {lead}
The nullspace for a real eigenvalue should be non-trivial.
If we didn't find an eigenvector, try once more a little harder

## _eigenvects_sympy#for:x in eigenvals {lead}
Make sure that we have all roots in radical form

## _eigenvects {lead}
This functions is a candidate for caching if it gets implemented for matrices.

## _eigenvects#call:flags.pop~1/arg:'simplify' {trail}
remove this if it's there

## _eigenvects#call:flags.pop~2/arg:'multiple' {trail}
remove this if it's there

## _eigenvects.denom_clean {lead}
if the primitive flag is set, get rid of any common
integer denominators

## _eigenvects#if:has_floats~2/assign:ret {lead}
if we had floats to start with, turn the eigenvectors to floats

## _is_diagonalizable_with_eigen {doc}
See _is_diagonalizable. This function returns the bool along with the
    eigenvectors to avoid calculating them again in functions like
    ``diagonalize``.

## _is_diagonalizable_with_eigen#for:val, mult, basis in eigenvecs/if:reals_only and not val.is_real {trail}
if we have a complex eigenvalue

## _is_diagonalizable_with_eigen#for:val, mult, basis in eigenvecs/if:mult != len(basis) {trail}
if the geometric multiplicity doesn't equal the algebraic

## _householder_vector {lead}
G&VL, Matrix Computations, Algo 5.4.2

## _bidiagonal_decomposition {doc}

    Returns $(U,B,V.H)$ for

    $$A = UBV^{H}$$

    where $A$ is the input matrix, and $B$ is its Bidiagonalized form

    Note: Bidiagonal Computation can hang for symbolic matrices.

    Parameters
    ==========

    upper : bool. Whether to do upper bidiagnalization or lower.
                True for upper and False for lower.

    References
    ==========

    .. [1] Algorithm 5.4.2, Matrix computations by Golub and Van Loan, 4th edition
    .. [2] Complex Matrix Bidiagonalization, https://github.com/vslobody/Householder-Bidiagonalization

    

## _bidiagonalize {doc}

    Returns $B$, the Bidiagonalized form of the input matrix.

    Note: Bidiagonal Computation can hang for symbolic matrices.

    Parameters
    ==========

    upper : bool. Whether to do upper bidiagnalization or lower.
                True for upper and False for lower.

    References
    ==========

    .. [1] Algorithm 5.4.2, Matrix computations by Golub and Van Loan, 4th edition
    .. [2] Complex Matrix Bidiagonalization : https://github.com/vslobody/Householder-Bidiagonalization

    

## _is_positive_definite_GE {doc}
A division-free gaussian elimination method for testing
    positive-definiteness.

## _is_positive_semidefinite_cholesky {doc}
Uses Cholesky factorization with complete pivoting

    References
    ==========

    .. [1] http://eprints.ma.man.ac.uk/1199/1/covered/MIMS_ep2008_116.pdf

    .. [2] https://www.value-at-risk.net/cholesky-factorization/
    

## _jordan_form#if:has_floats~1/try/except:ValueError/assign:max_prec {lead}
if no term in the matrix is explicitly a Float calling max()
will throw a error so setting max_prec to default value of 53

## _jordan_form#if:has_floats~1/assign:max_dps {lead}
setting minimum max_dps to 15 to prevent loss of precision in
matrix containing non evaluated expressions

## _jordan_form.restore_floats {doc}
If ``has_floats`` is `True`, cast all ``args`` as
        matrices of floats.

## _jordan_form#assign:mat_cache {lead}
cache calculations for some speedup

## _jordan_form.eig_mat {doc}
Cache computations of ``(M - val*I)**pow`` for quick
        retrieval

## _jordan_form.nullity_chain {lead}
helper functions

## _jordan_form.nullity_chain {doc}
Calculate the sequence  [0, nullity(E), nullity(E**2), ...]
        until it is constant where ``E = M - val*I``

## _jordan_form.nullity_chain#assign:cols {lead}
mat.rank() is faster than computing the null space,
so use the rank-nullity theorem

## _jordan_form.nullity_chain#while:nullity != ret[-1]/if:nullity < ret[-1] or nullity > algebraic_multiplicity {lead}
Due to issues like #7146 and #15872, SymPy sometimes
gives the wrong rank. In this case, raise an error
instead of returning an incorrect matrix

## _jordan_form.blocks_from_nullity_chain {doc}
Return a list of the size of each Jordan block.
        If d_n is the nullity of E**n, then the number
        of Jordan blocks of size n is

            2*d_n - d_(n-1) - d_(n+1)

## _jordan_form.blocks_from_nullity_chain#assign:mid {lead}
d[0] is always the number of columns, so skip past it

## _jordan_form.blocks_from_nullity_chain#assign:end {lead}
d is assumed to plateau with "d[ len(d) ] == d[-1]", so
2*d_n - d_(n-1) - d_(n+1) == d_n - d_(n-1)

## _jordan_form.pick_vec {doc}
Picks a vector from big_basis that isn't in
        the subspace spanned by small_basis

## _jordan_form#if:has_floats~2 {lead}
roots doesn't like Floats, so replace them with Rationals

## _jordan_form#assign:eigs {lead}
first calculate the jordan block structure

## _jordan_form#for:x in eigs {lead}
Make sure that we have all roots in radical form

## _jordan_form#if:len(eigs.keys()) == mat.cols {lead}
most matrices have distinct eigenvalues
and so are diagonalizable.  In this case, don't
do extra work!

## _jordan_form#for:eig in sorted(eigs.keys(), key=default_sort_key)~1/assign:size_nums {lead}
if block_sizes =       = [a, b, c, ...], then the number of
Jordan blocks of size 1 is a, of size 2 is b, etc.
create an array that has (eig, block_size) with one
entry for each block

## _jordan_form#for:eig in sorted(eigs.keys(), key=default_sort_key)~1/call:size_nums.reverse {lead}
we expect larger Jordan blocks to come earlier

## _jordan_form#assign:jordan_basis {lead}
For each generalized eigenspace, calculate a basis.
We start by looking for a vector in null( (A - eig*I)**n )
which isn't in null( (A - eig*I)**(n-1) ) where n is
the size of the Jordan block

Ideally we'd just loop through block_structure and
compute each generalized eigenspace.  However, this
causes a lot of unneeded computation.  Instead, we
go through the eigenvalues separately, since we know
their generalized eigenspaces must have bases that
are linearly independent.

## _jordan_form#for:eig in sorted(eigs.keys(), key=default_sort_key)~2/for:block_eig, size in block_structure/assign:vec {lead}
we want to pick something that is in the big basis
and not the small, but also something that is independent
of any other generalized eigenvectors from a different
generalized eigenspace sharing the same eigenvalue.

## _singular_values#assign:vals {lead}
Expands result from eigenvals into a simple list

## _singular_values#for:k, v in valmultpairs.items()/assign:vals {trail}
dangerous! same k in several spots!

## _singular_values#if:len(vals) < M.cols {lead}
Pad with zeros if singular values are computed in reverse way,
to give consistent format.

## _singular_values#call:vals.sort {lead}
sort them in descending order
