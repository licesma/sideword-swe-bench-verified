---
style: plain
---

## <module> {doc}

This module contains functions for the computation
of Euclidean, (generalized) Sturmian, (modified) subresultant
polynomial remainder sequences (prs's) of two polynomials;
included are also three functions for the computation of the
resultant of two polynomials.

Except for the function res_z(), which computes the resultant
of two polynomials, the pseudo-remainder function prem()
of sympy is _not_ used by any of the functions in the module.

Instead of prem() we use the function

rem_z().

Included is also the function quo_z().

An explanation of why we avoid prem() can be found in the
references stated in the docstring of rem_z().

1. Theoretical background:
==========================
Consider the polynomials f, g in Z[x] of degrees deg(f) = n and
deg(g) = m with n >= m.

Definition 1:
=============
The sign sequence of a polynomial remainder sequence (prs) is the
sequence of signs of the leading coefficients of its polynomials.

Sign sequences can be computed with the function:

sign_seq(poly_seq, x)

Definition 2:
=============
A polynomial remainder sequence (prs) is called complete if the
degree difference between any two consecutive polynomials is 1;
otherwise, it called incomplete.

It is understood that f, g belong to the sequences mentioned in
the two definitions above.

1A. Euclidean and subresultant prs's:
=====================================
The subresultant prs of f, g is a sequence of polynomials in Z[x]
analogous to the Euclidean prs, the sequence obtained by applying
on f, g Euclid's algorithm for polynomial greatest common divisors
(gcd) in Q[x].

The subresultant prs differs from the Euclidean prs in that the
coefficients of each polynomial in the former sequence are determinants
--- also referred to as subresultants --- of appropriately selected
sub-matrices of sylvester1(f, g, x), Sylvester's matrix of 1840 of
dimensions (n + m) * (n + m).

Recall that the determinant of sylvester1(f, g, x) itself is
called the resultant of f, g and serves as a criterion of whether
the two polynomials have common roots or not.

In sympy the resultant is computed with the function
resultant(f, g, x). This function does _not_ evaluate the
determinant of sylvester(f, g, x, 1); instead, it returns
the last member of the subresultant prs of f, g, multiplied
(if needed) by an appropriate power of -1; see the caveat below.

In this module we use three functions to compute the
resultant of f, g:
a) res(f, g, x) computes the resultant by evaluating
the determinant of sylvester(f, g, x, 1);
b) res_q(f, g, x) computes the resultant recursively, by
performing polynomial divisions in Q[x] with the function rem();
c) res_z(f, g, x) computes the resultant recursively, by
performing polynomial divisions in Z[x] with the function prem().

Caveat: If Df = degree(f, x) and Dg = degree(g, x), then:

resultant(f, g, x) = (-1)**(Df*Dg) * resultant(g, f, x).

For complete prs's the sign sequence of the Euclidean prs of f, g
is identical to the sign sequence of the subresultant prs of f, g
and the coefficients of one sequence  are easily computed from the
coefficients of the  other.

For incomplete prs's the polynomials in the subresultant prs, generally
differ in sign from those of the Euclidean prs, and --- unlike the
case of complete prs's --- it is not at all obvious how to compute
the coefficients of one sequence from the coefficients of the  other.

1B. Sturmian and modified subresultant prs's:
=============================================
For the same polynomials f, g in Z[x] mentioned above, their ``modified''
subresultant prs is a sequence of polynomials similar to the Sturmian
prs, the sequence obtained by applying in Q[x] Sturm's algorithm on f, g.

The two sequences differ in that the coefficients of each polynomial
in the modified subresultant prs are the determinants --- also referred
to as modified subresultants --- of appropriately selected  sub-matrices
of sylvester2(f, g, x), Sylvester's matrix of 1853 of dimensions 2n x 2n.

The determinant of sylvester2 itself is called the modified resultant
of f, g and it also can serve as a criterion of whether the two
polynomials have common roots or not.

For complete prs's the  sign sequence of the Sturmian prs of f, g is
identical to the sign sequence of the modified subresultant prs of
f, g and the coefficients of one sequence  are easily computed from
the coefficients of the other.

For incomplete prs's the polynomials in the modified subresultant prs,
generally differ in sign from those of the Sturmian prs, and --- unlike
the case of complete prs's --- it is not at all obvious how to compute
the coefficients of one sequence from the coefficients of the  other.

As Sylvester pointed out, the coefficients of the polynomial remainders
obtained as (modified) subresultants are the smallest possible without
introducing rationals and without computing (integer) greatest common
divisors.

1C. On terminology:
===================
Whence the terminology? Well generalized Sturmian prs's are
``modifications'' of Euclidean prs's; the hint came from the title
of the Pell-Gordon paper of 1917.

In the literature one also encounters the name ``non signed'' and
``signed'' prs for Euclidean and Sturmian prs respectively.

Likewise ``non signed'' and ``signed'' subresultant prs for
subresultant and modified subresultant prs respectively.

2. Functions in the module:
===========================
No function utilizes sympy's function prem().

2A. Matrices:
=============
The functions sylvester(f, g, x, method=1) and
sylvester(f, g, x, method=2) compute either Sylvester matrix.
They can be used to compute (modified) subresultant prs's by
direct determinant evaluation.

The function bezout(f, g, x, method='prs') provides a matrix of
smaller dimensions than either Sylvester matrix. It is the function
of choice for computing (modified) subresultant prs's by direct
determinant evaluation.

sylvester(f, g, x, method=1)
sylvester(f, g, x, method=2)
bezout(f, g, x, method='prs')

The following identity holds:

bezout(f, g, x, method='prs') =
backward_eye(deg(f))*bezout(f, g, x, method='bz')*backward_eye(deg(f))

2B. Subresultant and modified subresultant prs's by
===================================================
determinant evaluations:
=======================
We use the Sylvester matrices of 1840 and 1853 to
compute, respectively, subresultant and modified
subresultant polynomial remainder sequences. However,
for large matrices this approach takes a lot of time.

Instead of utilizing the Sylvester matrices, we can
employ the Bezout matrix which is of smaller dimensions.

subresultants_sylv(f, g, x)
modified_subresultants_sylv(f, g, x)
subresultants_bezout(f, g, x)
modified_subresultants_bezout(f, g, x)

2C. Subresultant prs's by ONE determinant evaluation:
=====================================================
All three functions in this section evaluate one determinant
per remainder polynomial; this is the determinant of an
appropriately selected sub-matrix of sylvester1(f, g, x),
Sylvester's matrix of 1840.

To compute the remainder polynomials the function
subresultants_rem(f, g, x) employs rem(f, g, x).
By contrast, the other two functions implement Van Vleck's ideas
of 1900 and compute the remainder polynomials by trinagularizing
sylvester2(f, g, x), Sylvester's matrix of 1853.


subresultants_rem(f, g, x)
subresultants_vv(f, g, x)
subresultants_vv_2(f, g, x).

2E. Euclidean, Sturmian prs's in Q[x]:
======================================
euclid_q(f, g, x)
sturm_q(f, g, x)

2F. Euclidean, Sturmian and (modified) subresultant prs's P-G:
==============================================================
All functions in this section are based on the Pell-Gordon (P-G)
theorem of 1917.
Computations are done in Q[x], employing the function rem(f, g, x)
for the computation of the remainder polynomials.

euclid_pg(f, g, x)
sturm pg(f, g, x)
subresultants_pg(f, g, x)
modified_subresultants_pg(f, g, x)

2G. Euclidean, Sturmian and (modified) subresultant prs's A-M-V:
================================================================
All functions in this section are based on the Akritas-Malaschonok-
Vigklas (A-M-V) theorem of 2015.
Computations are done in Z[x], employing the function rem_z(f, g, x)
for the computation of the remainder polynomials.

euclid_amv(f, g, x)
sturm_amv(f, g, x)
subresultants_amv(f, g, x)
modified_subresultants_amv(f, g, x)

2Ga. Exception:
===============
subresultants_amv_q(f, g, x)

This function employs rem(f, g, x) for the computation of
the remainder polynomials, despite the fact that it implements
the A-M-V Theorem.

It is included in our module in order to show that theorems P-G
and A-M-V can be implemented utilizing either the function
rem(f, g, x) or the function rem_z(f, g, x).

For clearly historical reasons --- since the Collins-Brown-Traub
coefficients-reduction factor beta_i was not available in 1917 ---
we have implemented the Pell-Gordon theorem with the function
rem(f, g, x) and the A-M-V Theorem  with the function rem_z(f, g, x).

2H. Resultants:
===============
res(f, g, x)
res_q(f, g, x)
res_z(f, g, x)


