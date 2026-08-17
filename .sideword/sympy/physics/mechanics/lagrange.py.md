---
style: plain
---

## LagrangesMethod.__init__ {doc}
Supply the following for the initialization of LagrangesMethod.

        Lagrangian : Sympifyable

        qs : array_like
            The generalized coordinates

        hol_coneqs : array_like, optional
            The holonomic constraint equations

        nonhol_coneqs : array_like, optional
            The nonholonomic constraint equations

        forcelist : iterable, optional
            Takes an iterable of (Point, Vector) or (ReferenceFrame, Vector)
            tuples which represent the force at a point or torque on a frame.
            This feature is primarily to account for the nonconservative forces
            and/or moments.

        bodies : iterable, optional
            Takes an iterable containing the rigid bodies and particles of the
            system.

        frame : ReferenceFrame, optional
            Supply the inertial frame. This is used to determine the
            generalized forces due to non-conservative forces.
        

## LagrangesMethod._m_cd {trail}
Mass Matrix of differentiated coneqs

## LagrangesMethod._m_d {trail}
Mass Matrix of dynamic equations

## LagrangesMethod._f_cd {trail}
Forcing part of the diff coneqs

## LagrangesMethod._f_d {trail}
Forcing part of the dynamic equations

## LagrangesMethod.lam_coeffs {trail}
The coeffecients of the multipliers

## LagrangesMethod.__init__#if:not iterable(qs) {lead}
Creating the qs, qdots and qdoubledots

## LagrangesMethod.form_lagranges_equations {doc}
Method to form Lagrange's equations of motion.

        Returns a vector of equations of motion using Lagrange's equations of
        the second kind.
        

## LagrangesMethod.form_lagranges_equations#assign:self._term1~1 {lead~1}
Internally we represent the EOM as four terms:
EOM = term1 - term2 - term3 - term4 = 0

## LagrangesMethod.form_lagranges_equations#assign:self._term1~1 {lead~2}
First term

## LagrangesMethod.form_lagranges_equations#assign:self._term2 {lead}
Second term

## LagrangesMethod.form_lagranges_equations#if:self.coneqs {lead}
Third term

## LagrangesMethod.form_lagranges_equations#if:self.coneqs/assign:self.lam_vec {lead}
Creating the multipliers

## LagrangesMethod.form_lagranges_equations#if:self.coneqs/assign:diffconeqs {lead}
Extracting the coeffecients of the qdds from the diff coneqs

## LagrangesMethod.form_lagranges_equations#if:self.coneqs/assign:self._f_cd {lead}
The remaining terms i.e. the 'forcing' terms in diff coneqs

## LagrangesMethod.form_lagranges_equations#if:self.forcelist {lead}
Fourth term

## LagrangesMethod.form_lagranges_equations#assign:without_lam {lead}
Form the dynamic mass and forcing matrices

## LagrangesMethod.form_lagranges_equations#assign:self.eom {lead}
Form the EOM

## LagrangesMethod.mass_matrix {doc}
Returns the mass matrix, which is augmented by the Lagrange
        multipliers, if necessary.

        Explanation
        ===========

        If the system is described by 'n' generalized coordinates and there are
        no constraint equations then an n X n matrix is returned.

        If there are 'n' generalized coordinates and 'm' constraint equations
        have been supplied during initialization then an n X (n+m) matrix is
        returned. The (n + m - 1)th and (n + m)th columns contain the
        coefficients of the Lagrange multipliers.
        

## LagrangesMethod.mass_matrix_full {doc}
Augments the coefficients of qdots to the mass_matrix.

## LagrangesMethod.forcing {doc}
Returns the forcing vector from 'lagranges_equations' method.

## LagrangesMethod.forcing_full {doc}
Augments qdots to the forcing vector above.

## LagrangesMethod.to_linearizer {doc}
Returns an instance of the Linearizer class, initiated from the
        data in the LagrangesMethod class. This may be more desirable than using
        the linearize class method, as the Linearizer object will allow more
        efficient recalculation (i.e. about varying operating points).

        Parameters
        ==========

        q_ind, qd_ind : array_like, optional
            The independent generalized coordinates and speeds.
        q_dep, qd_dep : array_like, optional
            The dependent generalized coordinates and speeds.
        

## LagrangesMethod.to_linearizer#assign:t {lead}
Compose vectors

## LagrangesMethod.to_linearizer#assign:lams {lead}
Get vector of lagrange multipliers

## LagrangesMethod.to_linearizer#assign:f_c {lead}
Compose general form equations

## LagrangesMethod.to_linearizer#if:len(q_d) != len(f_c) or len(u_d) != len(f_v) {lead}
Check that there are an appropriate number of independent and
dependent coordinates

## LagrangesMethod.to_linearizer#assign:insyms {lead}
Find all other dynamic symbols, forming the forcing vector r.
Sort r to make it canonical.

## LagrangesMethod.to_linearizer#for:i in r {lead}
Check for any derivatives of variables in r that are also found in r.

## LagrangesMethod.linearize {doc}
Linearize the equations of motion about a symbolic operating point.

        Explanation
        ===========

        If kwarg A_and_B is False (default), returns M, A, B, r for the
        linearized form, M*[q', u']^T = A*[q_ind, u_ind]^T + B*r.

        If kwarg A_and_B is True, returns A, B, r for the linearized form
        dx = A*x + B*r, where x = [q_ind, u_ind]^T. Note that this is
        computationally intensive if there are many symbolic parameters. For
        this reason, it may be more desirable to use the default A_and_B=False,
        returning M, A, and B. Values may then be substituted in to these
        matrices, and the state space form found as
        A = P.T*M.inv()*A, B = P.T*M.inv()*B, where P = Linearizer.perm_mat.

        In both cases, r is found as all dynamicsymbols in the equations of
        motion that are not part of q, u, q', or u'. They are sorted in
        canonical form.

        The operating points may be also entered using the ``op_point`` kwarg.
        This takes a dictionary of {symbol: value}, or a an iterable of such
        dictionaries. The values may be numeric or symbolic. The more values
        you can specify beforehand, the faster this computation will run.

        For more documentation, please see the ``Linearizer`` class.

## LagrangesMethod.solve_multipliers {doc}
Solves for the values of the lagrange multipliers symbolically at
        the specified operating point.

        Parameters
        ==========

        op_point : dict or iterable of dicts, optional
            Point at which to solve at. The operating point is specified as
            a dictionary or iterable of dictionaries of {symbol: value}. The
            value may be numeric or symbolic itself.

        sol_type : str, optional
            Solution return type. Valid options are:
            - 'dict': A dict of {symbol : value} (default)
            - 'Matrix': An ordered column matrix of the solution
        

## LagrangesMethod.solve_multipliers#assign:k {lead}
Determine number of multipliers

## LagrangesMethod.solve_multipliers#if:isinstance(op_point, dict) {lead}
Compose dict of operating conditions

## LagrangesMethod.solve_multipliers#assign:mass_matrix~1 {lead}
Compose the system to be solved

## LagrangesMethod.solve_multipliers#assign:mass_matrix~2 {lead}
Sub in the operating point

## LagrangesMethod.solve_multipliers#assign:sol_list {lead}
Solve for the multipliers

## LagrangesMethod.rhs {doc}
Returns equations that can be solved numerically.

        Parameters
        ==========

        inv_method : str
            The specific sympy inverse matrix calculation method to use. For a
            list of valid methods, see
            :meth:`~sympy.matrices.matrices.MatrixBase.inv`
        
