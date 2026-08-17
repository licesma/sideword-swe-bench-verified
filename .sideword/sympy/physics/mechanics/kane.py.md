---
style: plain
---

## KanesMethod.__init__ {doc}
Please read the online documentation. 

## KanesMethod._initialize_vectors {doc}
Initialize the coordinate and speed vectors.

## KanesMethod._initialize_vectors#assign:q_dep {lead}
Initialize generalized coordinates

## KanesMethod._initialize_vectors#assign:u_dep {lead}
Initialize generalized speeds

## KanesMethod._initialize_constraint_matrices {doc}
Initializes constraint matrices.

## KanesMethod._initialize_constraint_matrices#assign:o {lead}
Define vector dimensions

## KanesMethod._initialize_constraint_matrices#assign:config {lead}
Initialize configuration constraints

## KanesMethod._initialize_constraint_matrices#assign:vel {lead}
Initialize velocity and acceleration constraints

## KanesMethod._initialize_constraint_matrices#if:vel/if:self._qdot_u_map is not None {lead}
When calling kanes_equations, another class instance will be
created if auxiliary u's are present. In this case, the
computation of kinetic differential equation matrices will be
skipped as this was computed during the original KanesMethod
object, and the qd_u_map will not be available.

## KanesMethod._initialize_constraint_matrices#if:vel/if:not acc {lead}
If no acceleration constraints given, calculate them.

## KanesMethod._initialize_constraint_matrices#if:vel/assign:B_ind {lead}
Form of non-holonomic constraints is B*u + C = 0.
We partition B into independent and dependent columns:
Ars is then -B_dep.inv() * B_ind, and it relates dependent speeds
to independent speeds as: udep = Ars*uind, neglecting the C term.