## sylvester {doc}

      The input polynomials f, g are in Z[x] or in Q[x]. Let m = degree(f, x),
      n = degree(g, x) and mx = max( m , n ).

      a. If method = 1 (default), computes sylvester1, Sylvester's matrix of 1840
          of dimension (m + n) x (m + n). The determinants of properly chosen
          submatrices of this matrix (a.k.a. subresultants) can be
          used to compute the coefficients of the Euclidean PRS of f, g.

      b. If method = 2, computes sylvester2, Sylvester's matrix of 1853
          of dimension (2*mx) x (2*mx). The determinants of properly chosen
          submatrices of this matrix (a.k.a. ``modified'' subresultants) can be
          used to compute the coefficients of the Sturmian PRS of f, g.

      Applications of these Matrices can be found in the references below.
      Especially, for applications of sylvester2, see the first reference!!

      References
      ==========
      1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``On a Theorem
      by Van Vleck Regarding Sturm Sequences. Serdica Journal of Computing,
      Vol. 7, No 4, 101-134, 2013.

      2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Sturm Sequences
      and Modified Subresultant Polynomial Remainder Sequences.''
      Serdica Journal of Computing, Vol. 8, No 1, 29-46, 2014.

    

## sylvester#assign:m, n {lead}
obtain degrees of polys

## sylvester#if:m == n and n < 0 {lead}
Special cases:
A:: case m = n < 0 (i.e. both polys are 0)

## sylvester#if:m == n and n == 0 {lead}
B:: case m = n = 0  (i.e. both polys are constants)

## sylvester#if:m == 0 and n < 0 {lead}
C:: m == 0 and n < 0 or m < 0 and n == 0
(i.e. one poly is constant and the other is 0)

## sylvester#if:m >= 1 and n < 0 {lead}
D:: m >= 1 and n < 0 or m < 0 and n >=1
(i.e. one poly is of degree >=1 and the other is 0)

## sylvester#if:method <= 1 {lead}
Sylvester's matrix of 1840 (default; a.k.a. sylvester1)

## sylvester#if:method >= 2 {lead}
Sylvester's matrix of 1853 (a.k.a sylvester2)

## process_matrix_output {doc}

    poly_seq is a polynomial remainder sequence computed either by
    (modified_)subresultants_bezout or by (modified_)subresultants_sylv.

    This function removes from poly_seq all zero polynomials as well
    as all those whose degree is equal to the degree of a preceding
    polynomial in poly_seq, as we scan it from left to right.

    

## process_matrix_output#assign:L {trail}
get a copy of the input sequence

## process_matrix_output#while:i < len(L)/if:d_i < 0 {trail}
zero poly

## process_matrix_output#while:i < len(L)/if:d == d_i {trail}
poly degree equals degree of previous poly

## subresultants_sylv {doc}

    The input polynomials f, g are in Z[x] or in Q[x]. It is assumed
    that deg(f) >= deg(g).

    Computes the subresultant polynomial remainder sequence (prs)
    of f, g by evaluating determinants of appropriately selected
    submatrices of sylvester(f, g, x, 1). The dimensions of the
    latter are (deg(f) + deg(g)) x (deg(f) + deg(g)).

    Each coefficient is computed by evaluating the determinant of the
    corresponding submatrix of sylvester(f, g, x, 1).

    If the subresultant prs is complete, then the output coincides
    with the Euclidean sequence of the polynomials f, g.

    References:
    ===========
    1. G.M.Diaz-Toca,L.Gonzalez-Vega: Various New Expressions for Subresultants
    and Their Applications. Appl. Algebra in Engin., Communic. and Comp.,
    Vol. 15, 233-266, 2004.

    

## subresultants_sylv#if:f == 0 or g == 0 {lead}
make sure neither f nor g is 0

## subresultants_sylv#if:n == 0 and m == 0 {lead}
make sure proper degrees

## subresultants_sylv#assign:SR_L/item:f {trail}
subresultant list

## subresultants_sylv#assign:S {lead}
form matrix sylvester(f, g, x, 1)

## subresultants_sylv#assign:j {lead}
pick appropriate submatrices of S
and form subresultant polys

## subresultants_sylv#while:j > 0/assign:Sp/item::~1 {trail}
copy of S

## subresultants_sylv#while:j > 0/for:ind in range(m + n - j, m + n) {lead}
delete last j rows of coeffs of g

## subresultants_sylv#while:j > 0/for:ind in range(m - j, m) {lead}
delete last j rows of coeffs of f

## subresultants_sylv#while:j > 0/assign:coeff_L, k, l {lead}
evaluate determinants and form coefficients list

## subresultants_sylv#while:j > 0/call:SR_L.append {lead}
form poly and append to SP_L

## subresultants_sylv#call:SR_L.append {lead}
j = 0

## modified_subresultants_sylv {doc}

    The input polynomials f, g are in Z[x] or in Q[x]. It is assumed
    that deg(f) >= deg(g).

    Computes the modified subresultant polynomial remainder sequence (prs)
    of f, g by evaluating determinants of appropriately selected
    submatrices of sylvester(f, g, x, 2). The dimensions of the
    latter are (2*deg(f)) x (2*deg(f)).

    Each coefficient is computed by evaluating the determinant of the
    corresponding submatrix of sylvester(f, g, x, 2).

    If the modified subresultant prs is complete, then the output coincides
    with the Sturmian sequence of the polynomials f, g.

    References:
    ===========
    1. A. G. Akritas,G.I. Malaschonok and P.S. Vigklas:
    Sturm Sequences and Modified Subresultant Polynomial Remainder
    Sequences. Serdica Journal of Computing, Vol. 8, No 1, 29--46, 2014.

    

## modified_subresultants_sylv#if:f == 0 or g == 0 {lead}
make sure neither f nor g is 0

## modified_subresultants_sylv#if:n == 0 and m == 0 {lead}
make sure proper degrees

## modified_subresultants_sylv#assign:SR_L/item:f {trail}
modified subresultant list

## modified_subresultants_sylv#assign:S {lead}
form matrix sylvester(f, g, x, 2)

## modified_subresultants_sylv#assign:j {lead}
pick appropriate submatrices of S
and form modified subresultant polys

## modified_subresultants_sylv#while:j > 0/assign:Sp {lead}
delete last 2*j rows of pairs of coeffs of f, g

## modified_subresultants_sylv#while:j > 0/assign:Sp/item:0:2*n - 2*j {trail}
copy of first 2*n - 2*j rows of S

## modified_subresultants_sylv#while:j > 0/assign:coeff_L, k, l {lead}
evaluate determinants and form coefficients list

## modified_subresultants_sylv#while:j > 0/call:SR_L.append {lead}
form poly and append to SP_L

## modified_subresultants_sylv#call:SR_L.append {lead}
j = 0

## res {doc}

    The input polynomials f, g are in Z[x] or in Q[x].

    The output is the resultant of f, g computed by evaluating
    the determinant of the matrix sylvester(f, g, x, 1).

    References:
    ===========
    1. J. S. Cohen: Computer Algebra and Symbolic Computation
     - Mathematical Methods. A. K. Peters, 2003.

    

## res_q {doc}

    The input polynomials f, g are in Z[x] or in Q[x].

    The output is the resultant of f, g computed recursively
    by polynomial divisions in Q[x], using the function rem.
    See Cohen's book p. 281.

    References:
    ===========
    1. J. S. Cohen: Computer Algebra and Symbolic Computation
     - Mathematical Methods. A. K. Peters, 2003.
    

## res_q#if:m < n/elif:n == 0 {trail}
g is a constant

## res_z {doc}

    The input polynomials f, g are in Z[x] or in Q[x].

    The output is the resultant of f, g computed recursively
    by polynomial divisions in Z[x], using the function prem().
    See Cohen's book p. 283.

    References:
    ===========
    1. J. S. Cohen: Computer Algebra and Symbolic Computation
     - Mathematical Methods. A. K. Peters, 2003.
    

## res_z#if:m < n/elif:n == 0 {trail}
g is a constant

## sign_seq {doc}

    Given a sequence of polynomials poly_seq, it returns
    the sequence of signs of the leading coefficients of
    the polynomials in poly_seq.

    

## bezout {doc}

    The input polynomials p, q are in Z[x] or in Q[x]. Let
    mx = max( degree(p, x) , degree(q, x) ).

    The default option bezout(p, q, x, method='bz') returns Bezout's
    symmetric matrix of p and q, of dimensions (mx) x (mx). The
    determinant of this matrix is equal to the determinant of sylvester2,
    Sylvester's matrix of 1853, whose dimensions are (2*mx) x (2*mx);
    however the subresultants of these two matrices may differ.

    The other option, bezout(p, q, x, 'prs'), is of interest to us
    in this module because it returns a matrix equivalent to sylvester2.
    In this case all subresultants of the two matrices are identical.

    Both the subresultant polynomial remainder sequence (prs) and
    the modified subresultant prs of p and q can be computed by
    evaluating determinants of appropriately selected submatrices of
    bezout(p, q, x, 'prs') --- one determinant per coefficient of the
    remainder polynomials.

    The matrices bezout(p, q, x, 'bz') and bezout(p, q, x, 'prs')
    are related by the formula

    bezout(p, q, x, 'prs') =
    backward_eye(deg(p)) * bezout(p, q, x, 'bz') * backward_eye(deg(p)),

    where backward_eye() is the backward identity function.

    References
    ==========
    1. G.M.Diaz-Toca,L.Gonzalez-Vega: Various New Expressions for Subresultants
    and Their Applications. Appl. Algebra in Engin., Communic. and Comp.,
    Vol. 15, 233-266, 2004.

    

