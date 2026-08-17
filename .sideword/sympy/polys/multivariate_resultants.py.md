---
style: numpy
---

## <module> {doc}

This module contains functions for two multivariate resultants. These
are:

- Dixon's resultant.
- Macaulay's resultant.

Multivariate resultants are used to identify whether a multivariate
system has common roots. That is when the resultant is equal to zero.


## DixonResultant.__init__ {doc}

        A class that takes two lists, a list of polynomials and list of
        variables. Returns the Dixon matrix of the multivariate system.

        Parameters
        ----------
        polynomials : list of polynomials
            A  list of m n-degree polynomials
        variables: list
            A list of all n variables
        

## DixonResultant.dummy_variables {lead}
A list of n alpha variables (the replacing variables)

## DixonResultant._max_degrees {lead}
A list of the d_max of each variable.

## DixonResultant.get_dixon_polynomial {doc}

        Returns
        =======

        dixon_polynomial: polynomial
            Dixon's polynomial is calculated as:

            delta = Delta(A) / ((x_1 - a_1) ... (x_n - a_n)) where,

            A =  |p_1(x_1,... x_n), ..., p_n(x_1,... x_n)|
                 |p_1(a_1,... x_n), ..., p_n(a_1,... x_n)|
                 |...             , ...,              ...|
                 |p_1(a_1,... a_n), ..., p_n(a_1,... a_n)|
        

## DixonResultant.get_dixon_polynomial#assign:rows {lead}
First row

## DixonResultant.get_max_degrees {doc}

        Returns a list of the maximum degree of each variable appearing
        in the coefficients of the Dixon polynomial. The coefficients are
        viewed as polys in $x_1, x_2, \dots, x_n$.
        

## DixonResultant.get_dixon_matrix {doc}

        Construct the Dixon matrix from the coefficients of polynomial
        \alpha. Each coefficient is viewed as a polynomial of x_1, ...,
        x_n.
        

## DixonResultant.get_dixon_matrix#assign:monomials~1 {lead}
list of column headers of the Dixon matrix.

## DixonResultant.get_dixon_matrix#if:dixon_matrix.shape[0] != dixon_matrix.shape[1] {lead}
remove columns if needed

## DixonResultant.KSY_precondition {doc}

        Test for the validity of the Kapur-Saxena-Yang precondition.

        The precondition requires that the column corresponding to the
        monomial 1 = x_1 ^ 0 * x_2 ^ 0 * ... * x_n ^ 0 is not a linear
        combination of the remaining ones. In SymPy notation this is
        the last column. For the precondition to hold the last non-zero
        row of the rref matrix should be of the form [0, 0, ..., 1].
        

## DixonResultant.KSY_precondition#assign:matrix~1 {lead}
simplify the matrix and keep only its non-zero rows

## DixonResultant.delete_zero_rows_and_columns {doc}
Remove the zero rows and columns of the matrix.

## DixonResultant.product_leading_entries {doc}
Calculate the product of the leading entries of the matrix.

## DixonResultant.get_KSY_Dixon_resultant {doc}
Calculate the Kapur-Saxena-Yang approach to the Dixon Resultant.

## MacaulayResultant.__init__ {doc}

        Parameters
        ==========

        variables: list
            A list of all n variables
        polynomials : list of SymPy polynomials
            A  list of m n-degree polynomials
        

## MacaulayResultant.degrees {lead}
A list of the d_max of each polynomial.

## MacaulayResultant.monomial_set {lead}
The set T of all possible monomials of degree degree_m

## MacaulayResultant._get_degree_m {doc}

        Returns
        =======

        degree_m: int
            The degree_m is calculated as  1 + \sum_1 ^ n (d_i - 1),
            where d_i is the degree of the i polynomial
        

## MacaulayResultant.get_size {doc}

        Returns
        =======

        size: int
            The size of set T. Set T is the set of all possible
            monomials of the n variables for degree equal to the
            degree_m
        

## MacaulayResultant.get_monomials_of_certain_degree {doc}

        Returns
        =======

        monomials: list
            A list of monomials of a certain degree.
        

## MacaulayResultant.get_row_coefficients {doc}

        Returns
        =======

        row_coefficients: list
            The row coefficients of Macaulay's matrix
        

## MacaulayResultant.get_matrix {doc}

        Returns
        =======

        macaulay_matrix: Matrix
            The Macaulay numerator matrix
        

## MacaulayResultant.get_reduced_nonreduced {doc}

        Returns
        =======

        reduced: list
            A list of the reduced monomials
        non_reduced: list
            A list of the monomials that are not reduced

        Definition
        ==========

        A polynomial is said to be reduced in x_i, if its degree (the
        maximum degree of its monomials) in x_i is less than d_i. A
        polynomial that is reduced in all variables but one is said
        simply to be reduced.
        

## MacaulayResultant.get_submatrix {doc}

        Returns
        =======

        macaulay_submatrix: Matrix
            The Macaulay denominator matrix. Columns that are non reduced are kept.
            The row which contains one of the a_{i}s is dropped. a_{i}s
            are the coefficients of x_i ^ {d_i}.
        

## MacaulayResultant.get_submatrix#if:reduced == [] {lead}
if reduced == [], then det(matrix) should be 1

## MacaulayResultant.get_submatrix#assign:reduction_set {lead}
reduced != []
