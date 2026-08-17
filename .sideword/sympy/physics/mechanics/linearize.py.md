---
style: plain
---

## Linearizer {doc}
This object holds the general model form for a dynamic system.
    This model is used for computing the linearized form of the system,
    while properly dealing with constraints leading to  dependent
    coordinates and speeds.

    Attributes
    ==========

    f_0, f_1, f_2, f_3, f_4, f_c, f_v, f_a : Matrix
        Matrices holding the general system form.
    q, u, r : Matrix
        Matrices holding the generalized coordinates, speeds, and
        input vectors.
    q_i, u_i : Matrix
        Matrices of the independent generalized coordinates and speeds.
    q_d, u_d : Matrix
        Matrices of the dependent generalized coordinates and speeds.
    perm_mat : Matrix
        Permutation matrix such that [q_ind, u_ind]^T = perm_mat*[q, u]^T
    

## Linearizer.__init__ {doc}

        Parameters
        ==========

        f_0, f_1, f_2, f_3, f_4, f_c, f_v, f_a : array_like
            System of equations holding the general system form.
            Supply empty array or Matrix if the parameter
            does not exist.
        q : array_like
            The generalized coordinates.
        u : array_like
            The generalized speeds
        q_i, u_i : array_like, optional
            The independent generalized coordinates and speeds.
        q_d, u_d : array_like, optional
            The dependent generalized coordinates and speeds.
        r : array_like, optional
            The input variables.
        lams : array_like, optional
            The lagrange multipliers
        

## Linearizer.f_0 {lead}
Generalized equation form

## Linearizer.q {lead}
Generalized equation variables

## Linearizer._qd {lead}
Derivatives of generalized equation variables

## Linearizer.__init__#assign:dup_vars {lead}
If the user doesn't actually use generalized variables, and the
qd and u vectors have any intersecting variables, this can cause
problems. We'll fix this with some hackery, and Dummy variables

## Linearizer.__init__#assign:l {lead}
Derive dimesion terms

## Linearizer._setup#call:self._form_permutation_matrices {lead}
Calculations here only need to be run once. They are moved out of
the __init__ method to increase the speed of Linearizer creation.

## Linearizer._form_permutation_matrices {doc}
Form the permutation matrices Pq and Pu.

## Linearizer._form_permutation_matrices#assign:l, m, n, o, s, k {lead}
Extract dimension variables

## Linearizer._form_permutation_matrices#if:n != 0 {lead}
Compute permutation matrices

## Linearizer._form_permutation_matrices#assign:P_col1 {lead}
Compute combination permutation matrix for computing A and B

## Linearizer._form_coefficient_matrices {doc}
Form the coefficient matrices C_0, C_1, and C_2.

## Linearizer._form_coefficient_matrices#assign:l, m, n, o, s, k {lead}
Extract dimension variables

## Linearizer._form_coefficient_matrices#if:l > 0 {lead}
Build up the coefficient matrices C_0, C_1, and C_2
If there are configuration constraints (l > 0), form C_0 as normal.
If not, C_0 is I_(nxn). Note that this works even if n=0

## Linearizer._form_coefficient_matrices#if:m > 0 {lead}
If there are motion constraints (m > 0), form C_1 and C_2 as normal.
If not, C_1 is 0, and C_2 is I_(oxo). Note that this works even if
o = 0.

## Linearizer._form_block_matrices {doc}
Form the block matrices for composing M, A, and B.

## Linearizer._form_block_matrices#assign:l, m, n, o, s, k {lead}
Extract dimension variables

## Linearizer._form_block_matrices#if:n != 0 {lead}
Block Matrix Definitions. These are only defined if under certain
conditions. If undefined, an empty matrix is used instead

## Linearizer.linearize {doc}
Linearize the system about the operating point. Note that
        q_op, u_op, qd_op, ud_op must satisfy the equations of motion.
        These may be either symbolic or numeric.

        Parameters
        ==========

        op_point : dict or iterable of dicts, optional
            Dictionary or iterable of dictionaries containing the operating
            point conditions. These will be substituted in to the linearized
            system before the linearization is complete. Leave blank if you
            want a completely symbolic form. Note that any reduction in
            symbols (whether substituted for numbers or expressions with a
            common parameter) will result in faster runtime.

        A_and_B : bool, optional
            If A_and_B=False (default), (M, A, B) is returned for forming
            [M]*[q, u]^T = [A]*[q_ind, u_ind]^T + [B]r. If A_and_B=True,
            (A, B) is returned for forming dx = [A]x + [B]r, where
            x = [q_ind, u_ind]^T.

        simplify : bool, optional
            Determines if returned values are simplified before return.
            For large expressions this may be time consuming. Default is False.

        Potential Issues
        ================

            Note that the process of solving with A_and_B=True is
            computationally intensive if there are many symbolic parameters.
            For this reason, it may be more desirable to use the default
            A_and_B=False, returning M, A, and B. More values may then be
            substituted in to these matrices later on. The state space form can
            then be found as A = P.T*M.LUsolve(A), B = P.T*M.LUsolve(B), where
            P = Linearizer.perm_mat.
        

## Linearizer.linearize#if:not self._setup_done {lead}
Run the setup if needed:

## Linearizer.linearize#if:isinstance(op_point, dict) {lead}
Compose dict of operating conditions

## Linearizer.linearize#assign:l, m, n, o, s, k {lead}
Extract dimension variables

## Linearizer.linearize#assign:M_qq {lead}
Rename terms to shorten expressions

## Linearizer.linearize#if:o != 0~1 {lead}
Build up Mass Matrix
    |M_qq    0_nxo   0_nxk|
M = |M_uqc   M_uuc   0_mxk|
    |M_uqd   M_uud   M_uld|

## Linearizer.linearize#if:n != 0~2 {lead}
Build up state coefficient matrix A
    |(A_qq + A_qu*C_1)*C_0       A_qu*C_2|
A = |(A_uqc + A_uuc*C_1)*C_0    A_uuc*C_2|
    |(A_uqd + A_uud*C_1)*C_0    A_uud*C_2|
Col 1 is only defined if n != 0

## Linearizer.linearize#if:o != 0~2 {lead}
Col 2 is only defined if o != 0

## Linearizer.linearize#if:s != 0 and o - m + k != 0 {lead}
Build up the B matrix if there are forcing variables
    |0_(n + m)xs|
B = |B_u        |

## Linearizer.linearize#if:A_and_B {lead}
kwarg A_and_B indicates to return  A, B for forming the equation
dx = [A]x + [B]r, where x = [q_indnd, u_indnd]^T,

## Linearizer.linearize#if:A_and_B/if:Bmat_eq/else/assign:B_cont {lead}
Bmat = Matrix([]), so no need to sub

## Linearizer.linearize#if:A_and_B/else {lead}
Otherwise return M, A, B for forming the equation
[M]dx = [A]x + [B]r, where x = [q, u]^T

## permutation_matrix {doc}
Compute the permutation matrix to change order of
    orig_vec into order of per_vec.

    Parameters
    ==========

    orig_vec : array_like
        Symbols in original ordering.
    per_vec : array_like
        Symbols in new ordering.

    Returns
    =======

    p_matrix : Matrix
        Permutation matrix such that orig_vec == (p_matrix * per_vec).
    