## bezout#assign:m, n {lead}
obtain degrees of polys

## bezout#if:m == n and n < 0 {lead}
Special cases:
A:: case m = n < 0 (i.e. both polys are 0)

## bezout#if:m == n and n == 0 {lead}
B:: case m = n = 0  (i.e. both polys are constants)

## bezout#if:m == 0 and n < 0 {lead}
C:: m == 0 and n < 0 or m < 0 and n == 0
(i.e. one poly is constant and the other is 0)

## bezout#if:m >= 1 and n < 0 {lead}
D:: m >= 1 and n < 0 or m < 0 and n >=1
(i.e. one poly is of degree >=1 and the other is 0)

## bezout#assign:expr {lead}
expr is 0 when x = y

## bezout#assign:poly {lead}
hence expr is exactly divisible by x - y

## bezout#assign:mx {lead}
form Bezout matrix and store them in B as indicated to get
the LC coefficient of each poly either in the first position
of each row (method='prs') or in the last (method='bz').

## backward_eye {doc}

    Returns the backward identity matrix of dimensions n x n.

    Needed to "turn" the Bezout matrices
    so that the leading coefficients are first.
    See docstring of the function bezout(p, q, x, method='bz').
    

## backward_eye#assign:M/arg:n {trail}
identity matrix of order n

