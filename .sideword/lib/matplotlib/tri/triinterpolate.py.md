---
style: numpy
---

## <module> {doc}

Interpolation inside triangular grids.


## TriInterpolator {doc}

    Abstract base class for classes used to perform interpolation on
    triangular grids.

    Derived classes implement the following methods:

        - ``__call__(x, y)`` ,
          where x, y are array_like point coordinates of the same shape, and
          that returns a masked array of the same shape containing the
          interpolated z-values.

        - ``gradient(x, y)`` ,
          where x, y are array_like point coordinates of the same
          shape, and that returns a list of 2 masked arrays of the same shape
          containing the 2 derivatives of the interpolator (derivatives of
          interpolated z values with respect to x and y).

    

## TriInterpolator._unit_x {lead}
Default scaling factors : 1.0 (= no scaling)
Scaling may be used for interpolations for which the order of
magnitude of x, y has an impact on the interpolant definition.
Please refer to :meth:`_interpolate_multikeys` for details.

## TriInterpolator._tri_renum {lead}
Default triangle renumbering: None (= no renumbering)
Renumbering may be used to avoid unnecessary computations
if complex calculations are done inside the Interpolator.
Please refer to :meth:`_interpolate_multikeys` for details.

## TriInterpolator._docstring__call__ {lead}
__call__ and gradient docstrings are shared by all subclasses
(except, if needed, relevant additions).
However these methods are only implemented in subclasses to avoid
confusion in the documentation.

