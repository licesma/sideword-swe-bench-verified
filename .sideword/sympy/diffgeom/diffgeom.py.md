---
style: plain
---

## <module>#import:sympy.tensor.array {lead}
TODO you are a bit excessive in the use of Dummies
TODO dummy point, literal field
TODO too often one needs to call doit or simplify on the output, check the
tests and find out why

## Manifold {doc}
Object representing a mathematical manifold.

    The only role that this object plays is to keep a list of all patches
    defined on the manifold. It does not provide any means to study the
    topological characteristics of the manifold that it represents.

    

## Manifold.__new__#return {lead}
The patches list is necessary if a Patch instance needs to enumerate
other Patch instance on the same manifold.

## Patch.__new__ {lead}
Contains a reference to the parent manifold in order to be able to access
other patches.

## Patch.__new__#return {lead}
The list of coordinate systems is necessary for an instance of
CoordSystem to enumerate other coord systems on the patch.

## CoordSystem.__new__ {lead}
 Contains a reference to the parent patch in order to be able to access
other coordinate system charts.

## CoordSystem.__new__#if:not names {lead}
names is not in args because it is related only to printing, not to
identifying the CoordSystem instance.

## CoordSystem.__new__#assign:obj._dummies {lead}
All the coordinate transformation logic is in this dictionary in the
form of:
 key = other coordinate system
 value = tuple of  # TODO make these Lambda instances
         - list of `Dummy` coordinates in this coordinate system
         - list of expressions as a function of the Dummies giving
         the coordinates in another coordinate system

## CoordSystem.connect_to {lead}
\#########################################################################
Coordinate transformations.
\#########################################################################

## CoordSystem.connect_to {doc}
Register the transformation used to switch to another coordinate system.

        Parameters
        ==========

        to_sys
            another instance of ``CoordSystem``
        from_coords
            list of symbols in terms of which ``to_exprs`` is given
        to_exprs
            list of the expressions of the new coordinate tuple
        inverse
            try to deduce and register the inverse transformation
        fill_in_gaps
            try to deduce other transformation that are made
            possible by composing the present transformation with other already
            registered transformation

        

## CoordSystem._inv_transf#assign:inv_from {lead}
TODO, check for results, get solve to return results in definite
format instead of wondering dict/tuple/whatever.
As it is at the moment this is an ugly hack for changing the format

## CoordSystem._fill_gaps_in_transformations#raises:NotImplementedError {post}
TODO

## CoordSystem.coord_tuple_transform_to {doc}
Transform ``coords`` to coord system ``to_sys``.

        See the docstring of ``CoordSystem`` for examples.

## CoordSystem.jacobian {doc}
Return the jacobian matrix of a transformation.

## CoordSystem.coord_function {lead}
\#########################################################################
Base fields.
\#########################################################################

## CoordSystem.coord_function {doc}
Return a ``BaseScalarField`` that takes a point and returns one of the coords.

        Takes a point and returns its coordinate in this coordinate system.

        See the docstring of ``CoordSystem`` for examples.

## CoordSystem.coord_functions {doc}
Returns a list of all coordinate functions.

        For more details see the ``coord_function`` method of this class.

## CoordSystem.base_vector {doc}
Return a basis vector field.

        The basis vector field for this coordinate system. It is also an
        operator on scalar fields.

        See the docstring of ``CoordSystem`` for examples.

## CoordSystem.base_vectors {doc}
Returns a list of all base vectors.

        For more details see the ``base_vector`` method of this class.

## CoordSystem.base_oneform {doc}
Return a basis 1-form field.

        The basis one-form field for this coordinate system. It is also an
        operator on vector fields.

        See the docstring of ``CoordSystem`` for examples.

## CoordSystem.base_oneforms {doc}
Returns a list of all base oneforms.

        For more details see the ``base_oneform`` method of this class.

## CoordSystem.point {lead}
\#########################################################################
Points.
\#########################################################################

## CoordSystem.point {doc}
Create a ``Point`` with coordinates given in this coord system.

        See the docstring of ``CoordSystem`` for examples.

## CoordSystem.point_to_coords {doc}
Calculate the coordinates of a point in this coord system.

        See the docstring of ``CoordSystem`` for examples.

## CoordSystem._latex {lead}
\#########################################################################
Printing.
\#########################################################################

## Point.coords {doc}
Coordinates of the point in a given coordinate system.

        If ``to_sys`` is ``None`` it returns the coordinates in the system in
        which the point was defined.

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

## BaseVectorField.__call__#return {trail}
XXX doit for the Subs instances

## Commutator.__new__#if:len(coord_sys) == 1/if:all(isinstance(v, BaseVectorField) for v in (v1, v2)) {lead}
Only one coordinate systems is used, hence it is easy enough to
actually evaluate the commutator.

## Commutator.__call__ {doc}
Apply on a scalar field.

        If the argument is not a scalar field an error is raised.
        

## Differential.__call__ {doc}
Apply on a list of vector_fields.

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
http://en.wikipedia.org/wiki/Exterior_derivative#Invariant_formula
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

## BaseCovarDerivativeOp.__call__#return {trail}
TODO .doit() # XXX doit for the Subs instances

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
