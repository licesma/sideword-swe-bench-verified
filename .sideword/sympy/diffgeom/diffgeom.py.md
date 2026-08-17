---
style: plain
---

## <module>#import:sympy.tensor.array {lead}
TODO you are a bit excessive in the use of Dummies
TODO dummy point, literal field
TODO too often one needs to call doit or simplify on the output, check the
tests and find out why

## Patch.__new__#call:obj.manifold.patches.append/arg:obj {trail}
deprecated

## CoordSystem.__new__#if:symbols is None {lead}
canonicallize the symbols

## CoordSystem.__new__#assign:rel_temp {lead}
canonicallize the relations

## CoordSystem.__new__#assign:obj {lead}
construct the object

## CoordSystem.__new__#assign:obj.transforms {lead}
Add deprecated attributes

## CoordSystem.__new__#call:obj.patch.coord_systems.append/arg:obj {trail}
deprecated

## CoordSystem.__new__#assign:obj._dummies {trail}
deprecated

## CoordSystem.transformation {lead}
\#########################################################################
Finding transformation relation
\#########################################################################

## CoordSystem.transformation {doc}

        Return coordinate transform relation from *self* to *sys* as Lambda.
        

## CoordSystem._inverse_transformation#assign:forward_transform {lead}
Find the transformation relation from sys2 to sys1

## CoordSystem._indirect_transformation#assign:path {lead}
Find the transformation relation between two indirectly connected coordinate systems

## CoordSystem._dijkstra#assign:relations {lead}
Use Dijkstra algorithm to find the shortest path between two indirectly-connected
coordinate systems

## CoordSystem._dijkstra#assign:path_dict {trail}
minimum distance, path, times of visited

## CoordSystem._inv_transf#assign:inv_from {lead}
Will be removed when connect_to is removed

## CoordSystem._fill_gaps_in_transformations#raise:NotImplementedError {lead}
Will be removed when connect_to is removed

## CoordSystem.transform {lead}
\#########################################################################
Coordinate transformations
\#########################################################################

## CoordSystem.transform {doc}

        Return the result of coordinate transformation from *self* to *sys*.
        If coordinates are not given, coordinate symbols of *self* are used.
        

## CoordSystem.coord_tuple_transform_to {doc}
Transform ``coords`` to coord system ``to_sys``.

## CoordSystem.jacobian {doc}

        Return the jacobian matrix of a transformation.
        

## CoordSystem.jacobian_determinant {doc}
Return the jacobian determinant of a transformation.

## CoordSystem.point {lead}
\#########################################################################
Points
\#########################################################################

## CoordSystem.point {doc}
Create a ``Point`` with coordinates given in this coord system.

## CoordSystem.point_to_coords {doc}
Calculate the coordinates of a point in this coord system.

## CoordSystem.base_scalar {lead}
\#########################################################################
Base fields.
\#########################################################################

## CoordSystem.base_scalar {doc}
Return ``BaseScalarField`` that takes a point and returns one of the coordinates.

## CoordSystem.base_scalars {doc}
Returns a list of all coordinate functions.
        For more details see the ``base_scalar`` method of this class.

## CoordSystem.base_vector {doc}
Return a basis vector field.
        The basis vector field for this coordinate system. It is also an
        operator on scalar fields.

## CoordSystem.base_vectors {doc}
Returns a list of all base vectors.
        For more details see the ``base_vector`` method of this class.

## CoordSystem.base_oneform {doc}
Return a basis 1-form field.
        The basis one-form field for this coordinate system. It is also an
        operator on vector fields.

## CoordSystem.base_oneforms {doc}
Returns a list of all base oneforms.
        For more details see the ``base_oneform`` method of this class.

## Point.coords {doc}

        Coordinates of the point in given coordinate system. If coordinate system
        is not passed, it returns the coordinates in the coordinate system in which
        the poin was defined.
        

## BaseScalarField.__call__ {doc}
Evaluating the field at a point or doing nothing.
        If the argument is a ``Point`` instance, the field is evaluated at that
        point. The field is returned itself if the argument is any other
        object. It is so in order to have working recursive calling mechanics
        for all fields (check the ``__call__`` method of ``Expr``).
        

## BaseScalarField.__call__#return {lead}
XXX Calling doit  is necessary with all the Subs expressions
XXX Calling simplify is necessary with all the trig expressions

## BaseScalarField.free_symbols {lead}
XXX Workaround for limitations on the content of args

## BaseVectorField.__call__ {doc}
Apply on a scalar field.
        The action of a vector field on a scalar field is a directional
        differentiation.
        If the argument is not a scalar field an error is raised.
        

## BaseVectorField.__call__#assign:d_var {lead}
First step: e_x(x+r**2) -> e_x(x) + 2*r*e_x(r)

## BaseVectorField.__call__#assign:d_funcs {lead}
TODO: you need a real dummy function for the next line

## BaseVectorField.__call__#assign:coords {lead}
Second step: e_x(x) -> 1 and e_x(r) -> cos(atan2(x, y))

## BaseVectorField.__call__#assign:result~1 {lead}
Remove the dummies

## _find_coords#assign:fields {lead}
Finds CoordinateSystems existing in expr

## Commutator.__new__#if:len(coord_sys) == 1/if:all(isinstance(v, BaseVectorField) for v in (v1, v2)) {lead}
Only one coordinate systems is used, hence it is easy enough to
actually evaluate the commutator.

## Commutator.__new__#if:len(coord_sys) == 1/else/assign:obj._v1 {trail}
deprecated assignment