## TriInterpolator._interpolate_multikeys {doc}

        Versatile (private) method defined for all TriInterpolators.

        :meth:`_interpolate_multikeys` is a wrapper around method
        :meth:`_interpolate_single_key` (to be defined in the child
        subclasses).
        :meth:`_interpolate_single_key actually performs the interpolation,
        but only for 1-dimensional inputs and at valid locations (inside
        unmasked triangles of the triangulation).

        The purpose of :meth:`_interpolate_multikeys` is to implement the
        following common tasks needed in all subclasses implementations:

            - calculation of containing triangles
            - dealing with more than one interpolation request at the same
              location (e.g., if the 2 derivatives are requested, it is
              unnecessary to compute the containing triangles twice)
            - scaling according to self._unit_x, self._unit_y
            - dealing with points outside of the grid (with fill value np.nan)
            - dealing with multi-dimensional *x*, *y* arrays: flattening for
              :meth:`_interpolate_params` call and final reshaping.

        (Note that np.vectorize could do most of those things very well for
        you, but it does it by function evaluations over successive tuples of
        the input arrays. Therefore, this tends to be more time consuming than
        using optimized numpy functions - e.g., np.dot - which can be used
        easily on the flattened inputs, in the child-subclass methods
        :meth:`_interpolate_single_key`.)

        It is guaranteed that the calls to :meth:`_interpolate_single_key`
        will be done with flattened (1-d) array_like input parameters `x`, `y`
        and with flattened, valid `tri_index` arrays (no -1 index allowed).

        Parameters
        ----------
        x, y : array_like
            x and y coordinates indicating where interpolated values are
            requested.
        tri_index : integer array_like, optional
            Array of the containing triangle indices, same shape as
            *x* and *y*. Defaults to None. If None, these indices
            will be computed by a TriFinder instance.
            (Note: For point outside the grid, tri_index[ipt] shall be -1).
        return_keys : tuple of keys from {'z', 'dzdx', 'dzdy'}
            Defines the interpolation arrays to return, and in which order.

        Returns
        -------
        ret : list of arrays
            Each array-like contains the expected interpolated values in the
            order defined by *return_keys* parameter.
        

## TriInterpolator._interpolate_multikeys#assign:x~1 {lead}
Flattening and rescaling inputs arrays x, y
(initial shape is stored for output)

## TriInterpolator._interpolate_multikeys#if:tri_index is None {lead}
Computes & ravels the element indexes, extract the valid ones.

## TriInterpolator._interpolate_multikeys#for:return_key in return_keys/try {lead}
Find the return index associated with the key.

## TriInterpolator._interpolate_multikeys#for:return_key in return_keys/assign:scale {lead}
Sets the scale factor for f & df components

## TriInterpolator._interpolate_multikeys#for:return_key in return_keys/assign:ret_loc {lead}
Computes the interpolation

## TriInterpolator._interpolate_single_key {doc}

        Performs the interpolation at points belonging to the triangulation
        (inside an unmasked triangles).

        Parameters
        ----------
        return_index : string key from {'z', 'dzdx', 'dzdy'}
            Identifies the requested values (z or its derivatives)
        tri_index : 1d integer array
            Valid triangle index (-1 prohibited)
        x, y : 1d arrays, same shape as `tri_index`
            Valid locations where interpolation is requested.

        Returns
        -------
        ret : 1-d array
            Returned array of the same size as *tri_index*
        

## LinearTriInterpolator {doc}

    A LinearTriInterpolator performs linear interpolation on a triangular grid.

    Each triangle is represented by a plane so that an interpolated value at
    point (x,y) lies on the plane of the triangle containing (x,y).
    Interpolated values are therefore continuous across the triangulation, but
    their first derivatives are discontinuous at edges between triangles.

    Parameters
    ----------
    triangulation : :class:`~matplotlib.tri.Triangulation` object
        The triangulation to interpolate over.
    z : array_like of shape (npoints,)
        Array of values, defined at grid points, to interpolate between.
    trifinder : :class:`~matplotlib.tri.TriFinder` object, optional
          If this is not specified, the Triangulation's default TriFinder will
          be used by calling
          :func:`matplotlib.tri.Triangulation.get_trifinder`.

    Methods
    -------
    `__call__` (x, y) :  Returns interpolated values at x,y points
    `gradient` (x, y) : Returns interpolated derivatives at x,y points

    

## LinearTriInterpolator._plane_coefficients {lead}
Store plane coefficients for fast interpolation calculations.

## CubicTriInterpolator {doc}

    A CubicTriInterpolator performs cubic interpolation on triangular grids.

    In one-dimension - on a segment - a cubic interpolating function is
    defined by the values of the function and its derivative at both ends.
    This is almost the same in 2-d inside a triangle, except that the values
    of the function and its 2 derivatives have to be defined at each triangle
    node.

    The CubicTriInterpolator takes the value of the function at each node -
    provided by the user - and internally computes the value of the
    derivatives, resulting in a smooth interpolation.
    (As a special feature, the user can also impose the value of the
    derivatives at each node, but this is not supposed to be the common
    usage.)

    Parameters
    ----------
    triangulation : :class:`~matplotlib.tri.Triangulation` object
        The triangulation to interpolate over.
    z : array_like of shape (npoints,)
        Array of values, defined at grid points, to interpolate between.
    kind : {'min_E', 'geom', 'user'}, optional
        Choice of the smoothing algorithm, in order to compute
        the interpolant derivatives (defaults to 'min_E'):

            - if 'min_E': (default) The derivatives at each node is computed
              to minimize a bending energy.
            - if 'geom': The derivatives at each node is computed as a
              weighted average of relevant triangle normals. To be used for
              speed optimization (large grids).
            - if 'user': The user provides the argument `dz`, no computation
              is hence needed.

    trifinder : :class:`~matplotlib.tri.TriFinder` object, optional
        If not specified, the Triangulation's default TriFinder will
        be used by calling
        :func:`matplotlib.tri.Triangulation.get_trifinder`.
    dz : tuple of array_likes (dzdx, dzdy), optional
        Used only if  *kind* ='user'. In this case *dz* must be provided as
        (dzdx, dzdy) where dzdx, dzdy are arrays of the same shape as *z* and
        are the interpolant first derivatives at the *triangulation* points.

    Methods
    -------
    `__call__` (x, y) :  Returns interpolated values at x,y points
    `gradient` (x, y) : Returns interpolated derivatives at x,y points

    Notes
    -----
    This note is a bit technical and details the way a
    :class:`~matplotlib.tri.CubicTriInterpolator` computes a cubic
    interpolation.

    The interpolation is based on a Clough-Tocher subdivision scheme of
    the *triangulation* mesh (to make it clearer, each triangle of the
    grid will be divided in 3 child-triangles, and on each child triangle
    the interpolated function is a cubic polynomial of the 2 coordinates).
    This technique originates from FEM (Finite Element Method) analysis;
    the element used is a reduced Hsieh-Clough-Tocher (HCT)
    element. Its shape functions are described in [1]_.
    The assembled function is guaranteed to be C1-smooth, i.e. it is
    continuous and its first derivatives are also continuous (this
    is easy to show inside the triangles but is also true when crossing the
    edges).

    In the default case (*kind* ='min_E'), the interpolant minimizes a
    curvature energy on the functional space generated by the HCT element
    shape functions - with imposed values but arbitrary derivatives at each
    node. The minimized functional is the integral of the so-called total
    curvature (implementation based on an algorithm from [2]_ - PCG sparse
    solver):

        .. math::

            E(z) = \frac{1}{2} \int_{\Omega} \left(
                \left( \frac{\partial^2{z}}{\partial{x}^2} \right)^2 +
                \left( \frac{\partial^2{z}}{\partial{y}^2} \right)^2 +
                2\left( \frac{\partial^2{z}}{\partial{y}\partial{x}} \right)^2
            \right) dx\,dy

    If the case *kind* ='geom' is chosen by the user, a simple geometric
    approximation is used (weighted average of the triangle normal
    vectors), which could improve speed on very large grids.

    References
    ----------
    .. [1] Michel Bernadou, Kamal Hassan, "Basis functions for general
        Hsieh-Clough-Tocher triangles, complete or reduced.",
        International Journal for Numerical Methods in Engineering,
        17(5):784 - 789. 2.01.
    .. [2] C.T. Kelley, "Iterative Methods for Optimization".

    

## CubicTriInterpolator.__init__#call:self._triangulation.get_cpp_triangulation {lead}
Loads the underlying c++ _triangulation.
(During loading, reordering of triangulation._triangles may occur so
that all final triangles are now anti-clockwise)

## CubicTriInterpolator.__init__#assign:tri_analyzer {lead}
To build the stiffness matrix and avoid zero-energy spurious modes
we will only store internally the valid (unmasked) triangles and
the necessary (used) points coordinates.
2 renumbering tables need to be computed and stored:
 - a triangle renum table in order to translate the result from a
   TriFinder instance into the internal stored triangle number.
 - a node renum table to overwrite the self._z values into the new
   (used) node numbering.

## CubicTriInterpolator.__init__#assign:node_mask {lead}
Taking into account the node renumbering in self._z:

## CubicTriInterpolator._unit_x {lead}
Computing scale factors

## CubicTriInterpolator._tris_pts {lead}
Computing triangle points

## CubicTriInterpolator._eccs {lead}
Computing eccentricities

## CubicTriInterpolator._dof {lead}
Computing dof estimations for HCT triangle shape function

## CubicTriInterpolator._ReferenceElement {lead}
Loading HCT element

## CubicTriInterpolator._compute_dof {doc}

        Computes and returns nodal dofs according to kind

        Parameters
        ----------
        kind : {'min_E', 'geom', 'user'}
            Choice of the _DOF_estimator subclass to perform the gradient
            estimation.
        dz : tuple of array_likes (dzdx, dzdy), optional
            Used only if *kind*=user; in this case passed to the
            :class:`_DOF_estimator_user`.

        Returns
        -------
        dof : array_like, shape (npts,2)
              Estimation of the gradient at triangulation nodes (stored as
              degree of freedoms of reduced-HCT triangle elements).
        

## CubicTriInterpolator._get_alpha_vec {doc}

        Fast (vectorized) function to compute barycentric coordinates alpha.

        Parameters
        ----------
        x, y : array-like of dim 1 (shape (nx,))
                  Coordinates of the points whose points barycentric
                  coordinates are requested
        tris_pts : array like of dim 3 (shape: (nx,3,2))
                    Coordinates of the containing triangles apexes.

        Returns
        -------
        alpha : array of dim 2 (shape (nx,3))
                 Barycentric coordinates of the points inside the containing
                 triangles.
        

## CubicTriInterpolator._get_alpha_vec#assign:metric_inv {lead}
Here we try to deal with the colinear cases.
metric_inv is in this case set to the Moore-Penrose pseudo-inverse
meaning that we will still return a set of valid barycentric
coordinates.

## CubicTriInterpolator._get_jacobian {doc}

        Fast (vectorized) function to compute triangle jacobian matrix.

        Parameters
        ----------
        tris_pts : array like of dim 3 (shape: (nx,3,2))
                    Coordinates of the containing triangles apexes.

        Returns
        -------
        J : array of dim 3 (shape (nx,2,2))
                 Barycentric coordinates of the points inside the containing
                 triangles.
                 J[itri,:,:] is the jacobian matrix at apex 0 of the triangle
                 itri, so that the following (matrix) relationship holds:
                    [dz/dksi] = [J] x [dz/dx]
                    with x: global coordinates
                    ksi: element parametric coordinates in triangle first apex
                    local basis.
        

## CubicTriInterpolator._compute_tri_eccentricities {doc}

        Computes triangle eccentricities

        Parameters
        ----------
        tris_pts : array like of dim 3 (shape: (nx,3,2))
                   Coordinates of the triangles apexes.

        Returns
        -------
        ecc : array like of dim 2 (shape: (nx,3))
              The so-called eccentricity parameters [1] needed for
              HCT triangular element.
        

## CubicTriInterpolator._compute_tri_eccentricities#assign:dot_a {lead}
Do not use np.squeeze, this is dangerous if only one triangle
in the triangulation...

## CubicTriInterpolator._compute_tri_eccentricities#return {lead}
Note that this line will raise a warning for dot_a, dot_b or dot_c
zeros, but we choose not to support triangles with duplicate points.

## _ReducedHCT_Element {lead}
FEM element used for interpolation and for solving minimisation
problem (Reduced HCT element)

## _ReducedHCT_Element {doc}

    Implementation of reduced HCT triangular element with explicit shape
    functions.

    Computes z, dz, d2z and the element stiffness matrix for bending energy:
    E(f) = integral( (d2z/dx2 + d2z/dy2)**2 dA)

    *** Reference for the shape functions: ***
    [1] Basis functions for general Hsieh-Clough-Tocher _triangles, complete or
        reduced.
        Michel Bernadou, Kamal Hassan
        International Journal for Numerical Methods in Engineering.
        17(5):784 - 789.  2.01

    *** Element description: ***
    9 dofs: z and dz given at 3 apex
    C1 (conform)

    

## _ReducedHCT_Element.M {lead}
1) Loads matrices to generate shape functions as a function of
   triangle eccentricities - based on [1] p.11 '''

## _ReducedHCT_Element.rotate_dV {lead}
2) Loads matrices to rotate components of gradient & Hessian
   vectors in the reference basis of triangle first apex (a0)

## _ReducedHCT_Element.n_gauss {lead}
3) Loads Gauss points & weights on the 3 sub-_triangles for P2
   exact integral - 3 points on each subtriangles.
NOTE: as the 2nd derivative is discontinuous , we really need those 9
points!

## _ReducedHCT_Element.E {lead}
 4) Stiffness matrix for curvature energy

## _ReducedHCT_Element.J0_to_J1 {lead}
 5) Loads the matrix to compute DOF_rot from tri_J at apex 0

## _ReducedHCT_Element.get_function_values {doc}

        Parameters
        ----------
        alpha : is a (N x 3 x 1) array (array of column-matrices) of
        barycentric coordinates,
        ecc : is a (N x 3 x 1) array (array of column-matrices) of triangle
        eccentricities,
        dofs : is a (N x 1 x 9) arrays (arrays of row-matrices) of computed
        degrees of freedom.

        Returns
        -------
        Returns the N-array of interpolated function values.
        

## _ReducedHCT_Element.get_function_derivatives {doc}

        Parameters
        ----------
        *alpha* is a (N x 3 x 1) array (array of column-matrices of
        barycentric coordinates)
        *J* is a (N x 2 x 2) array of jacobian matrices (jacobian matrix at
        triangle first apex)
        *ecc* is a (N x 3 x 1) array (array of column-matrices of triangle
        eccentricities)
        *dofs* is a (N x 1 x 9) arrays (arrays of row-matrices) of computed
        degrees of freedom.

        Returns
        -------
        Returns the values of interpolated function derivatives [dz/dx, dz/dy]
        in global coordinates at locations alpha, as a column-matrices of
        shape (N x 2 x 1).
        

## _ReducedHCT_Element.get_function_derivatives#assign:dV~2 {lead}
Puts back dV in first apex basis

## _ReducedHCT_Element.get_function_derivatives#assign:J_inv {lead}
In global coordinates:
Here we try to deal with the simplest colinear cases, returning a
null matrix.

## _ReducedHCT_Element.get_function_hessians {doc}

        Parameters
        ----------
        *alpha* is a (N x 3 x 1) array (array of column-matrices) of
        barycentric coordinates
        *J* is a (N x 2 x 2) array of jacobian matrices (jacobian matrix at
        triangle first apex)
        *ecc* is a (N x 3 x 1) array (array of column-matrices) of triangle
        eccentricities
        *dofs* is a (N x 1 x 9) arrays (arrays of row-matrices) of computed
        degrees of freedom.

        Returns
        -------
        Returns the values of interpolated function 2nd-derivatives
        [d2z/dx2, d2z/dy2, d2z/dxdy] in global coordinates at locations alpha,
        as a column-matrices of shape (N x 3 x 1).
        

## _ReducedHCT_Element.get_d2Sidksij2 {doc}

        Parameters
        ----------
        *alpha* is a (N x 3 x 1) array (array of column-matrices) of
        barycentric coordinates
        *ecc* is a (N x 3 x 1) array (array of column-matrices) of triangle
        eccentricities

        Returns
        -------
        Returns the arrays d2sdksi2 (N x 3 x 1) Hessian of shape functions
        expressed in covariant coordinates in first apex basis.
        

## _ReducedHCT_Element.get_d2Sidksij2#assign:d2V~2 {lead}
Puts back d2V in first apex basis

## _ReducedHCT_Element.get_bending_matrices {doc}

        Parameters
        ----------
        *J* is a (N x 2 x 2) array of jacobian matrices (jacobian matrix at
        triangle first apex)
        *ecc* is a (N x 3 x 1) array (array of column-matrices) of triangle
        eccentricities

        Returns
        -------
        Returns the element K matrices for bending energy expressed in
        GLOBAL nodal coordinates.
        K_ij = integral [ (d2zi/dx2 + d2zi/dy2) * (d2zj/dx2 + d2zj/dy2) dA]
        tri_J is needed to rotate dofs from local basis to global basis
        

## _ReducedHCT_Element.get_bending_matrices#assign:J1 {lead}
1) matrix to rotate dofs in global coordinates

## _ReducedHCT_Element.get_bending_matrices#assign:H_rot, area {lead}
2) matrix to rotate Hessian in global coordinates.

## _ReducedHCT_Element.get_bending_matrices#assign:K~1 {lead}
3) Computes stiffness matrix
Gauss quadrature.

## _ReducedHCT_Element.get_bending_matrices#assign:K~2 {lead}
4) With nodal (not elem) dofs

## _ReducedHCT_Element.get_bending_matrices#return {lead}
5) Need the area to compute total element energy

## _ReducedHCT_Element.get_Hrot_from_J {doc}

        Parameters
        ----------
        *J* is a (N x 2 x 2) array of jacobian matrices (jacobian matrix at
        triangle first apex)

        Returns
        -------
        Returns H_rot used to rotate Hessian from local basis of first apex,
        to global coordinates.
        if *return_area* is True, returns also the triangle area (0.5*det(J))
        

## _ReducedHCT_Element.get_Hrot_from_J#assign:J_inv {lead}
Here we try to deal with the simplest colinear cases; a null
energy and area is imposed.

## _ReducedHCT_Element.get_Kff_and_Ff {doc}

        Builds K and F for the following elliptic formulation:
        minimization of curvature energy with value of function at node
        imposed and derivatives 'free'.
        Builds the global Kff matrix in cco format.
        Builds the full Ff vec Ff = - Kfc x Uc

        Parameters
        ----------
        *J* is a (N x 2 x 2) array of jacobian matrices (jacobian matrix at
        triangle first apex)
        *ecc* is a (N x 3 x 1) array (array of column-matrices) of triangle
        eccentricities
        *triangles* is a (N x 3) array of nodes indexes.
        *Uc* is (N x 3) array of imposed displacements at nodes

        Returns
        -------
        (Kff_rows, Kff_cols, Kff_vals) Kff matrix in coo format - Duplicate
        (row, col) entries must be summed.
        Ff: force vector - dim npts * 3
        

## _ReducedHCT_Element.get_Kff_and_Ff#assign:c_indices/arg:ntri {trail}
for unused dofs, -1

## _ReducedHCT_Element.get_Kff_and_Ff#assign:f_dof_indices {lead}
vals, rows and cols indices in global dof numbering

## _ReducedHCT_Element.get_Kff_and_Ff#assign:Kff_vals {lead~1}
Extracting sub-matrices
Explanation & notations:
* Subscript f denotes 'free' degrees of freedom (i.e. dz/dx, dz/dx)
* Subscript c denotes 'condensated' (imposed) degrees of freedom
   (i.e. z at all nodes)
* F = [Ff, Fc] is the force vector
* U = [Uf, Uc] is the imposed dof vector
       [ Kff Kfc ]
* K =  [         ]  is the laplacian stiffness matrix
       [ Kcf Kff ]
* As F = K x U one gets straightforwardly: Ff = - Kfc x Uc

## _ReducedHCT_Element.get_Kff_and_Ff#assign:Kff_vals {lead~2}
Computing Kff stiffness matrix in sparse coo format

## _ReducedHCT_Element.get_Kff_and_Ff#assign:Kfc_elem {lead}
Computing Ff force vector in sparse coo format

## _ReducedHCT_Element.get_Kff_and_Ff#assign:Ff {lead}
Extracting Ff force vector in dense format
We have to sum duplicate indices -  using bincount

## _DOF_estimator {lead}
:class:_DOF_estimator, _DOF_estimator_user, _DOF_estimator_geom,
_DOF_estimator_min_E
Private classes used to compute the degree of freedom of each triangular
element for the TriCubicInterpolator.

## _DOF_estimator {doc}

    Abstract base class for classes used to perform estimation of a function
    first derivatives, and deduce the dofs for a CubicTriInterpolator using a
    reduced HCT element formulation.
    Derived classes implement compute_df(self,**kwargs), returning
    np.vstack([dfx,dfy]).T where : dfx, dfy are the estimation of the 2
    gradient coordinates.
    

## _DOF_estimator.compute_dof_from_df {doc}

        Computes reduced-HCT elements degrees of freedom, knowing the
        gradient.
        

## _DOF_estimator.get_dof_vec {doc}

        Computes the dof vector of a triangle, knowing the value of f, df and
        of the local Jacobian at each node.

        *tri_z*: array of shape (3,) of f nodal values
        *tri_dz*: array of shape (3,2) of df/dx, df/dy nodal values
        *J*: Jacobian matrix in local basis of apex 0

        Returns dof array of shape (9,) so that for each apex iapex:
            dof[iapex*3+0] = f(Ai)
            dof[iapex*3+1] = df(Ai).(AiAi+)
            dof[iapex*3+2] = df(Ai).(AiAi-)]
        

## _DOF_estimator_user {doc}
dz is imposed by user; accounts for scaling if any.

## _DOF_estimator_geom {doc}
Fast 'geometric' approximation, recommended for large arrays.

## _DOF_estimator_geom.compute_dz {doc}

        self.df is computed as weighted average of _triangles sharing a common
        node. On each triangle itri f is first assumed linear (= ~f), which
        allows to compute d~f[itri]
        Then the following approximation of df nodal values is then proposed:
            f[ipt] = SUM ( w[itri] x d~f[itri] , for itri sharing apex ipt)
        The weighted coeff. w[itri] are proportional to the angle of the
        triangle itri at apex ipt
        

## _DOF_estimator_geom.compute_dz#assign:w_node_sum {lead}
Sum of weights coeffs

## _DOF_estimator_geom.compute_dz#assign:dfx_el_w {lead}
Sum of weighted df = (dfx, dfy)

## _DOF_estimator_geom.compute_dz#assign:dfx_estim {lead}
Estimation of df

## _DOF_estimator_geom.compute_geom_weights {doc}

        Builds the (nelems x 3) weights coeffs of _triangles angles,
        renormalized so that np.sum(weights, axis=1) == np.ones(nelems)
        

## _DOF_estimator_geom.compute_geom_weights#for:ipt in range(3)/assign:angle {lead}
In the below formula we could take modulo 2. but
modulo 1. is safer regarding round-off errors (flat triangles).

## _DOF_estimator_geom.compute_geom_weights#for:ipt in range(3)/assign:weights[:, ipt] {lead}
Weight proportional to angle up np.pi/2; null weight for
degenerated cases 0 and np.pi (note that `angle` is normalized
by np.pi).

## _DOF_estimator_geom.compute_geom_grads {doc}

        Compute the (global) gradient component of f assumed linear (~f).
        returns array df of shape (nelems,2)
        df[ielem].dM[ielem] = dz[ielem] i.e. df = dz x dM = dM.T^-1 x dz
        

## _DOF_estimator_geom.compute_geom_grads#assign:dM_inv {lead}
Here we try to deal with the simplest colinear cases: a null
gradient is assumed in this case.

## _DOF_estimator_geom.compute_geom_grads#assign:df[:, 0] {lead}
With np.einsum :  could be ej,eji -> ej

## _DOF_estimator_min_E {doc}

    The 'smoothest' approximation, df is computed through global minimization
    of the bending energy:
      E(f) = integral[(d2z/dx2 + d2z/dy2 + 2 d2z/dxdy)**2 dA]
    

## _DOF_estimator_min_E.compute_dz {doc}

        Elliptic solver for bending energy minimization.
        Uses a dedicated 'toy' sparse Jacobi PCG solver.
        

## _DOF_estimator_min_E.compute_dz#assign:dz_init {lead}
Initial guess for iterative PCG solver.

## _DOF_estimator_min_E.compute_dz#assign:Kff_rows, Kff_cols, Kff_vals, Ff {lead}
Building stiffness matrix and force vector in coo format

## _DOF_estimator_min_E.compute_dz#assign:tol {lead}
Building sparse matrix and solving minimization problem
We could use scipy.sparse direct solver; however to avoid this
external dependency an implementation of a simple PCG solver with
a simple diagonal Jacobi preconditioner is implemented.

## _DOF_estimator_min_E.compute_dz#assign:err0 {lead}
If the PCG did not converge, we return the best guess between Uf0
and Uf.

## _DOF_estimator_min_E.compute_dz#if:err0 < err/call:cbook._warn_external {lead}
Maybe a good occasion to raise a warning here ?

## _DOF_estimator_min_E.compute_dz#assign:dz {lead}
Building dz from Uf

## _Sparse_Matrix_coo {lead}
The following private :class:_Sparse_Matrix_coo and :func:_cg provide
a PCG sparse solver for (symmetric) elliptic problems.

## _Sparse_Matrix_coo.__init__ {doc}

        Creates a sparse matrix in coo format
        *vals*: arrays of values of non-null entries of the matrix
        *rows*: int arrays of rows of non-null entries of the matrix
        *cols*: int arrays of cols of non-null entries of the matrix
        *shape*: 2-tuple (n,m) of matrix shape

        

## _Sparse_Matrix_coo.dot {doc}

        Dot product of self by a vector *V* in sparse-dense to dense format
        *V* dense vector of shape (self.m,)
        

## _Sparse_Matrix_coo.compress_csc {doc}

        Compress rows, cols, vals / summing duplicates. Sort for csc format.
        

## _Sparse_Matrix_coo.compress_csr {doc}

        Compress rows, cols, vals / summing duplicates. Sort for csr format.
        

## _Sparse_Matrix_coo.to_dense {doc}

        Returns a dense matrix representing self.
        Mainly for debugging purposes.
        

## _Sparse_Matrix_coo.diag {doc}

        Returns the (dense) vector of the diagonal elements.
        

## _Sparse_Matrix_coo.diag#assign:diag/arg:min(self.n, self.n)/arg:self.n~1 {trail}
default 0.

## _cg {doc}

    Use Preconditioned Conjugate Gradient iteration to solve A x = b
    A simple Jacobi (diagonal) preconditionner is used.

    Parameters
    ----------
    A: _Sparse_Matrix_coo
        *A* must have been compressed before by compress_csc or
        compress_csr method.

    b: array
        Right hand side of the linear system.

    Returns
    -------
    x: array.
        The converged solution.
    err: float
        The absolute error np.linalg.norm(A.dot(x) - b)

    Other parameters
    ----------------
    x0: array.
        Starting guess for the solution.
    tol: float.
        Tolerance to achieve. The algorithm terminates when the relative
        residual is below tol.
    maxiter: integer.
        Maximum number of iterations. Iteration will stop
        after maxiter steps even if the specified tolerance has not
        been achieved.
    

## _cg#assign:kvec~1 {lead}
Jacobi pre-conditioner

## _cg#assign:kvec~2 {lead}
For diag elem < 1e-6 we keep 1e-6.

## _cg#if:x0 is None {lead}
Initial guess

## _cg#while:(np.sqrt(abs(rho)) > tol*b_norm) and (k < maxiter) {lead}
Following C. T. Kelley

## _cg#while:(np.sqrt(abs(rho)) > tol*b_norm) and (k < maxiter)/assign:k {lead}
err = np.linalg.norm(A.dot(x) - b) # absolute accuracy - not used

## _safe_inv22_vectorized {lead~1}
The following private functions:
    :func:`_safe_inv22_vectorized`
    :func:`_pseudo_inv22sym_vectorized`
    :func:`_prod_vectorized`
    :func:`_scalar_vectorized`
    :func:`_transpose_vectorized`
    :func:`_roll_vectorized`
    :func:`_to_matrix_vectorized`
    :func:`_extract_submatrices`
provide fast numpy implementation of some standard operations on arrays of
matrices - stored as (:, n_rows, n_cols)-shaped np.arrays.

## _safe_inv22_vectorized {lead~2}
Development note: Dealing with pathologic 'flat' triangles in the
CubicTriInterpolator code and impact on (2,2)-matrix inversion functions
:func:`_safe_inv22_vectorized` and :func:`_pseudo_inv22sym_vectorized`.

Goals:
1) The CubicTriInterpolator should be able to handle flat or almost flat
   triangles without raising an error,
2) These degenerated triangles should have no impact on the automatic dof
   calculation (associated with null weight for the _DOF_estimator_geom and
   with null energy for the _DOF_estimator_min_E),
3) Linear patch test should be passed exactly on degenerated meshes,
4) Interpolation (with :meth:`_interpolate_single_key` or
   :meth:`_interpolate_multi_key`) shall be correctly handled even *inside*
   the pathologic triangles, to interact correctly with a TriRefiner class.

Difficulties:
Flat triangles have rank-deficient *J* (so-called jacobian matrix) and
*metric* (the metric tensor = J x J.T). Computation of the local
tangent plane is also problematic.

Implementation:
Most of the time, when computing the inverse of a rank-deficient matrix it
is safe to simply return the null matrix (which is the implementation in
:func:`_safe_inv22_vectorized`). This is because of point 2), itself
enforced by:
   - null area hence null energy in :class:`_DOF_estimator_min_E`
   - angles close or equal to 0 or np.pi hence null weight in
     :class:`_DOF_estimator_geom`.
     Note that the function angle -> weight is continuous and maximum for an
     angle np.pi/2 (refer to :meth:`compute_geom_weights`)
The exception is the computation of barycentric coordinates, which is done
by inversion of the *metric* matrix. In this case, we need to compute a set
of valid coordinates (1 among numerous possibilities), to ensure point 4).
We benefit here from the symmetry of metric = J x J.T, which makes it easier
to compute a pseudo-inverse in :func:`_pseudo_inv22sym_vectorized`

## _safe_inv22_vectorized {doc}

    Inversion of arrays of (2,2) matrices, returns 0 for rank-deficient
    matrices.

    *M* : array of (2,2) matrices to inverse, shape (n,2,2)
    

## _safe_inv22_vectorized#assign:rank2 {lead}
We set delta_inv to 0. in case of a rank deficient matrix; a
rank-deficient input matrix *M* will lead to a null matrix in output

## _safe_inv22_vectorized#if:np.all(rank2)/assign:delta_inv {lead}
Normal 'optimized' flow.

## _safe_inv22_vectorized#if:np.all(rank2)/else/assign:delta_inv {lead}
'Pathologic' flow.

## _pseudo_inv22sym_vectorized {doc}

    Inversion of arrays of (2,2) SYMMETRIC matrices; returns the
    (Moore-Penrose) pseudo-inverse for rank-deficient matrices.

    In case M is of rank 1, we have M = trace(M) x P where P is the orthogonal
    projection on Im(M), and we return trace(M)^-1 x P == M / trace(M)**2
    In case M is of rank 0, we return the null matrix.

    *M* : array of (2,2) matrices to inverse, shape (n,2,2)
    

## _pseudo_inv22sym_vectorized#if:np.all(rank2)/assign:M_inv[:, 0, 0] {lead}
Normal 'optimized' flow.

## _pseudo_inv22sym_vectorized#if:np.all(rank2)/else/assign:delta {lead}
'Pathologic' flow.
Here we have to deal with 2 sub-cases
1) First sub-case: matrices of rank 2:

## _pseudo_inv22sym_vectorized#if:np.all(rank2)/else/assign:rank01 {lead}
2) Second sub-case: rank-deficient matrices of rank 0 and 1:

## _pseudo_inv22sym_vectorized#if:np.all(rank2)/else/assign:M_inv[rank01, 0, 0] {lead}
sq_tr_inv = 1. / tr**2

## _prod_vectorized {doc}

    Matrix product between arrays of matrices, or a matrix and an array of
    matrices (*M1* and *M2*)
    

## _scalar_vectorized {doc}

    Scalar product between scalars and matrices.
    

## _transpose_vectorized {doc}

    Transposition of an array of matrices *M*.
    

## _roll_vectorized {doc}

    Rolls an array of matrices along an axis according to an array of indices
    *roll_indices*
    *axis* can be either 0 (rolls rows) or 1 (rolls columns).
    

## _roll_vectorized#assign:M_roll {lead}
Builds the rolled matrix

## _to_matrix_vectorized {doc}

    Builds an array of matrices from individuals np.arrays of identical
    shapes.
    *M*: ncols-list of nrows-lists of shape sh.

    Returns M_res np.array of shape (sh, nrow, ncols) so that:
        M_res[...,i,j] = M[i][j]
    

## _extract_submatrices {doc}

    Extracts selected blocks of a matrices *M* depending on parameters
    *block_indices* and *block_size*.

    Returns the array of extracted matrices *Mres* so that:
        M_res[...,ir,:] = M[(block_indices*block_size+ir), :]
    