## KanesMethod._initialize_kindiffeq_matrices {doc}
Initialize the kinematic differential equation matrices.

        Parameters
        ==========
        kdeqs : sequence of sympy expressions
            Kinematic differential equations in the form of f(u,q',q,t) where
            f() = 0. The equations have to be linear in the generalized
            coordinates and generalized speeds.

        

## KanesMethod._initialize_kindiffeq_matrices#if:kdeqs/assign:k_ku~1 {lead}
Extract the linear coefficient matrices as per the following
equation:

k_ku(q,t)*u(t) + k_kqdot(q,t)*q'(t) + f_k(q,t) = 0


## KanesMethod._initialize_kindiffeq_matrices#if:kdeqs/assign:dy_syms {lead}
The kinematic differential equations should be linear in both q'
and u, so check for u and q' in the components.

## KanesMethod._initialize_kindiffeq_matrices#if:kdeqs/assign:f_k~2 {lead}
Solve for q'(t) such that the coefficient matrices are now in
this form:

k_kqdot^-1*k_ku*u(t) + I*q'(t) + k_kqdot^-1*f_k = 0

NOTE : Solving the kinematic differential equations here is not
necessary and prevents the equations from being provided in fully
implicit form.

## KanesMethod._form_fr {doc}
Form the generalized active force.

## KanesMethod._form_fr#assign:vel_list, f_list {lead}
pull out relevant velocities for constructing partial velocities

## KanesMethod._form_fr#assign:o {lead}
Fill Fr with dot product of partial velocities and forces

## KanesMethod._form_fr#if:self._udep {lead}
In case there are dependent speeds

## KanesMethod._form_frstar {doc}
Form the generalized inertia force.

## KanesMethod._form_frstar#assign:udot_zero {lead}
Dicts setting things to zero

## KanesMethod._form_frstar#assign:q_ddot_u_map {lead}
Dictionary of q' and q'' to u and u'

## KanesMethod._form_frstar.get_partial_velocity {lead}
Fill up the list of partials: format is a list with num elements
equal to number of entries in body list. Each of these elements is a
list - either of length 1 for the translational components of
particles or of length 2 for the translational and rotational
components of rigid bodies. The inner most list is the list of
partial velocities.

## KanesMethod._form_frstar#assign:o {lead}
Compute fr_star in two components:
fr_star = -(MM*u' + nonMM)

## KanesMethod._form_frstar#for:i, body in enumerate(bl)/if:isinstance(body, RigidBody)/for:j in range(o)/for:k in range(o)/assign:MM[j, k]~1 {lead}
translational

## KanesMethod._form_frstar#for:i, body in enumerate(bl)/if:isinstance(body, RigidBody)/for:j in range(o)/for:k in range(o)/assign:MM[j, k]~2 {lead}
rotational

## KanesMethod._form_frstar#assign:MM~2 {lead}
Compose fr_star out of MM and nonMM

## KanesMethod._form_frstar#if:self._udep {lead}
If there are dependent speeds, we need to find fr_star_tilde

## KanesMethod._form_frstar#if:self._udep/assign:MMi {lead}
Apply the same to MM

## KanesMethod.to_linearizer {doc}
Returns an instance of the Linearizer class, initiated from the
        data in the KanesMethod class. This may be more desirable than using
        the linearize class method, as the Linearizer object will allow more
        efficient recalculation (i.e. about varying operating points).

## KanesMethod.to_linearizer#assign:f_c {lead}
Get required equation components. The Kane's method class breaks
these into pieces. Need to reassemble

## KanesMethod.to_linearizer#assign:u_zero {lead}
Dicts to sub to zero, for splitting up expressions

## KanesMethod.to_linearizer#assign:f_0 {lead}
Break the kinematic differential eqs apart into f_0 and f_1

## KanesMethod.to_linearizer#assign:f_2 {lead}
Break the dynamic differential eqs into f_2 and f_3

## KanesMethod.to_linearizer#assign:q {lead}
Get the required vector components

## KanesMethod.to_linearizer#assign:uaux {lead}
Form dictionary to set auxiliary speeds & their derivatives to 0.

## KanesMethod.to_linearizer#assign:sym_list {lead}
Checking for dynamic symbols outside the dynamic differential
equations; throws error if there is.

## KanesMethod.to_linearizer#assign:r {lead}
Find all other dynamic symbols, forming the forcing vector r.
Sort r to make it canonical.

## KanesMethod.to_linearizer#for:i in r {lead}
Check for any derivatives of variables in r that are also found in r.

## KanesMethod.linearize {lead}
TODO : Remove `new_method` after 1.1 has been released.

## KanesMethod.linearize {doc}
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

## KanesMethod.kanes_equations {doc}
 Method to form Kane's equations, Fr + Fr* = 0.

        Explanation
        ===========

        Returns (Fr, Fr*). In the case where auxiliary generalized speeds are
        present (say, s auxiliary speeds, o generalized speeds, and m motion
        constraints) the length of the returned vectors will be o - m + s in
        length. The first o - m equations will be the constrained Kane's
        equations, then the s auxiliary Kane's equations. These auxiliary
        equations can be accessed with the auxiliary_eqs().

        Parameters
        ==========

        bodies : iterable
            An iterable of all RigidBody's and Particle's in the system.
            A system must have at least one body.
        loads : iterable
            Takes in an iterable of (Particle, Vector) or (ReferenceFrame, Vector)
            tuples which represent the force at a point or torque on a frame.
            Must be either a non-empty iterable of tuples or None which corresponds
            to a system with no constraints.
        

## KanesMethod.rhs {doc}
Returns the system's equations of motion in first order form. The
        output is the right hand side of::

           x' = |q'| =: f(q, u, r, p, t)
                |u'|

        The right hand side is what is needed by most numerical ODE
        integrators.

        Parameters
        ==========

        inv_method : str
            The specific sympy inverse matrix calculation method to use. For a
            list of valid methods, see
            :meth:`~sympy.matrices.matrices.MatrixBase.inv`

        

## KanesMethod.kindiffdict {doc}
Returns a dictionary mapping q' to u.

## KanesMethod.auxiliary_eqs {doc}
A matrix containing the auxiliary equations.

## KanesMethod.mass_matrix {doc}
The mass matrix of the system.

## KanesMethod.mass_matrix_full {doc}
The mass matrix of the system, augmented by the kinematic
        differential equations.

## KanesMethod.forcing {doc}
The forcing vector of the system.

## KanesMethod.forcing_full {doc}
The forcing vector of the system, augmented by the kinematic
        differential equations.