## Commutator.__new__#if:len(coord_sys) == 1/else/assign:obj._v2 {trail}
deprecated assignment

## Commutator.__call__ {doc}
Apply on a scalar field.
        If the argument is not a scalar field an error is raised.
        

## Differential.__new__#if:isinstance(form_field, Differential)/else/assign:obj._form_field {trail}
deprecated assignment

## Differential.__call__ {doc}
Apply on a list of vector_fields.

        Explanation
        ===========

        If the number of vector fields supplied is not equal to 1 + the order of
        the form field inside the differential the result is undefined.

        For 1-forms (i.e. differentials of scalar fields) the evaluation is
        done as `df(v)=v(f)`. However if `v` is ``None`` instead of a vector
        field, the differential is returned unchanged. This is done in order to
        permit partial contractions for higher forms.

        In the general case the evaluation is done by applying the form field
        inside the differential on a list with one less elements than the number
        of elements in the original list. Lowering the number of vector fields
        is achieved through replacing each pair of fields by their
        commutator.

        If the arguments are not vectors or ``None``s an error is raised.
        

## Differential.__call__#if:k == 1/else/assign:f {lead}
For higher form it is more complicated:
Invariant formula:
https://en.wikipedia.org/wiki/Exterior_derivative#Invariant_formula
df(v1, ... vn) = +/- vi(f(v1..no i..vn))
                 +/- f([vi,vj],v1..no i, no j..vn)

## Differential.__call__#if:k == 1/else/for:i in range(k)/for:j in range(i + 1, k)/if:c {trail}
TODO this is ugly - the Commutator can be Zero and

## Differential.__call__#if:k == 1/else/for:i in range(k)/for:j in range(i + 1, k)/if:c/assign:t {lead}
this causes the next line to fail

## TensorProduct.__call__ {doc}
Apply on a list of fields.

        If the number of input fields supplied is not equal to the order of
        the tensor product field, the list of arguments is padded with ``None``'s.

        The list of arguments is divided in sublists depending on the order of
        the forms inside the tensor product. The sublists are provided as
        arguments to these forms and the resulting expressions are given to the
        constructor of ``TensorProduct``.

        

## WedgeProduct.__call__ {lead}
TODO the calculation of signatures is slow
TODO you do not need all these permutations (neither the prefactor)

## WedgeProduct.__call__ {doc}
Apply on a list of vector_fields.
        The expression is rewritten internally in terms of tensor products and evaluated.

## LieDerivative.__new__#if:expr_form_ord > 0/assign:obj._v_field {lead}
deprecated assignments

## BaseCovarDerivativeOp.__new__#assign:obj._coord_sys {lead}
deprecated assignments

## BaseCovarDerivativeOp.__call__ {doc}
Apply on a scalar field.

        The action of a vector field on a scalar field is a directional
        differentiation.
        If the argument is not a scalar field the behaviour is undefined.
        

## BaseCovarDerivativeOp.__call__#assign:d_funcs {lead}
First step: replace all vectors with something susceptible to
derivation and do the derivation
TODO: you need a real dummy function for the next line

## BaseCovarDerivativeOp.__call__#assign:d_result~3 {lead}
Second step: backsubstitute the vectors in

## BaseCovarDerivativeOp.__call__#assign:derivs {lead}
Third step: evaluate the derivatives of the vectors

## BaseCovarDerivativeOp.__call__#assign:result~1 {lead}
XXX: This substitution can fail when there are Dummy symbols and the
cache is disabled: https://github.com/sympy/sympy/issues/17794

## BaseCovarDerivativeOp.__call__#assign:result~2 {lead}
Remove the dummies

## CovarDerivativeOp.__new__#assign:obj._wrt {lead}
deprecated assigments

## intcurve_series {lead}
\##############################################################################
Integral curves on vector fields
\##############################################################################

## intcurve_series.iter_vfield {doc}
Return ``vector_field`` called `i` times on ``scalar_field``.

## intcurve_series.taylor_terms_per_coord {doc}
Return the series for one of the coordinates.

## dummyfy {lead}
\##############################################################################
Helpers
\##############################################################################

## dummyfy#assign:d_args {lead}
TODO Is this a good idea?

## contravariant_order {lead}
\##############################################################################
Helpers
\##############################################################################

## contravariant_order#if:isinstance(expr, Add) {lead}
TODO move some of this to class methods.
TODO rewrite using the .as_blah_blah methods

## contravariant_order#if:isinstance(expr, Add)/else {trail}
If it does not contain anything related to the diffgeom module and it is _strict

## covariant_order#if:isinstance(expr, Add) {lead}
TODO move some of this to class methods.
TODO rewrite using the .as_blah_blah methods

## covariant_order#if:isinstance(expr, Add)/else {trail}
If it does not contain anything related to the diffgeom module and it is _strict

## vectors_in_basis {lead}
\##############################################################################
Coordinate transformation functions
\##############################################################################

## twoform_to_matrix {lead}
\##############################################################################
Coordinate-dependent functions
\##############################################################################

## metric_to_Christoffel_2nd#assign:matrix~1 {lead}
XXX workaround, inverting a matrix does not work if it contains non
symbols
matrix = twoform_to_matrix(expr).inv()

## metric_to_Christoffel_2nd#assign:christoffel {lead}
XXX end of workaround

## _deprecated_container {lead}
\##############################################################################
Classes for deprecation
\##############################################################################

## _deprecated_container.__init__ {lead}
This class gives deprecation warning.
When deprecated features are completely deleted, this should be removed as well.
See https://github.com/sympy/sympy/pull/19368