## subresultants_bezout {doc}

    The input polynomials p, q are in Z[x] or in Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the subresultant polynomial remainder sequence
    of p, q by evaluating determinants of appropriately selected
    submatrices of bezout(p, q, x, 'prs'). The dimensions of the
    latter are deg(p) x deg(p).

    Each coefficient is computed by evaluating the determinant of the
    corresponding submatrix of bezout(p, q, x, 'prs').

    bezout(p, q, x, 'prs) is used instead of sylvester(p, q, x, 1),
    Sylvester's matrix of 1840, because the dimensions of the latter
    are (deg(p) + deg(q)) x (deg(p) + deg(q)).

    If the subresultant prs is complete, then the output coincides
    with the Euclidean sequence of the polynomials p, q.

    References
    ==========
    1. G.M.Diaz-Toca,L.Gonzalez-Vega: Various New Expressions for Subresultants
    and Their Applications. Appl. Algebra in Engin., Communic. and Comp.,
    Vol. 15, 233-266, 2004.

    

## subresultants_bezout#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## subresultants_bezout#if:n == 0 and m == 0 {lead}
make sure proper degrees

## subresultants_bezout#assign:SR_L/item:f {trail}
subresultant list

## subresultants_bezout#assign:B {lead}
form the bezout matrix

## subresultants_bezout#if:degF > degG {lead}
pick appropriate submatrices of B
and form subresultant polys

## subresultants_bezout#while:j <= degF/call:SR_L.append {lead}
apply Theorem 2.1 in the paper by Toca & Vega 2004
to get correct signs

## modified_subresultants_bezout {doc}

    The input polynomials p, q are in Z[x] or in Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the modified subresultant polynomial remainder sequence
    of p, q by evaluating determinants of appropriately selected
    submatrices of bezout(p, q, x, 'prs'). The dimensions of the
    latter are deg(p) x deg(p).

    Each coefficient is computed by evaluating the determinant of the
    corresponding submatrix of bezout(p, q, x, 'prs').

    bezout(p, q, x, 'prs') is used instead of sylvester(p, q, x, 2),
    Sylvester's matrix of 1853, because the dimensions of the latter
    are 2*deg(p) x 2*deg(p).

    If the modified subresultant prs is complete, and LC( p ) > 0, the output
    coincides with the (generalized) Sturm's sequence of the polynomials p, q.

    References
    ==========
    1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Sturm Sequences
    and Modified Subresultant Polynomial Remainder Sequences.''
    Serdica Journal of Computing, Vol. 8, No 1, 29-46, 2014.

    2. G.M.Diaz-Toca,L.Gonzalez-Vega: Various New Expressions for Subresultants
    and Their Applications. Appl. Algebra in Engin., Communic. and Comp.,
    Vol. 15, 233-266, 2004.


    

## modified_subresultants_bezout#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## modified_subresultants_bezout#if:n == 0 and m == 0 {lead}
make sure proper degrees

## modified_subresultants_bezout#assign:SR_L/item:f {trail}
subresultant list

## modified_subresultants_bezout#assign:B {lead}
form the bezout matrix

## modified_subresultants_bezout#if:degF > degG {lead}
pick appropriate submatrices of B
and form subresultant polys

## modified_subresultants_bezout#while:j <= degF/call:SR_L.append {lead}
\# Theorem 2.1 in the paper by Toca & Vega 2004 is _not needed_
\# in this case since
\# the bezout matrix is equivalent to sylvester2

## sturm_pg {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the (generalized) Sturm sequence of p and q in Z[x] or Q[x].
    If q = diff(p, x, 1) it is the usual Sturm sequence.

    A. If method == 0, default, the remainder coefficients of the sequence
       are (in absolute value) ``modified'' subresultants, which for non-monic
       polynomials are greater than the coefficients of the corresponding
       subresultants by the factor Abs(LC(p)**( deg(p)- deg(q))).

    B. If method == 1, the remainder coefficients of the sequence are (in
       absolute value) subresultants, which for non-monic polynomials are
       smaller than the coefficients of the corresponding ``modified''
       subresultants by the factor Abs(LC(p)**( deg(p)- deg(q))).

    If the Sturm sequence is complete, method=0 and LC( p ) > 0, the coefficients
    of the polynomials in the sequence are ``modified'' subresultants.
    That is, they are  determinants of appropriately selected submatrices of
    sylvester2, Sylvester's matrix of 1853. In this case the Sturm sequence
    coincides with the ``modified'' subresultant prs, of the polynomials
    p, q.

    If the Sturm sequence is incomplete and method=0 then the signs of the
    coefficients of the polynomials in the sequence may differ from the signs
    of the coefficients of the corresponding polynomials in the ``modified''
    subresultant prs; however, the absolute values are the same.

    To compute the coefficients, no determinant evaluation takes place. Instead,
    polynomial divisions in Q[x] are performed, using the function rem(p, q, x);
    the coefficients of the remainders computed this way become (``modified'')
    subresultants with the help of the Pell-Gordon Theorem of 1917.
    See also the function euclid_pg(p, q, x).

    References
    ==========
    1. Pell A. J., R. L. Gordon. The Modified Remainders Obtained in Finding
    the Highest Common Factor of Two Polynomials. Annals of MatheMatics,
    Second Series, 18 (1917), No. 4, 188-193.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Sturm Sequences
    and Modified Subresultant Polynomial Remainder Sequences.''
    Serdica Journal of Computing, Vol. 8, No 1, 29-46, 2014.

    

## sturm_pg#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## sturm_pg#assign:d0 {lead}
make sure proper degrees

## sturm_pg#assign:flag {lead}
make sure LC(p) > 0

## sturm_pg#assign:lcf {lead}
initialize

## sturm_pg#assign:lcf {trail}
lcf * subr = modified subr

## sturm_pg#assign:a0, a1/item:p {trail}
the input polys

## sturm_pg#assign:sturm_seq/item:a0 {trail}
the output list

## sturm_pg#assign:del0 {trail}
degree difference

## sturm_pg#assign:rho1/arg:a1 {trail}
leading coeff of a1

## sturm_pg#assign:exp_deg {trail}
expected degree of a2

## sturm_pg#assign:a2 {trail}
first remainder

## sturm_pg#assign:rho2/arg:a2 {trail}
leading coeff of a2

## sturm_pg#assign:d2/arg:a2 {trail}
actual degree of a2

## sturm_pg#assign:deg_diff_new {trail}
expected - actual degree

## sturm_pg#assign:del1 {trail}
degree difference

## sturm_pg#assign:mul_fac_old {lead}
mul_fac is the factor by which a2 is multiplied to
get integer coefficients

## sturm_pg#if:method == 0 {lead}
append accordingly

## sturm_pg#assign:deg_diff_old {lead}
main loop

## sturm_pg#while:d2 > 0/assign:a0, a1, d0, d1/item:a1 {trail}
update polys and degrees

## sturm_pg#while:d2 > 0/assign:del0 {trail}
update degree difference

## sturm_pg#while:d2 > 0/assign:exp_deg {trail}
new expected degree

## sturm_pg#while:d2 > 0/assign:a2 {trail}
new remainder

## sturm_pg#while:d2 > 0/assign:rho3/arg:a2 {trail}
leading coeff of a2

## sturm_pg#while:d2 > 0/assign:d2/arg:a2 {trail}
actual degree of a2

## sturm_pg#while:d2 > 0/assign:deg_diff_new {trail}
expected - actual degree

## sturm_pg#while:d2 > 0/assign:del1 {trail}
degree difference

## sturm_pg#while:d2 > 0/assign:expo_old {lead}
take into consideration the power
rho1**deg_diff_old that was "left out"

## sturm_pg#while:d2 > 0/assign:expo_old {trail}
rho1 raised to this power

## sturm_pg#while:d2 > 0/assign:expo_new {trail}
rho2 raised to this power

## sturm_pg#while:d2 > 0/assign:mul_fac_new {lead}
update variables and append

## sturm_pg#if:flag {trail}
change the sign of the sequence

## sturm_pg#assign:m {lead}
gcd is of degree > 0 ?

## sturm_q {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the (generalized) Sturm sequence of p and q in Q[x].
    Polynomial divisions in Q[x] are performed, using the function rem(p, q, x).

    The coefficients of the polynomials in the Sturm sequence can be uniquely
    determined from the corresponding coefficients of the polynomials found
    either in:

        (a) the ``modified'' subresultant prs, (references 1, 2)

    or in

        (b) the subresultant prs (reference 3).

    References
    ==========
    1. Pell A. J., R. L. Gordon. The Modified Remainders Obtained in Finding
    the Highest Common Factor of Two Polynomials. Annals of MatheMatics,
    Second Series, 18 (1917), No. 4, 188-193.

    2 Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Sturm Sequences
    and Modified Subresultant Polynomial Remainder Sequences.''
    Serdica Journal of Computing, Vol. 8, No 1, 29-46, 2014.

    3. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``A Basic Result
    on the Theory of Subresultants.'' Serdica Journal of Computing 10 (2016), No.1, 31-48.

    

## sturm_q#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## sturm_q#assign:d0 {lead}
make sure proper degrees

## sturm_q#assign:flag {lead}
make sure LC(p) > 0

## sturm_q#assign:a0, a1 {lead}
initialize

## sturm_q#assign:a0, a1/item:p {trail}
the input polys

## sturm_q#assign:sturm_seq/item:a0 {trail}
the output list

## sturm_q#assign:a2 {trail}
first remainder

## sturm_q#assign:d2/arg:a2 {trail}
degree of a2

## sturm_q#while:d2 > 0 {lead}
main loop

## sturm_q#while:d2 > 0/assign:a0, a1, d0, d1/item:a1 {trail}
update polys and degrees

## sturm_q#while:d2 > 0/assign:a2 {trail}
new remainder

## sturm_q#while:d2 > 0/assign:d2/arg:a2 {trail}
actual degree of a2

## sturm_q#if:flag {trail}
change the sign of the sequence

## sturm_q#assign:m {lead}
gcd is of degree > 0 ?

## sturm_amv {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the (generalized) Sturm sequence of p and q in Z[x] or Q[x].
    If q = diff(p, x, 1) it is the usual Sturm sequence.

    A. If method == 0, default, the remainder coefficients of the
       sequence are (in absolute value) ``modified'' subresultants, which
       for non-monic polynomials are greater than the coefficients of the
       corresponding subresultants by the factor Abs(LC(p)**( deg(p)- deg(q))).

    B. If method == 1, the remainder coefficients of the sequence are (in
       absolute value) subresultants, which for non-monic polynomials are
       smaller than the coefficients of the corresponding ``modified''
       subresultants by the factor Abs( LC(p)**( deg(p)- deg(q)) ).

    If the Sturm sequence is complete, method=0 and LC( p ) > 0, then the
    coefficients of the polynomials in the sequence are ``modified'' subresultants.
    That is, they are  determinants of appropriately selected submatrices of
    sylvester2, Sylvester's matrix of 1853. In this case the Sturm sequence
    coincides with the ``modified'' subresultant prs, of the polynomials
    p, q.

    If the Sturm sequence is incomplete and method=0 then the signs of the
    coefficients of the polynomials in the sequence may differ from the signs
    of the coefficients of the corresponding polynomials in the ``modified''
    subresultant prs; however, the absolute values are the same.

    To compute the coefficients, no determinant evaluation takes place.
    Instead, we first compute the euclidean sequence  of p and q using
    euclid_amv(p, q, x) and then: (a) change the signs of the remainders in the
    Euclidean sequence according to the pattern "-, -, +, +, -, -, +, +,..."
    (see Lemma 1 in the 1st reference or Theorem 3 in the 2nd reference)
    and (b) if method=0, assuming deg(p) > deg(q), we multiply the remainder
    coefficients of the Euclidean sequence times the factor
    Abs( LC(p)**( deg(p)- deg(q)) ) to make them modified subresultants.
    See also the function sturm_pg(p, q, x).

    References
    ==========
    1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``A Basic Result
    on the Theory of Subresultants.'' Serdica Journal of Computing 10 (2016), No.1, 31-48.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``On the Remainders
    Obtained in Finding the Greatest Common Divisor of Two Polynomials.'' Serdica
    Journal of Computing 9(2) (2015), 123-138.

    3. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Subresultant Polynomial
    Remainder Sequences Obtained by Polynomial Divisions in Q[x] or in Z[x].''
    Serdica Journal of Computing 10 (2016), No.3-4, 197-217.

    

## sturm_amv#assign:prs {lead}
compute the euclidean sequence

## sturm_amv#if:prs == [] or len(prs) == 2 {lead}
defensive

## sturm_amv#assign:lcf {lead}
the coefficients in prs are subresultants and hence are smaller
than the corresponding subresultants by the factor
Abs( LC(prs[0])**( deg(prs[0]) - deg(prs[1])) ); Theorem 2, 2nd reference.

## sturm_amv#assign:sturm_seq {lead}
the signs of the first two polys in the sequence stay the same

## sturm_amv#assign:flag {lead}
change the signs according to "-, -, +, +, -, -, +, +,..."
and multiply times lcf if needed

## sturm_amv#if:method == 0 and lcf > 1 {lead}
subresultants or modified subresultants?

## euclid_pg {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the Euclidean sequence of p and q in Z[x] or Q[x].

    If the Euclidean sequence is complete the coefficients of the polynomials
    in the sequence are subresultants. That is, they are  determinants of
    appropriately selected submatrices of sylvester1, Sylvester's matrix of 1840.
    In this case the Euclidean sequence coincides with the subresultant prs
    of the polynomials p, q.

    If the Euclidean sequence is incomplete the signs of the coefficients of the
    polynomials in the sequence may differ from the signs of the coefficients of
    the corresponding polynomials in the subresultant prs; however, the absolute
    values are the same.

    To compute the Euclidean sequence, no determinant evaluation takes place.
    We first compute the (generalized) Sturm sequence  of p and q using
    sturm_pg(p, q, x, 1), in which case the coefficients are (in absolute value)
    equal to subresultants. Then we change the signs of the remainders in the
    Sturm sequence according to the pattern "-, -, +, +, -, -, +, +,..." ;
    see Lemma 1 in the 1st reference or Theorem 3 in the 2nd reference as well as
    the function sturm_pg(p, q, x).

    References
    ==========
    1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``A Basic Result
    on the Theory of Subresultants.'' Serdica Journal of Computing 10 (2016), No.1, 31-48.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``On the Remainders
    Obtained in Finding the Greatest Common Divisor of Two Polynomials.'' Serdica
    Journal of Computing 9(2) (2015), 123-138.

    3. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Subresultant Polynomial
    Remainder Sequences Obtained by Polynomial Divisions in Q[x] or in Z[x].''
    Serdica Journal of Computing 10 (2016), No.3-4, 197-217.
    

## euclid_pg#assign:prs {lead}
compute the sturmian sequence using the Pell-Gordon (or AMV) theorem
with the coefficients in the prs being (in absolute value) subresultants

## euclid_pg#assign:prs/arg:p {trail}
\# any other method would do

## euclid_pg#if:prs == [] or len(prs) == 2 {lead}
defensive

## euclid_pg#assign:euclid_seq {lead}
the signs of the first two polys in the sequence stay the same

## euclid_pg#assign:flag {lead}
change the signs according to "-, -, +, +, -, -, +, +,..."

## euclid_q {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the Euclidean sequence of p and q in Q[x].
    Polynomial divisions in Q[x] are performed, using the function rem(p, q, x).

    The coefficients of the polynomials in the Euclidean sequence can be uniquely
    determined from the corresponding coefficients of the polynomials found
    either in:

        (a) the ``modified'' subresultant polynomial remainder sequence,
    (references 1, 2)

    or in

        (b) the subresultant polynomial remainder sequence (references 3).

    References
    ==========
    1. Pell A. J., R. L. Gordon. The Modified Remainders Obtained in Finding
    the Highest Common Factor of Two Polynomials. Annals of MatheMatics,
    Second Series, 18 (1917), No. 4, 188-193.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Sturm Sequences
    and Modified Subresultant Polynomial Remainder Sequences.''
    Serdica Journal of Computing, Vol. 8, No 1, 29-46, 2014.

    3. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``A Basic Result
    on the Theory of Subresultants.'' Serdica Journal of Computing 10 (2016), No.1, 31-48.

    

## euclid_q#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## euclid_q#assign:d0 {lead}
make sure proper degrees

## euclid_q#assign:flag {lead}
make sure LC(p) > 0

## euclid_q#assign:a0, a1 {lead}
initialize

## euclid_q#assign:a0, a1/item:p {trail}
the input polys

## euclid_q#assign:euclid_seq/item:a0 {trail}
the output list

## euclid_q#assign:a2/arg:a0 {trail}
first remainder

## euclid_q#assign:d2/arg:a2 {trail}
degree of a2

## euclid_q#while:d2 > 0 {lead}
main loop

## euclid_q#while:d2 > 0/assign:a0, a1, d0, d1/item:a1 {trail}
update polys and degrees

## euclid_q#while:d2 > 0/assign:a2/arg:a0 {trail}
new remainder

## euclid_q#while:d2 > 0/assign:d2/arg:a2 {trail}
actual degree of a2

## euclid_q#if:flag {trail}
change the sign of the sequence

## euclid_q#assign:m {lead}
gcd is of degree > 0 ?

## euclid_amv {doc}

    f, g are polynomials in Z[x] or Q[x]. It is assumed
    that degree(f, x) >= degree(g, x).

    Computes the Euclidean sequence of p and q in Z[x] or Q[x].

    If the Euclidean sequence is complete the coefficients of the polynomials
    in the sequence are subresultants. That is, they are  determinants of
    appropriately selected submatrices of sylvester1, Sylvester's matrix of 1840.
    In this case the Euclidean sequence coincides with the subresultant prs,
    of the polynomials p, q.

    If the Euclidean sequence is incomplete the signs of the coefficients of the
    polynomials in the sequence may differ from the signs of the coefficients of
    the corresponding polynomials in the subresultant prs; however, the absolute
    values are the same.

    To compute the coefficients, no determinant evaluation takes place.
    Instead, polynomial divisions in Z[x] or Q[x] are performed, using
    the function rem_z(f, g, x);  the coefficients of the remainders
    computed this way become subresultants with the help of the
    Collins-Brown-Traub formula for coefficient reduction.

    References
    ==========
    1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``A Basic Result
    on the Theory of Subresultants.'' Serdica Journal of Computing 10 (2016), No.1, 31-48.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Subresultant Polynomial
    remainder Sequences Obtained by Polynomial Divisions in Q[x] or in Z[x].''
    Serdica Journal of Computing 10 (2016), No.3-4, 197-217.

    

## euclid_amv#if:f == 0 or g == 0 {lead}
make sure neither f nor g is 0

## euclid_amv#assign:d0 {lead}
make sure proper degrees

## euclid_amv#assign:a0 {lead}
initialize

## euclid_amv#assign:i {lead}
compute the first polynomial of the prs

## euclid_amv#assign:a2 {trail}
first remainder

## euclid_amv#assign:d2/arg:a2 {trail}
actual degree of a2

## euclid_amv#while:d2 >= 1 {lead}
main loop

## euclid_amv#while:d2 >= 1/assign:a0, a1, d0, d1/item:a1 {trail}
update polys and degrees

## euclid_amv#while:d2 >= 1/assign:d2/arg:a2 {trail}
actual degree of a2

## euclid_amv#assign:m {lead}
gcd is of degree > 0 ?

## modified_subresultants_pg {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the ``modified'' subresultant prs of p and q in Z[x] or Q[x];
    the coefficients of the polynomials in the sequence are
    ``modified'' subresultants. That is, they are  determinants of appropriately
    selected submatrices of sylvester2, Sylvester's matrix of 1853.

    To compute the coefficients, no determinant evaluation takes place. Instead,
    polynomial divisions in Q[x] are performed, using the function rem(p, q, x);
    the coefficients of the remainders computed this way become ``modified''
    subresultants with the help of the Pell-Gordon Theorem of 1917.

    If the ``modified'' subresultant prs is complete, and LC( p ) > 0, it coincides
    with the (generalized) Sturm sequence of the polynomials p, q.

    References
    ==========
    1. Pell A. J., R. L. Gordon. The Modified Remainders Obtained in Finding
    the Highest Common Factor of Two Polynomials. Annals of MatheMatics,
    Second Series, 18 (1917), No. 4, 188-193.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Sturm Sequences
    and Modified Subresultant Polynomial Remainder Sequences.''
    Serdica Journal of Computing, Vol. 8, No 1, 29-46, 2014.

    

## modified_subresultants_pg#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## modified_subresultants_pg#assign:d0 {lead}
make sure proper degrees

## modified_subresultants_pg#assign:k~1 {lead}
initialize

## modified_subresultants_pg#assign:k~1/arg:'k' {trail}
index in summation formula

## modified_subresultants_pg#assign:u_list {trail}
of elements (-1)**u_i

## modified_subresultants_pg#assign:subres_l/item:p {trail}
mod. subr. prs output list

## modified_subresultants_pg#assign:a0, a1/item:p {trail}
the input polys

## modified_subresultants_pg#assign:del0 {trail}
degree difference

## modified_subresultants_pg#assign:degdif {trail}
save it

## modified_subresultants_pg#assign:rho_1/arg:a0 {trail}
lead. coeff (a0)

## modified_subresultants_pg#assign:rho_list_minus_1 {lead}
Initialize Pell-Gordon variables

## modified_subresultants_pg#assign:rho_list_minus_1/arg:LC(a0, x)/arg:a0 {trail}
sign of LC(a0)

## modified_subresultants_pg#assign:rho1/arg:a1 {trail}
leading coeff of a1

## modified_subresultants_pg#assign:rho_list/item:sign(rho1)/arg:rho1 {trail}
of signs

## modified_subresultants_pg#assign:p_list/item:del0 {trail}
of degree differences

## modified_subresultants_pg#assign:u~1/arg:(k, 1, p_list[0])/item:k {trail}
value of u

## modified_subresultants_pg#call:u_list.append~1/arg:u {trail}
of u values

## modified_subresultants_pg#assign:v~1/arg:p_list {trail}
v value

## modified_subresultants_pg#assign:exp_deg {lead}
first remainder

## modified_subresultants_pg#assign:exp_deg {trail}
expected degree of a2

## modified_subresultants_pg#assign:a2 {trail}
first remainder

## modified_subresultants_pg#assign:rho2/arg:a2 {trail}
leading coeff of a2

## modified_subresultants_pg#assign:d2/arg:a2 {trail}
actual degree of a2

## modified_subresultants_pg#assign:deg_diff_new {trail}
expected - actual degree

## modified_subresultants_pg#assign:del1 {trail}
degree difference

## modified_subresultants_pg#assign:mul_fac_old {lead}
mul_fac is the factor by which a2 is multiplied to
get integer coefficients

## modified_subresultants_pg#call:p_list.append {lead}
update Pell-Gordon variables

## modified_subresultants_pg#call:p_list.append/arg:1 + deg_diff_new {trail}
deg_diff_new is 0 for complete seq

## modified_subresultants_pg#assign:num~1 {lead}
apply Pell-Gordon formula (7) in second reference

## modified_subresultants_pg#assign:num~1 {trail}
numerator of fraction

## modified_subresultants_pg#if:deg_diff_new == 0 {lead}
denominator depends on complete / incomplete seq

## modified_subresultants_pg#if:deg_diff_new == 0 {trail}
complete seq

## modified_subresultants_pg#if:deg_diff_new == 0/else {trail}
incomplete seq

## modified_subresultants_pg#if:sign(num / den) > 0 {lead}
the sign of the determinant depends on sg(num / den)

## modified_subresultants_pg#assign:k~2 {lead}
update Pell-Gordon variables

## modified_subresultants_pg#while:d2 > 0 {lead}
main loop

## modified_subresultants_pg#while:d2 > 0/assign:a0, a1, d0, d1/item:a1 {trail}
update polys and degrees

## modified_subresultants_pg#while:d2 > 0/assign:del0 {trail}
update degree difference

## modified_subresultants_pg#while:d2 > 0/assign:exp_deg {trail}
new expected degree

## modified_subresultants_pg#while:d2 > 0/assign:a2 {trail}
new remainder

## modified_subresultants_pg#while:d2 > 0/assign:rho3/arg:a2 {trail}
leading coeff of a2

## modified_subresultants_pg#while:d2 > 0/assign:d2/arg:a2 {trail}
actual degree of a2

## modified_subresultants_pg#while:d2 > 0/assign:deg_diff_new {trail}
expected - actual degree

## modified_subresultants_pg#while:d2 > 0/assign:del1 {trail}
degree difference

## modified_subresultants_pg#while:d2 > 0/assign:expo_old {lead}
take into consideration the power
rho1**deg_diff_old that was "left out"

## modified_subresultants_pg#while:d2 > 0/assign:expo_old {trail}
rho1 raised to this power

## modified_subresultants_pg#while:d2 > 0/assign:expo_new {trail}
rho2 raised to this power

## modified_subresultants_pg#while:d2 > 0/assign:deg_diff_old, mul_fac_old {lead}
update variables

## modified_subresultants_pg#while:d2 > 0/call:p_list.append {lead}
update Pell-Gordon variables

## modified_subresultants_pg#while:d2 > 0/call:p_list.append/arg:1 + deg_diff_new {trail}
deg_diff_new is 0 for complete seq

## modified_subresultants_pg#while:d2 > 0/assign:num~1 {lead}
apply Pell-Gordon formula (7) in second reference

## modified_subresultants_pg#while:d2 > 0/assign:num~1 {trail}
numerator

## modified_subresultants_pg#while:d2 > 0/if:deg_diff_new == 0 {lead}
denominator depends on complete / incomplete seq

## modified_subresultants_pg#while:d2 > 0/if:deg_diff_new == 0 {trail}
complete seq

## modified_subresultants_pg#while:d2 > 0/if:deg_diff_new == 0/else {trail}
incomplete seq

## modified_subresultants_pg#while:d2 > 0/if:sign(num / den) > 0 {lead}
the sign of the determinant depends on sg(num / den)

## modified_subresultants_pg#while:d2 > 0/assign:k {lead}
update Pell-Gordon variables

## modified_subresultants_pg#assign:m~1 {lead}
gcd is of degree > 0 ?

## modified_subresultants_pg#assign:m~2 {lead}
LC( p ) < 0

## modified_subresultants_pg#assign:m~2/arg:subres_l {trail}
list may be shorter now due to deg(gcd ) > 0

## subresultants_pg {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the subresultant prs of p and q in Z[x] or Q[x], from
    the modified subresultant prs of p and q.

    The coefficients of the polynomials in these two sequences differ only
    in sign and the factor LC(p)**( deg(p)- deg(q)) as stated in
    Theorem 2 of the reference.

    The coefficients of the polynomials in the output sequence are
    subresultants. That is, they are  determinants of appropriately
    selected submatrices of sylvester1, Sylvester's matrix of 1840.

    If the subresultant prs is complete, then it coincides with the
    Euclidean sequence of the polynomials p, q.

    References
    ==========
    1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: "On the Remainders
    Obtained in Finding the Greatest Common Divisor of Two Polynomials."
    Serdica Journal of Computing 9(2) (2015), 123-138.

    

## subresultants_pg#assign:lst {lead}
compute the modified subresultant prs

## subresultants_pg#assign:lst/arg:p {trail}
\# any other method would do

## subresultants_pg#if:lst == [] or len(lst) == 2 {lead}
defensive

## subresultants_pg#assign:lcf {lead}
the coefficients in lst are modified subresultants and, hence, are
greater than those of the corresponding subresultants by the factor
LC(lst[0])**( deg(lst[0]) - deg(lst[1])); see Theorem 2 in reference.

## subresultants_pg#assign:subr_seq {lead}
Initialize the subresultant prs list

## subresultants_pg#assign:deg_seq {lead}
compute the degree sequences m_i and j_i of Theorem 2 in reference.

## subresultants_pg#assign:fact {lead}
compute the AMV factors of Theorem 2 in reference.

## subresultants_pg#assign:lst_s {lead}
shortened list without the first two polys

## subresultants_pg#assign:m {lead}
poly lst_s[k] is multiplied times fact[k], divided by lcf
and appended to the subresultant prs list

## subresultants_amv_q {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the subresultant prs of p and q in Q[x];
    the coefficients of the polynomials in the sequence are
    subresultants. That is, they are  determinants of appropriately
    selected submatrices of sylvester1, Sylvester's matrix of 1840.

    To compute the coefficients, no determinant evaluation takes place.
    Instead, polynomial divisions in Q[x] are performed, using the
    function rem(p, q, x);  the coefficients of the remainders
    computed this way become subresultants with the help of the
    Akritas-Malaschonok-Vigklas Theorem of 2015.

    If the subresultant prs is complete, then it coincides with the
    Euclidean sequence of the polynomials p, q.

    References
    ==========
    1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``A Basic Result
    on the Theory of Subresultants.'' Serdica Journal of Computing 10 (2016), No.1, 31-48.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Subresultant Polynomial
    remainder Sequences Obtained by Polynomial Divisions in Q[x] or in Z[x].''
    Serdica Journal of Computing 10 (2016), No.3-4, 197-217.

    

## subresultants_amv_q#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## subresultants_amv_q#assign:d0 {lead}
make sure proper degrees

## subresultants_amv_q#assign:i, s {lead}
initialize

## subresultants_amv_q#assign:i, s/item:0~1 {trail}
counters for remainders & odd elements

## subresultants_amv_q#assign:p_odd_index_sum {trail}
contains the sum of p_1, p_3, etc

## subresultants_amv_q#assign:subres_l/item:p {trail}
subresultant prs output list

## subresultants_amv_q#assign:a0, a1/item:p {trail}
the input polys

## subresultants_amv_q#assign:sigma1/arg:a1 {trail}
leading coeff of a1

## subresultants_amv_q#assign:p0 {trail}
degree difference

## subresultants_amv_q#while:d2 > 0 {lead}
main loop

## subresultants_amv_q#while:d2 > 0/assign:a2/arg:a0 {trail}
new remainder

## subresultants_amv_q#while:d2 > 0/assign:mul_fac {lead}
new mul_fac

## subresultants_amv_q#while:d2 > 0/assign:num {lead}
\# compute the sign of the first fraction in formula (9) of the paper
numerator

## subresultants_amv_q#while:d2 > 0/assign:den {lead}
denominator

## subresultants_amv_q#while:d2 > 0/if:sign(num / den) > 0 {lead}
the sign of the determinant depends on sign( num / den ) != 0

## subresultants_amv_q#while:d2 > 0/if:p1 - 1 > 0 {lead}
\# bring into mul_fac the missing power of sigma if there was a degree gap

## subresultants_amv_q#while:d2 > 0/assign:a0, a1, d0, d1 {lead}
update AMV variables

## subresultants_amv_q#while:d2 > 0/if:i%2 == 1/assign:p_odd_index_sum {trail}
p_i has odd index

## subresultants_amv_q#assign:m {lead}
gcd is of degree > 0 ?

## compute_sign {doc}

    base != 0 and expo >= 0 are integers;

    returns the sign of base**expo without
    evaluating the power itself!
    

## rem_z {doc}

    Intended mainly for p, q polynomials in Z[x] so that,
    on dividing p by q, the remainder will also be in Z[x]. (However,
    it also works fine for polynomials in Q[x].) It is assumed
    that degree(p, x) >= degree(q, x).

    It premultiplies p by the _absolute_ value of the leading coefficient
    of q, raised to the power deg(p) - deg(q) + 1 and then performs
    polynomial division in Q[x], using the function rem(p, q, x).

    By contrast the function prem(p, q, x) does _not_ use the absolute
    value of the leading coefficient of q.
    This results not only in ``messing up the signs'' of the Euclidean and
    Sturmian prs's as mentioned in the second reference,
    but also in violation of the main results of the first and third
    references --- Theorem 4 and Theorem 1 respectively. Theorems 4 and 1
    establish a one-to-one correspondence between the Euclidean and the
    Sturmian prs of p, q, on one hand, and the subresultant prs of p, q,
    on the other.

    References
    ==========
    1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``On the Remainders
    Obtained in Finding the Greatest Common Divisor of Two Polynomials.''
    Serdica Journal of Computing, 9(2) (2015), 123-138.

    2. http://planetMath.org/sturmstheorem

    3. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``A Basic Result on
    the Theory of Subresultants.'' Serdica Journal of Computing 10 (2016), No.1, 31-48.

    

## quo_z {doc}

    Intended mainly for p, q polynomials in Z[x] so that,
    on dividing p by q, the quotient will also be in Z[x]. (However,
    it also works fine for polynomials in Q[x].) It is assumed
    that degree(p, x) >= degree(q, x).

    It premultiplies p by the _absolute_ value of the leading coefficient
    of q, raised to the power deg(p) - deg(q) + 1 and then performs
    polynomial division in Q[x], using the function quo(p, q, x).

    By contrast the function pquo(p, q, x) does _not_ use the absolute
    value of the leading coefficient of q.

    See also function rem_z(p, q, x) for additional comments and references.

    

## subresultants_amv {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(f, x) >= degree(g, x).

    Computes the subresultant prs of p and q in Z[x] or Q[x];
    the coefficients of the polynomials in the sequence are
    subresultants. That is, they are  determinants of appropriately
    selected submatrices of sylvester1, Sylvester's matrix of 1840.

    To compute the coefficients, no determinant evaluation takes place.
    Instead, polynomial divisions in Z[x] or Q[x] are performed, using
    the function rem_z(p, q, x);  the coefficients of the remainders
    computed this way become subresultants with the help of the
    Akritas-Malaschonok-Vigklas Theorem of 2015 and the Collins-Brown-
    Traub formula for coefficient reduction.

    If the subresultant prs is complete, then it coincides with the
    Euclidean sequence of the polynomials p, q.

    References
    ==========
    1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``A Basic Result
    on the Theory of Subresultants.'' Serdica Journal of Computing 10 (2016), No.1, 31-48.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Subresultant Polynomial
    remainder Sequences Obtained by Polynomial Divisions in Q[x] or in Z[x].''
    Serdica Journal of Computing 10 (2016), No.3-4, 197-217.

    

## subresultants_amv#if:f == 0 or g == 0 {lead}
make sure neither f nor g is 0

## subresultants_amv#assign:d0 {lead}
make sure proper degrees

## subresultants_amv#assign:a0 {lead}
initialize

## subresultants_amv#assign:sigma1 {lead}
initialize AMV variables

## subresultants_amv#assign:sigma1/arg:a1 {trail}
leading coeff of a1

## subresultants_amv#assign:i, s/item:0~1 {trail}
counters for remainders & odd elements

## subresultants_amv#assign:p_odd_index_sum {trail}
contains the sum of p_1, p_3, etc

## subresultants_amv#assign:i {lead}
compute the first polynomial of the prs

## subresultants_amv#assign:a2 {trail}
first remainder

## subresultants_amv#assign:sigma2/arg:a2 {trail}
leading coeff of a2

## subresultants_amv#assign:d2/arg:a2 {trail}
actual degree of a2

## subresultants_amv#assign:p1 {trail}
degree difference

## subresultants_amv#assign:sgn_den {lead}
sgn_den is the factor, the denominator 1st fraction of (9),
by which a2 is multiplied to get integer coefficients

## subresultants_amv#assign:psi {lead}
\# compute sign of the 1st fraction in formula (9) of the paper
numerator

## subresultants_amv#assign:den {lead}
denominator

## subresultants_amv#if:sign(num / den) > 0 {lead}
the sign of the determinant depends on sign(num / den) != 0

## subresultants_amv#if:p1 % 2 == 1 {lead}
update AMV variable

## subresultants_amv#if:p1 - 1 > 0 {lead}
bring in the missing power of sigma if there was gap

## subresultants_amv#while:d2 >= 1 {lead}
main loop

## subresultants_amv#while:d2 >= 1/if:i%2 == 1/assign:p_odd_index_sum {trail}
p_i has odd index

## subresultants_amv#while:d2 >= 1/assign:a0, a1, d0, d1/item:a1 {trail}
update polys and degrees

## subresultants_amv#while:d2 >= 1/assign:p0 {trail}
update degree difference

## subresultants_amv#while:d2 >= 1/assign:sigma3/arg:a2 {trail}
leading coeff of a2

## subresultants_amv#while:d2 >= 1/assign:d2/arg:a2 {trail}
actual degree of a2

## subresultants_amv#while:d2 >= 1/assign:p1 {trail}
degree difference

## subresultants_amv#while:d2 >= 1/assign:sigma1, sigma2 {lead}
update variables

## subresultants_amv#while:d2 >= 1/assign:sgn_den {lead}
new sgn_den

## subresultants_amv#while:d2 >= 1/assign:num {lead}
compute the sign of the first fraction in formula (9) of the paper
numerator

## subresultants_amv#while:d2 >= 1/assign:den {lead}
denominator

## subresultants_amv#while:d2 >= 1/if:sign(num / den) > 0 {lead}
the sign of the determinant depends on sign( num / den ) != 0

## subresultants_amv#while:d2 >= 1/if:p1 % 2 ==1 {lead}
update AMV variable

## subresultants_amv#while:d2 >= 1/if:p1 - 1 > 0 {lead}
bring in the missing power of sigma if there was gap

## subresultants_amv#assign:m {lead}
gcd is of degree > 0 ?

## modified_subresultants_amv {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the modified subresultant prs of p and q in Z[x] or Q[x],
    from the subresultant prs of p and q.
    The coefficients of the polynomials in the two sequences differ only
    in sign and the factor LC(p)**( deg(p)- deg(q)) as stated in
    Theorem 2 of the reference.

    The coefficients of the polynomials in the output sequence are
    modified subresultants. That is, they are  determinants of appropriately
    selected submatrices of sylvester2, Sylvester's matrix of 1853.

    If the modified subresultant prs is complete, and LC( p ) > 0, it coincides
    with the (generalized) Sturm's sequence of the polynomials p, q.

    References
    ==========
    1. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: "On the Remainders
    Obtained in Finding the Greatest Common Divisor of Two Polynomials."
    Serdica Journal of Computing, Serdica Journal of Computing, 9(2) (2015), 123-138.

    

## modified_subresultants_amv#assign:lst {lead}
compute the subresultant prs

## modified_subresultants_amv#assign:lst/arg:p {trail}
\# any other method would do

## modified_subresultants_amv#if:lst == [] or len(lst) == 2 {lead}
defensive

## modified_subresultants_amv#assign:lcf {lead}
the coefficients in lst are subresultants and, hence, smaller than those
of the corresponding modified subresultants by the factor
LC(lst[0])**( deg(lst[0]) - deg(lst[1])); see Theorem 2.

## modified_subresultants_amv#assign:subr_seq {lead}
Initialize the modified subresultant prs list

## modified_subresultants_amv#assign:deg_seq {lead}
compute the degree sequences m_i and j_i of Theorem 2

## modified_subresultants_amv#assign:fact {lead}
compute the AMV factors of Theorem 2

## modified_subresultants_amv#assign:lst_s {lead}
shortened list without the first two polys

## modified_subresultants_amv#assign:m {lead}
poly lst_s[k] is multiplied times fact[k] and times lcf
and appended to the subresultant prs list

## correct_sign {doc}

    Used in various subresultant prs algorithms.

    Evaluates the determinant, (a.k.a. subresultant) of a properly selected
    submatrix of s1, Sylvester's matrix of 1840, to get the correct sign
    and value of the leading coefficient of a given polynomial remainder.

    deg_f, deg_g are the degrees of the original polynomials p, q for which the
    matrix s1 = sylvester(p, q, x, 1) was constructed.

    rdel denotes the expected degree of the remainder; it is the number of
    rows to be deleted from each group of rows in s1 as described in the
    reference below.

    cdel denotes the expected degree minus the actual degree of the remainder;
    it is the number of columns to be deleted --- starting with the last column
    forming the square matrix --- from the matrix resulting after the row deletions.

    References
    ==========
    Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``Sturm Sequences
    and Modified Subresultant Polynomial Remainder Sequences.''
    Serdica Journal of Computing, Vol. 8, No 1, 29-46, 2014.

    

## correct_sign#assign:M/item::~1 {trail}
copy of matrix s1

## correct_sign#for:i in range(M.rows - deg_f - 1, M.rows - deg_f - rdel - 1, -1) {lead}
eliminate rdel rows from the first deg_g rows

## correct_sign#for:i in range(M.rows - 1, M.rows - rdel - 1, -1) {lead}
eliminate rdel rows from the last deg_f rows

## correct_sign#for:i in range(cdel) {lead}
eliminate cdel columns

## correct_sign#assign:Md {lead}
define submatrix

## subresultants_rem {doc}

    p, q are polynomials in Z[x] or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the subresultant prs of p and q in Z[x] or Q[x];
    the coefficients of the polynomials in the sequence are
    subresultants. That is, they are  determinants of appropriately
    selected submatrices of sylvester1, Sylvester's matrix of 1840.

    To compute the coefficients polynomial divisions in Q[x] are
    performed, using the function rem(p, q, x). The coefficients
    of the remainders computed this way become subresultants by evaluating
    one subresultant per remainder --- that of the leading coefficient.
    This way we obtain the correct sign and value of the leading coefficient
    of the remainder and we easily ``force'' the rest of the coefficients
    to become subresultants.

    If the subresultant prs is complete, then it coincides with the
    Euclidean sequence of the polynomials p, q.

    References
    ==========
    1. Akritas, A. G.:``Three New Methods for Computing Subresultant
    Polynomial Remainder Sequences (PRS's).'' Serdica Journal of Computing 9(1) (2015), 1-26.

    

## subresultants_rem#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## subresultants_rem#assign:f, g {lead}
make sure proper degrees

## subresultants_rem#assign:s1 {lead}
initialize

## subresultants_rem#assign:sr_list/item:f {trail}
subresultant list

## subresultants_rem#while:deg_g > 0 {lead}
main loop

## subresultants_rem#while:deg_g > 0/assign:exp_deg {lead}
make coefficients subresultants evaluating ONE determinant

## subresultants_rem#while:deg_g > 0/assign:exp_deg {trail}
expected degree

## subresultants_rem#while:deg_g > 0/call:sr_list.append {lead}
append poly with subresultant coeffs

## subresultants_rem#while:deg_g > 0/assign:deg_f, deg_g {lead}
update degrees and polys

## subresultants_rem#assign:m~2 {lead}
gcd is of degree > 0 ?

## pivot {doc}

    M is a matrix, and M[i, j] specifies the pivot element.

    All elements below M[i, j], in the j-th column, will
    be zeroed, if they are not already 0, according to
    Dodgson-Bareiss' integer preserving transformations.

    References
    ==========
    1. Akritas, A. G.: ``A new method for computing polynomial greatest
    common divisors and polynomial remainder sequences.''
    Numerische MatheMatik 52, 119-127, 1988.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``On a Theorem
    by Van Vleck Regarding Sturm Sequences.''
    Serdica Journal of Computing, 7, No 4, 101-134, 2013.

    

## pivot#assign:ma/item::~1 {trail}
copy of matrix M

## pivot#assign:rs {trail}
No. of rows

## pivot#assign:cs {trail}
No. of cols

## rotate_r {doc}

    Rotates right by k. L is a row of a matrix or a list.

    

## rotate_l {doc}

    Rotates left by k. L is a row of a matrix or a list.

    

## row2poly {doc}

    Converts the row of a matrix to a poly of degree deg and variable x.
    Some entries at the beginning and/or at the end of the row may be zero.

    

## row2poly#while:row[k] == 0 {lead}
find the beginning of the poly ; i.e. the first
non-zero element of the row

## row2poly#for:j in range( deg + 1) {lead}
append the next deg + 1 elements to poly

## create_ma {doc}

    Creates a ``small'' matrix M to be triangularized.

    deg_f, deg_g are the degrees of the divident and of the
    divisor polynomials respectively, deg_g > deg_f.

    The coefficients of the divident poly are the elements
    in row2 and those of the divisor poly are the elements
    in row1.

    col_num defines the number of columns of the matrix M.

    

## find_degree {doc}

    Finds the degree of the poly corresponding (after triangularization)
    to the _last_ row of the ``small'' matrix M, created by create_ma().

    deg_f is the degree of the divident poly.
    If _last_ row is all 0's returns None.

    

## final_touches {doc}

    s2 is sylvester2, r is the row pointer in s2,
    deg_g is the degree of the poly last inserted in s2.

    After a gcd of degree > 0 has been found with Van Vleck's
    method, and was inserted into s2, if its last term is not
    in the last column of s2, then it is inserted as many
    times as needed, rotated right by one each time, until
    the condition is met.

    

## final_touches#for:i in range(s2.cols) {lead}
find the first non zero term

## final_touches#assign:mr {lead}
missing rows until last term is in last column

## final_touches#assign:i {lead}
insert them by replacing the existing entries in the row

## subresultants_vv {doc}

    p, q are polynomials in Z[x] (intended) or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the subresultant prs of p, q by triangularizing,
    in Z[x] or in Q[x], all the smaller matrices encountered in the
    process of triangularizing sylvester2, Sylvester's matrix of 1853;
    see references 1 and 2 for Van Vleck's method. With each remainder,
    sylvester2 gets updated and is prepared to be printed if requested.

    If sylvester2 has small dimensions and you want to see the final,
    triangularized matrix use this version with method=1; otherwise,
    use either this version with method=0 (default) or the faster version,
    subresultants_vv_2(p, q, x), where sylvester2 is used implicitly.

    Sylvester's matrix sylvester1  is also used to compute one
    subresultant per remainder; namely, that of the leading
    coefficient, in order to obtain the correct sign and to
    force the remainder coefficients to become subresultants.

    If the subresultant prs is complete, then it coincides with the
    Euclidean sequence of the polynomials p, q.

    If the final, triangularized matrix s2 is printed, then:
        (a) if deg(p) - deg(q) > 1 or deg( gcd(p, q) ) > 0, several
            of the last rows in s2 will remain unprocessed;
        (b) if deg(p) - deg(q) == 0, p will not appear in the final matrix.

    References
    ==========
    1. Akritas, A. G.: ``A new method for computing polynomial greatest
    common divisors and polynomial remainder sequences.''
    Numerische MatheMatik 52, 119-127, 1988.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``On a Theorem
    by Van Vleck Regarding Sturm Sequences.''
    Serdica Journal of Computing, 7, No 4, 101-134, 2013.

    3. Akritas, A. G.:``Three New Methods for Computing Subresultant
    Polynomial Remainder Sequences (PRS's).'' Serdica Journal of Computing 9(1) (2015), 1-26.

    

## subresultants_vv#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## subresultants_vv#assign:f, g {lead}
make sure proper degrees

## subresultants_vv#assign:s1 {lead}
initialize

## subresultants_vv#assign:col_num {trail}
columns in s2

## subresultants_vv#assign:row0~1 {lead}
make two rows (row0, row1) of poly coefficients

## subresultants_vv#assign:r {lead}
row pointer for deg_f - deg_g == 1; may be reset below

## subresultants_vv#if:deg_f - deg_g > 1 {lead}
modify first rows of s2 matrix depending on poly degrees

## subresultants_vv#if:deg_f - deg_g > 1/for:i in range(deg_f - deg_g - 1) {lead}
replacing the existing entries in the rows of s2,
insert row0 (deg_f - deg_g - 1) times, rotated each time

## subresultants_vv#if:deg_f - deg_g > 1/for:i in range(deg_f - deg_g) {lead}
insert row1 (deg_f - deg_g) times, rotated each time

## subresultants_vv#while:deg_g > 0 {lead}
main loop

## subresultants_vv#while:deg_g > 0/assign:M {lead}
create a small matrix M, and triangularize it;

## subresultants_vv#while:deg_g > 0/for:i in range(deg_f - deg_g + 1) {lead}
will need only the first and last rows of M

## subresultants_vv#while:deg_g > 0/assign:d {lead}
treat last row of M as poly; find its degree

## subresultants_vv#while:deg_g > 0/assign:sign_value {lead}
evaluate one determinant & make coefficients subresultants

## subresultants_vv#while:deg_g > 0/assign:row0 {lead}
update s2 by inserting first row of M as needed

## subresultants_vv#while:deg_g > 0/assign:row1~1 {lead}
update s2 by inserting last row of M as needed

## subresultants_vv#while:deg_g > 0/assign:deg_f, deg_g {lead}
update degrees

## subresultants_vv#while:deg_g > 0/call:sr_list.append {lead}
append poly with subresultant coeffs

## subresultants_vv#if:method != 0 and s2.rows > 2 {lead}
final touches to print the s2 matrix

## subresultants_vv_2 {doc}

    p, q are polynomials in Z[x] (intended) or Q[x]. It is assumed
    that degree(p, x) >= degree(q, x).

    Computes the subresultant prs of p, q by triangularizing,
    in Z[x] or in Q[x], all the smaller matrices encountered in the
    process of triangularizing sylvester2, Sylvester's matrix of 1853;
    see references 1 and 2 for Van Vleck's method.

    If the sylvester2 matrix has big dimensions use this version,
    where sylvester2 is used implicitly. If you want to see the final,
    triangularized matrix sylvester2, then use the first version,
    subresultants_vv(p, q, x, 1).

    sylvester1, Sylvester's matrix of 1840, is also used to compute
    one subresultant per remainder; namely, that of the leading
    coefficient, in order to obtain the correct sign and to
    ``force'' the remainder coefficients to become subresultants.

    If the subresultant prs is complete, then it coincides with the
    Euclidean sequence of the polynomials p, q.

    References
    ==========
    1. Akritas, A. G.: ``A new method for computing polynomial greatest
    common divisors and polynomial remainder sequences.''
    Numerische MatheMatik 52, 119-127, 1988.

    2. Akritas, A. G., G.I. Malaschonok and P.S. Vigklas: ``On a Theorem
    by Van Vleck Regarding Sturm Sequences.''
    Serdica Journal of Computing, 7, No 4, 101-134, 2013.

    3. Akritas, A. G.:``Three New Methods for Computing Subresultant
    Polynomial Remainder Sequences (PRS's).'' Serdica Journal of Computing 9(1) (2015), 1-26.

    

## subresultants_vv_2#if:p == 0 or q == 0 {lead}
make sure neither p nor q is 0

## subresultants_vv_2#assign:f, g {lead}
make sure proper degrees

## subresultants_vv_2#assign:s1 {lead}
initialize

## subresultants_vv_2#assign:sr_list/item:f {trail}
subresultant list

## subresultants_vv_2#assign:col_num {trail}
columns in sylvester2

## subresultants_vv_2#assign:row0~1 {lead}
make two rows (row0, row1) of poly coefficients

## subresultants_vv_2#while:deg_g > 0 {lead}
main loop

## subresultants_vv_2#while:deg_g > 0/assign:M {lead}
create a small matrix M, and triangularize it

## subresultants_vv_2#while:deg_g > 0/assign:d {lead}
treat last row of M as poly; find its degree

## subresultants_vv_2#while:deg_g > 0/assign:sign_value {lead}
evaluate one determinant & make coefficients subresultants

## subresultants_vv_2#while:deg_g > 0/call:sr_list.append {lead}
append poly with subresultant coeffs

## subresultants_vv_2#while:deg_g > 0/assign:deg_f, deg_g {lead}
update degrees and rows
