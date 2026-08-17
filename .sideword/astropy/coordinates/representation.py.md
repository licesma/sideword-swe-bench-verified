---
style: numpy
---

## <module> {doc}

In this module, we define the coordinate representation classes, which are
used to represent low-level cartesian, spherical, cylindrical, and other
coordinates.


## REPRESENTATION_CLASSES {lead}
Module-level dict mapping representation string alias names to classes.
This is populated by the metaclass init so all representation and differential
classes get registered automatically.

## _recommended_units_deprecation {lead}
recommended_units deprecation message; if the attribute is removed later,
also remove its use in BaseFrame._get_representation_info.

## _array2string#assign:kwargs {lead}
Mimic numpy >=1.12 array2string, in which structured arrays are
typeset taking into account all printoptions.

## _array2string#if:NUMPY_LT_1_12/import:numpy.core.arrayprint {lead}
Mimic StructureFormat from numpy >=1.12 assuming float-only data.

## _array2string#if:NUMPY_LT_1_12/assign:kwargs['formatter'] {lead}
Before 1.12, structures arrays were set as "numpystr",
so that is the formmater we need to replace.

## _array2string#if:NUMPY_LT_1_12/else/if:NUMPY_LT_1_14 {trail}
in 1.14, style is no longer used (and deprecated)

## _combine_xyz {doc}

    Combine components ``x``, ``y``, ``z`` into a single Quantity array.

    Parameters
    ----------
    x, y, z : `~astropy.units.Quantity`
        The individual x, y, and z components.
    xyz_axis : int, optional
        The axis in the final array along which the x, y, z components
        should be stored (default: 0).

    Returns
    -------
    xyz : `~astropy.units.Quantity`
        With dimension 3 along ``xyz_axis``, i.e., using the default of ``0``,
        the shape will be ``(3,) + x.shape``.
    

## _combine_xyz#assign:result_ndim {lead}
Add new axis in x, y, z so one can concatenate them around it.
NOTE: just use np.stack once our minimum numpy version is 1.10.

## _combine_xyz#assign:cls {lead}
Get x, y, z to the same units (this is very fast for identical units)
since np.concatenate cannot deal with quantity.

## BaseRepresentationOrDifferential {doc}
3D coordinate representations and differentials.

    Parameters
    ----------
    comp1, comp2, comp3 : `~astropy.units.Quantity` or subclass
        The components of the 3D point or differential.  The names are the
        keys and the subclasses the values of the ``attr_classes`` attribute.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## BaseRepresentationOrDifferential.__array_priority__ {lead}
Ensure multiplication/division with ndarray or Quantity doesn't lead to
object arrays.

## BaseRepresentationOrDifferential.__init__#assign:args {lead}
make argument a list, so we can pop them off.

## BaseRepresentationOrDifferential.__init__#assign:attrs~2 {lead}
Pass attributes through the required initializing classes.

## BaseRepresentationOrDifferential.__init__#for:component, attr in zip(components, attrs) {lead}
Set private attributes for the attributes. (If not defined explicitly
on the class, the metaclass will define properties to access these.)

## BaseRepresentationOrDifferential.get_name {doc}
Name of the representation or differential.

        In lower case, with any trailing 'representation' or 'differential'
        removed. (E.g., 'spherical' for
        `~astropy.coordinates.SphericalRepresentation` or
        `~astropy.coordinates.SphericalDifferential`.)
        

## BaseRepresentationOrDifferential.from_cartesian#decorator:classmethod {lead}
The two methods that any subclass has to define.

## BaseRepresentationOrDifferential.from_cartesian {doc}
Create a representation of this class from a supplied Cartesian one.

        Parameters
        ----------
        other : `CartesianRepresentation`
            The representation to turn into this class

        Returns
        -------
        representation : object of this class
            A new representation of this class's type.
        

## BaseRepresentationOrDifferential.from_cartesian#raise:NotImplementedError {lead}
Note: the above docstring gets overridden for differentials.

## BaseRepresentationOrDifferential.to_cartesian {doc}
Convert the representation to its Cartesian form.

        Note that any differentials get dropped.

        Returns
        -------
        cartrepr : `CartesianRepresentation`
            The representation in Cartesian form.
        

## BaseRepresentationOrDifferential.to_cartesian#raise:NotImplementedError {lead}
Note: the above docstring gets overridden for differentials.

## BaseRepresentationOrDifferential.components {doc}
A tuple with the in-order names of the coordinate components.

## BaseRepresentationOrDifferential._apply {doc}
Create a new representation or differential with ``method`` applied
        to the component data.

        In typical usage, the method is any of the shape-changing methods for
        `~numpy.ndarray` (``reshape``, ``swapaxes``, etc.), as well as those
        picking particular elements (``__getitem__``, ``take``, etc.), which
        are all defined in `~astropy.utils.misc.ShapedLikeNDArray`. It will be
        applied to the underlying arrays (e.g., ``x``, ``y``, and ``z`` for
        `~astropy.coordinates.CartesianRepresentation`), with the results used
        to create a new instance.

        Internally, it is also used to apply functions to the components
        (in particular, `~numpy.broadcast_to`).

        Parameters
        ----------
        method : str or callable
            If str, it is the name of a method that is applied to the internal
            ``components``. If callable, the function is applied.
        args : tuple
            Any positional arguments for ``method``.
        kwargs : dict
            Any keyword arguments for ``method``.
        

## BaseRepresentationOrDifferential.shape~1 {doc}
The shape of the instance and underlying arrays.

        Like `~numpy.ndarray.shape`, can be set to a new shape by assigning a
        tuple.  Note that if different instances share some but not all
        underlying data, setting the shape of one instance can make the other
        instance unusable.  Hence, it is strongly recommended to get new,
        reshaped instances with the ``reshape`` method.

        Raises
        ------
        AttributeError
            If the shape of any of the components cannot be changed without the
            arrays being copied.  For these cases, use the ``reshape`` method
            (which copies any arrays that cannot be reshaped in-place).
        

## BaseRepresentationOrDifferential.shape~2#assign:reshaped {lead}
We keep track of arrays that were already reshaped since we may have
to return those to their original shape if a later shape-setting
fails. (This can happen since coordinates are broadcast together.)

## BaseRepresentationOrDifferential._scale_operation#decorator:abc.abstractmethod {lead}
Required to support multiplication and division, and defined by the base
representation and differential classes.

## BaseRepresentationOrDifferential.__pos__ {lead}
Follow numpy convention and make an independent copy.

## BaseRepresentationOrDifferential._combine_operation#decorator:abc.abstractmethod {lead}
Required to support addition and subtraction, and defined by the base
representation and differential classes.

## BaseRepresentationOrDifferential._values#decorator:property {lead}
The following are used for repr and str

## BaseRepresentationOrDifferential._values {doc}
Turn the coordinates into a record array with the coordinate values.

        The record array fields will have the component names.
        

## BaseRepresentationOrDifferential._units {doc}
Return a dictionary with the units of the coordinate components.

## _make_getter {doc}
Make an attribute getter for use in a property.

    Parameters
    ----------
    component : str
        The name of the component that should be accessed.  This assumes the
        actual value is stored in an attribute of that name prefixed by '_'.
    

## _make_getter#assign:component {lead}
This has to be done in a function to ensure the reference to component
is not lost/redirected.

## MetaBaseRepresentation {lead}
Need to also subclass ABCMeta rather than type, so that this meta class can
be combined with a ShapedLikeNDArray subclass (which is an ABC).  Without it:
"TypeError: metaclass conflict: the metaclass of a derived class must be a
 (non-strict) subclass of the metaclasses of all its bases"

## MetaBaseRepresentation.__init__#if:cls.__name__ == 'BaseRepresentation' {lead}
Register representation name (except for BaseRepresentation)

## MetaBaseRepresentation.__init__#if:'recommended_units' in dct/call:dct.setdefault {lead}
Ensure we don't override the property that warns about the
deprecation, but that the value remains the same.

## MetaBaseRepresentation.__init__#for:component in cls.attr_classes {lead}
define getters for any component that does not yet have one.

## BaseRepresentation {doc}
Base for representing a point in a 3D coordinate system.

    Parameters
    ----------
    comp1, comp2, comp3 : `~astropy.units.Quantity` or subclass
        The components of the 3D points.  The names are the keys and the
        subclasses the values of the ``attr_classes`` attribute.
    differentials : dict, `BaseDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single `BaseDifferential`
        subclass instance, or a dictionary with keys set to a string
        representation of the SI unit with which the differential (derivative)
        is taken. For example, for a velocity differential on a positional
        representation, the key would be ``'s'`` for seconds, indicating that
        the derivative is a time derivative.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.

    Notes
    -----
    All representation classes should subclass this base representation class,
    and define an ``attr_classes`` attribute, an `~collections.OrderedDict`
    which maps component names to the class that creates them. They must also
    define a ``to_cartesian`` method and a ``from_cartesian`` class method. By
    default, transformations are done via the cartesian system, but classes
    that want to define a smarter transformation path can overload the
    ``represent_as`` method. If one wants to use an associated differential
    class, one should also define ``unit_vectors`` and ``scale_factors``
    methods (see those methods for details).
    

## BaseRepresentation.__init__#call:super().__init__ {lead}
Handle any differentials passed in.

## BaseRepresentation._validate_differentials {doc}

        Validate that the provided differentials are appropriate for this
        representation and recast/reshape as necessary and then return.

        Note that this does *not* set the differentials on
        ``self._differentials``, but rather leaves that for the caller.
        

## BaseRepresentation._validate_differentials#if:differentials is None {lead}
Now handle the actual validation of any specified differential classes

## BaseRepresentation._validate_differentials#if:differentials is None/elif:isinstance(differentials, BaseDifferential)/if:isinstance(differentials, RadialDifferential) and isinstance(self, UnitSphericalRepresentation) {lead}
We can't handle auto-determining the key for this combo

## BaseRepresentation._validate_differentials#for:key in differentials/if:isinstance(diff, RadialDifferential) and isinstance(self, UnitSphericalRepresentation)/pass {lead}
We trust the passing of a key for a RadialDifferential
attached to a UnitSphericalRepresentation because it will not
have a paired component name (UnitSphericalRepresentation has
no .distance) to automatically determine the expected key

## BaseRepresentation._validate_differentials#for:key in differentials/if:diff.shape != self.shape {lead}
For now, we are very rigid: differentials must have the same shape
as the representation. This makes it easier to handle __getitem__
and any other shape-changing operations on representations that
have associated differentials

## BaseRepresentation._validate_differentials#for:key in differentials/if:diff.shape != self.shape/raise:ValueError {lead}
TODO: message of IncompatibleShapeError is not customizable,
      so use a valueerror instead?

## BaseRepresentation._raise_if_has_differentials {doc}

        Used to raise a consistent exception for any operation that is not
        supported when a representation has differentials attached.
        

## BaseRepresentation.differentials {doc}
A dictionary of differential class instances.

        The keys of this dictionary must be a string representation of the SI
        unit with which the differential (derivative) is taken. For example, for
        a velocity differential on a positional representation, the key would be
        ``'s'`` for seconds, indicating that the derivative is a time
        derivative.
        

## BaseRepresentation.unit_vectors {lead}
We do not make unit_vectors and scale_factors abstract methods, since
they are only necessary if one also defines an associated Differential.
Also, doing so would break pre-differential representation subclasses.

## BaseRepresentation.unit_vectors {doc}
Cartesian unit vectors in the direction of each component.

        Given unit vectors :math:`\hat{e}_c` and scale factors :math:`f_c`,
        a change in one component of :math:`\delta c` corresponds to a change
        in representation of :math:`\delta c \times f_c \times \hat{e}_c`.

        Returns
        -------
        unit_vectors : dict of `CartesianRepresentation`
            The keys are the component names.
        

## BaseRepresentation.scale_factors {doc}
Scale factors for each component's direction.

        Given unit vectors :math:`\hat{e}_c` and scale factors :math:`f_c`,
        a change in one component of :math:`\delta c` corresponds to a change
        in representation of :math:`\delta c \times f_c \times \hat{e}_c`.

        Returns
        -------
        scale_factors : dict of `~astropy.units.Quantity`
            The keys are the component names.
        

## BaseRepresentation._re_represent_differentials {doc}
Re-represent the differentials to the specified classes.

        This returns a new dictionary with the same keys but with the
        attached differentials converted to the new differential classes.
        

## BaseRepresentation._re_represent_differentials#if:not self.differentials and differential_class/elif:len(self.differentials) == 1 and inspect.isclass(differential_class) and issubclass(differential_class, BaseDifferential)/assign:differential_class {lead}
TODO: is there a better way to do this?

## BaseRepresentation.represent_as {doc}
Convert coordinates to another representation.

        If the instance is of the requested class, it is returned unmodified.
        By default, conversion is done via cartesian coordinates.

        Parameters
        ----------
        other_class : `~astropy.coordinates.BaseRepresentation` subclass
            The type of representation to turn the coordinates into.
        differential_class : dict of `~astropy.coordinates.BaseDifferential`, optional
            Classes in which the differentials should be represented.
            Can be a single class if only a single differential is attached,
            otherwise it should be a `dict` keyed by the same keys as the
            differentials.
        

## BaseRepresentation.represent_as#if:other_class is self.__class__ and not differential_class/else/assign:new_rep {lead}
The default is to convert via cartesian coordinates

## BaseRepresentation.with_differentials {doc}

        Create a new representation with the same positions as this
        representation, but with these new differentials.

        Differential keys that already exist in this object's differential dict
        are overwritten.

        Parameters
        ----------
        differentials : Sequence of `~astropy.coordinates.BaseDifferential`
            The differentials for the new representation to have.

        Returns
        -------
        newrepr
            A copy of this representation, but with the ``differentials`` as
            its differentials.
        

## BaseRepresentation.with_differentials#assign:new_rep {lead}
We shallow copy the differentials dictionary so we don't update the
current object's dictionary when adding new keys

## BaseRepresentation.without_differentials {doc}
Return a copy of the representation without attached differentials.

        Returns
        -------
        newrepr
            A shallow copy of this representation, without any differentials.
            If no differentials were present, no copy is made.
        

## BaseRepresentation.from_representation {doc}
Create a new instance of this representation from another one.

        Parameters
        ----------
        representation : `~astropy.coordinates.BaseRepresentation` instance
            The presentation that should be converted to this class.
        

## BaseRepresentation._apply {doc}
Create a new representation with ``method`` applied to the component
        data.

        This is not a simple inherit from ``BaseRepresentationOrDifferential``
        because we need to call ``._apply()`` on any associated differential
        classes.

        See docstring for `BaseRepresentationOrDifferential._apply`.

        Parameters
        ----------
        method : str or callable
            If str, it is the name of a method that is applied to the internal
            ``components``. If callable, the function is applied.
        args : tuple
            Any positional arguments for ``method``.
        kwargs : dict
            Any keyword arguments for ``method``.

        

## BaseRepresentation._scale_operation {doc}
Scale all non-angular components, leaving angular ones unchanged.

        Parameters
        ----------
        op : `~operator` callable
            Operator to apply (e.g., `~operator.mul`, `~operator.neg`, etc.
        *args
            Any arguments required for the operator (typically, what is to
            be multiplied with, divided by).
        

## BaseRepresentation._scale_operation#try {lead}
try/except catches anything that cannot initialize the class, such
as operations that returned NotImplemented or a representation
instead of a quantity (as would happen for, e.g., rep * rep).

## BaseRepresentation._combine_operation {doc}
Combine two representation.

        By default, operate on the cartesian representations of both.

        Parameters
        ----------
        op : `~operator` callable
            Operator to apply (e.g., `~operator.add`, `~operator.sub`, etc.
        other : `~astropy.coordinates.BaseRepresentation` instance
            The other representation.
        reverse : bool
            Whether the operands should be reversed (e.g., as we got here via
            ``self.__rsub__`` because ``self`` is a subclass of ``other``).
        

## BaseRepresentation.shape#decorator:BaseRepresentationOrDifferential.shape.setter {lead}
We need to override this setter to support differentials

## BaseRepresentation.shape#call:BaseRepresentationOrDifferential.shape.fset {lead}
See: https://stackoverflow.com/questions/3336767/ for an example

## BaseRepresentation.shape#try {lead}
also try to perform shape-setting on any associated differentials

## BaseRepresentation.norm {doc}
Vector norm.

        The norm is the standard Frobenius norm, i.e., the square root of the
        sum of the squares of all components with non-angular units.

        Note that any associated differentials will be dropped during this
        operation.

        Returns
        -------
        norm : `astropy.units.Quantity`
            Vector norm, with the same shape as the representation.
        

## BaseRepresentation.mean {doc}
Vector mean.

        Averaging is done by converting the representation to cartesian, and
        taking the mean of the x, y, and z components. The result is converted
        back to the same representation as the input.

        Refer to `~numpy.mean` for full documentation of the arguments, noting
        that ``axis`` is the entry in the ``shape`` of the representation, and
        that the ``out`` argument cannot be used.

        Returns
        -------
        mean : representation
            Vector mean, in the same representation as that of the input.
        

## BaseRepresentation.sum {doc}
Vector sum.

        Adding is done by converting the representation to cartesian, and
        summing the x, y, and z components. The result is converted back to the
        same representation as the input.

        Refer to `~numpy.sum` for full documentation of the arguments, noting
        that ``axis`` is the entry in the ``shape`` of the representation, and
        that the ``out`` argument cannot be used.

        Returns
        -------
        sum : representation
            Vector sum, in the same representation as that of the input.
        

## BaseRepresentation.dot {doc}
Dot product of two representations.

        The calculation is done by converting both ``self`` and ``other``
        to `~astropy.coordinates.CartesianRepresentation`.

        Note that any associated differentials will be dropped during this
        operation.

        Parameters
        ----------
        other : `~astropy.coordinates.BaseRepresentation`
            The representation to take the dot product with.

        Returns
        -------
        dot_product : `~astropy.units.Quantity`
            The sum of the product of the x, y, and z components of the
            cartesian representations of ``self`` and ``other``.
        

## BaseRepresentation.cross {doc}
Vector cross product of two representations.

        The calculation is done by converting both ``self`` and ``other``
        to `~astropy.coordinates.CartesianRepresentation`, and converting the
        result back to the type of representation of ``self``.

        Parameters
        ----------
        other : representation
            The representation to take the cross product with.

        Returns
        -------
        cross_product : representation
            With vectors perpendicular to both ``self`` and ``other``, in the
            same type of representation as ``self``.
        

## CartesianRepresentation {doc}

    Representation of points in 3D cartesian coordinates.

    Parameters
    ----------
    x, y, z : `~astropy.units.Quantity` or array
        The x, y, and z coordinates of the point(s). If ``x``, ``y``, and ``z``
        have different shapes, they should be broadcastable. If not quantity,
        ``unit`` should be set.  If only ``x`` is given, it is assumed that it
        contains an array with the 3 coordinates stored along ``xyz_axis``.
    unit : `~astropy.units.Unit` or str
        If given, the coordinates will be converted to this unit (or taken to
        be in this unit if not given.
    xyz_axis : int, optional
        The axis along which the coordinates are stored when a single array is
        provided rather than distinct ``x``, ``y``, and ``z`` (default: 0).

    differentials : dict, `CartesianDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single
        `CartesianDifferential` instance, or a dictionary of
        `CartesianDifferential` s with keys set to a string representation of
        the SI unit with which the differential (derivative) is taken. For
        example, for a velocity differential on a positional representation, the
        key would be ``'s'`` for seconds, indicating that the derivative is a
        time derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## CartesianRepresentation.get_xyz {doc}
Return a vector array of the x, y, and z coordinates.

        Parameters
        ----------
        xyz_axis : int, optional
            The axis in the final array along which the x, y, z components
            should be stored (default: 0).

        Returns
        -------
        xyz : `~astropy.units.Quantity`
            With dimension 3 along ``xyz_axis``.
        

## CartesianRepresentation.transform#try {lead}
Avoid doing gratuitous np.array for things that look like arrays.

## CartesianRepresentation.transform#assign:oldxyz {lead~1}
TODO: since this is likely to be a widely used function in coordinate
transforms, it should be optimized (for example in Cython).

## CartesianRepresentation.transform#assign:oldxyz {lead~2}
Get xyz once since it's an expensive operation

## CartesianRepresentation.transform#if:self.isscalar and not matrix_shape[:-2] {lead}
Note that neither dot nor einsum handles Quantity properly, so we use
the arrays and put the unit back in the end.

## CartesianRepresentation.transform#if:self.isscalar and not matrix_shape[:-2]/assign:newxyz {lead}
a fast path for scalar coordinates.

## CartesianRepresentation.transform#if:self.isscalar and not matrix_shape[:-2]/else/if:np.__version__ == '1.14.0' {lead}
Matrix multiply all pmat items and coordinates, broadcasting the
remaining dimensions.

## CartesianRepresentation.transform#if:self.isscalar and not matrix_shape[:-2]/else/if:np.__version__ == '1.14.0'/assign:newxyz {lead}
there is a bug in numpy v1.14.0 (fixed in 1.14.1) that causes
this einsum call to break with the default of optimize=True
see https://github.com/astropy/astropy/issues/7051

## CartesianRepresentation.transform#if:self.differentials {lead}
Handle differentials attached to this representation

## CartesianRepresentation.transform#if:self.differentials/assign:new_diffs {lead}
TODO: speed this up going via d.d_xyz.

## CartesianRepresentation.mean {doc}
Vector mean.

        Returns a new CartesianRepresentation instance with the means of the
        x, y, and z components.

        Refer to `~numpy.mean` for full documentation of the arguments, noting
        that ``axis`` is the entry in the ``shape`` of the representation, and
        that the ``out`` argument cannot be used.
        

## CartesianRepresentation.sum {doc}
Vector sum.

        Returns a new CartesianRepresentation instance with the sums of the
        x, y, and z components.

        Refer to `~numpy.sum` for full documentation of the arguments, noting
        that ``axis`` is the entry in the ``shape`` of the representation, and
        that the ``out`` argument cannot be used.
        

## CartesianRepresentation.dot {doc}
Dot product of two representations.

        Note that any associated differentials will be dropped during this
        operation.

        Parameters
        ----------
        other : representation
            If not already cartesian, it is converted.

        Returns
        -------
        dot_product : `~astropy.units.Quantity`
            The sum of the product of the x, y, and z components of ``self``
            and ``other``.
        

## CartesianRepresentation.cross {doc}
Cross product of two representations.

        Parameters
        ----------
        other : representation
            If not already cartesian, it is converted.

        Returns
        -------
        cross_product : `~astropy.coordinates.CartesianRepresentation`
            With vectors perpendicular to both ``self`` and ``other``.
        

## UnitSphericalRepresentation {doc}

    Representation of points on a unit sphere.

    Parameters
    ----------
    lon, lat : `~astropy.units.Quantity` or str
        The longitude and latitude of the point(s), in angular units. The
        latitude should be between -90 and 90 degrees, and the longitude will
        be wrapped to an angle between 0 and 360 degrees. These can also be
        instances of `~astropy.coordinates.Angle`,
        `~astropy.coordinates.Longitude`, or `~astropy.coordinates.Latitude`.

    differentials : dict, `BaseDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single `BaseDifferential`
        instance (see `._compatible_differentials` for valid types), or a
        dictionary of of differential instances with keys set to a string
        representation of the SI unit with which the differential (derivative)
        is taken. For example, for a velocity differential on a positional
        representation, the key would be ``'s'`` for seconds, indicating that
        the derivative is a time derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## UnitSphericalRepresentation.lon#decorator:property {lead}
Could let the metaclass define these automatically, but good to have
a bit clearer docstrings.

## UnitSphericalRepresentation.lon {doc}

        The longitude of the point(s).
        

## UnitSphericalRepresentation.lat {doc}

        The latitude of the point(s).
        

## UnitSphericalRepresentation.to_cartesian {doc}

        Converts spherical polar coordinates to 3D rectangular cartesian
        coordinates.
        

## UnitSphericalRepresentation.from_cartesian {doc}

        Converts 3D rectangular cartesian coordinates to spherical polar
        coordinates.
        

## UnitSphericalRepresentation.represent_as#param:self {post}
Take a short cut if the other class is a spherical representation

## UnitSphericalRepresentation.represent_as#if:inspect.isclass(other_class) and not differential_class {lead}
TODO: this could be optimized to shortcut even if a differential_class
is passed in, using the ._re_represent_differentials() method

## UnitSphericalRepresentation.norm {doc}
Vector norm.

        The norm is the standard Frobenius norm, i.e., the square root of the
        sum of the squares of all components with non-angular units, which is
        always unity for vectors on the unit sphere.

        Returns
        -------
        norm : `~astropy.units.Quantity`
            Dimensionless ones, with the same shape as the representation.
        

## UnitSphericalRepresentation.mean {doc}
Vector mean.

        The representation is converted to cartesian, the means of the x, y,
        and z components are calculated, and the result is converted to a
        `~astropy.coordinates.SphericalRepresentation`.

        Refer to `~numpy.mean` for full documentation of the arguments, noting
        that ``axis`` is the entry in the ``shape`` of the representation, and
        that the ``out`` argument cannot be used.
        

## UnitSphericalRepresentation.sum {doc}
Vector sum.

        The representation is converted to cartesian, the sums of the x, y,
        and z components are calculated, and the result is converted to a
        `~astropy.coordinates.SphericalRepresentation`.

        Refer to `~numpy.sum` for full documentation of the arguments, noting
        that ``axis`` is the entry in the ``shape`` of the representation, and
        that the ``out`` argument cannot be used.
        

## UnitSphericalRepresentation.cross {doc}
Cross product of two representations.

        The calculation is done by converting both ``self`` and ``other``
        to `~astropy.coordinates.CartesianRepresentation`, and converting the
        result back to `~astropy.coordinates.SphericalRepresentation`.

        Parameters
        ----------
        other : representation
            The representation to take the cross product with.

        Returns
        -------
        cross_product : `~astropy.coordinates.SphericalRepresentation`
            With vectors perpendicular to both ``self`` and ``other``.
        

## RadialRepresentation {doc}

    Representation of the distance of points from the origin.

    Note that this is mostly intended as an internal helper representation.
    It can do little else but being used as a scale in multiplication.

    Parameters
    ----------
    distance : `~astropy.units.Quantity`
        The distance of the point(s) from the origin.

    differentials : dict, `BaseDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single `BaseDifferential`
        instance (see `._compatible_differentials` for valid types), or a
        dictionary of of differential instances with keys set to a string
        representation of the SI unit with which the differential (derivative)
        is taken. For example, for a velocity differential on a positional
        representation, the key would be ``'s'`` for seconds, indicating that
        the derivative is a time derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## RadialRepresentation.distance {doc}

        The distance from the origin to the point(s).
        

## RadialRepresentation.unit_vectors {doc}
Cartesian unit vectors are undefined for radial representation.

## RadialRepresentation.to_cartesian {doc}
Cannot convert radial representation to cartesian.

## RadialRepresentation.from_cartesian {doc}

        Converts 3D rectangular cartesian coordinates to radial coordinate.
        

## RadialRepresentation.norm {doc}
Vector norm.

        Just the distance itself.

        Returns
        -------
        norm : `~astropy.units.Quantity`
            Dimensionless ones, with the same shape as the representation.
        

## SphericalRepresentation {doc}

    Representation of points in 3D spherical coordinates.

    Parameters
    ----------
    lon, lat : `~astropy.units.Quantity`
        The longitude and latitude of the point(s), in angular units. The
        latitude should be between -90 and 90 degrees, and the longitude will
        be wrapped to an angle between 0 and 360 degrees. These can also be
        instances of `~astropy.coordinates.Angle`,
        `~astropy.coordinates.Longitude`, or `~astropy.coordinates.Latitude`.

    distance : `~astropy.units.Quantity`
        The distance to the point(s). If the distance is a length, it is
        passed to the :class:`~astropy.coordinates.Distance` class, otherwise
        it is passed to the :class:`~astropy.units.Quantity` class.

    differentials : dict, `BaseDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single `BaseDifferential`
        instance (see `._compatible_differentials` for valid types), or a
        dictionary of of differential instances with keys set to a string
        representation of the SI unit with which the differential (derivative)
        is taken. For example, for a velocity differential on a positional
        representation, the key would be ``'s'`` for seconds, indicating that
        the derivative is a time derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## SphericalRepresentation.lon {doc}

        The longitude of the point(s).
        

## SphericalRepresentation.lat {doc}

        The latitude of the point(s).
        

## SphericalRepresentation.distance {doc}

        The distance from the origin to the point(s).
        

## SphericalRepresentation.represent_as#param:self {post}
Take a short cut if the other class is a spherical representation

## SphericalRepresentation.represent_as#if:inspect.isclass(other_class) and not differential_class {lead}
TODO: this could be optimized to shortcut even if a differential_class
is passed in, using the ._re_represent_differentials() method

## SphericalRepresentation.to_cartesian {doc}

        Converts spherical polar coordinates to 3D rectangular cartesian
        coordinates.
        

## SphericalRepresentation.to_cartesian#if:isinstance(self.distance, Distance) {lead}
We need to convert Distance to Quantity to allow negative values.

## SphericalRepresentation.from_cartesian {doc}

        Converts 3D rectangular cartesian coordinates to spherical polar
        coordinates.
        

## SphericalRepresentation.norm {doc}
Vector norm.

        The norm is the standard Frobenius norm, i.e., the square root of the
        sum of the squares of all components with non-angular units.  For
        spherical coordinates, this is just the absolute value of the distance.

        Returns
        -------
        norm : `astropy.units.Quantity`
            Vector norm, with the same shape as the representation.
        

## PhysicsSphericalRepresentation {doc}

    Representation of points in 3D spherical coordinates (using the physics
    convention of using ``phi`` and ``theta`` for azimuth and inclination
    from the pole).

    Parameters
    ----------
    phi, theta : `~astropy.units.Quantity` or str
        The azimuth and inclination of the point(s), in angular units. The
        inclination should be between 0 and 180 degrees, and the azimuth will
        be wrapped to an angle between 0 and 360 degrees. These can also be
        instances of `~astropy.coordinates.Angle`.  If ``copy`` is False, `phi`
        will be changed inplace if it is not between 0 and 360 degrees.

    r : `~astropy.units.Quantity`
        The distance to the point(s). If the distance is a length, it is
        passed to the :class:`~astropy.coordinates.Distance` class, otherwise
        it is passed to the :class:`~astropy.units.Quantity` class.

    differentials : dict, `PhysicsSphericalDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single
        `PhysicsSphericalDifferential` instance, or a dictionary of of
        differential instances with keys set to a string representation of the
        SI unit with which the differential (derivative) is taken. For example,
        for a velocity differential on a positional representation, the key
        would be ``'s'`` for seconds, indicating that the derivative is a time
        derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## PhysicsSphericalRepresentation.__init__#if:copy {lead}
Wrap/validate phi/theta

## PhysicsSphericalRepresentation.__init__#if:copy/else/call:self._phi.wrap_at {lead}
necessary because the above version of `wrap_at` has to be a copy

## PhysicsSphericalRepresentation.phi {doc}

        The azimuth of the point(s).
        

## PhysicsSphericalRepresentation.theta {doc}

        The elevation of the point(s).
        

## PhysicsSphericalRepresentation.r {doc}

        The distance from the origin to the point(s).
        

## PhysicsSphericalRepresentation.represent_as#param:self {post}
Take a short cut if the other class is a spherical representation

## PhysicsSphericalRepresentation.represent_as#if:inspect.isclass(other_class) and not differential_class {lead}
TODO: this could be optimized to shortcut even if a differential_class
is passed in, using the ._re_represent_differentials() method

## PhysicsSphericalRepresentation.to_cartesian {doc}

        Converts spherical polar coordinates to 3D rectangular cartesian
        coordinates.
        

## PhysicsSphericalRepresentation.to_cartesian#if:isinstance(self.r, Distance) {lead}
We need to convert Distance to Quantity to allow negative values.

## PhysicsSphericalRepresentation.from_cartesian {doc}

        Converts 3D rectangular cartesian coordinates to spherical polar
        coordinates.
        

## PhysicsSphericalRepresentation.norm {doc}
Vector norm.

        The norm is the standard Frobenius norm, i.e., the square root of the
        sum of the squares of all components with non-angular units.  For
        spherical coordinates, this is just the absolute value of the radius.

        Returns
        -------
        norm : `astropy.units.Quantity`
            Vector norm, with the same shape as the representation.
        

## CylindricalRepresentation {doc}

    Representation of points in 3D cylindrical coordinates.

    Parameters
    ----------
    rho : `~astropy.units.Quantity`
        The distance from the z axis to the point(s).

    phi : `~astropy.units.Quantity` or str
        The azimuth of the point(s), in angular units, which will be wrapped
        to an angle between 0 and 360 degrees. This can also be instances of
        `~astropy.coordinates.Angle`,

    z : `~astropy.units.Quantity`
        The z coordinate(s) of the point(s)

    differentials : dict, `CylindricalDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single
        `CylindricalDifferential` instance, or a dictionary of of differential
        instances with keys set to a string representation of the SI unit with
        which the differential (derivative) is taken. For example, for a
        velocity differential on a positional representation, the key would be
        ``'s'`` for seconds, indicating that the derivative is a time
        derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## CylindricalRepresentation.rho {doc}

        The distance of the point(s) from the z-axis.
        

## CylindricalRepresentation.phi {doc}

        The azimuth of the point(s).
        

## CylindricalRepresentation.z {doc}

        The height of the point(s).
        

## CylindricalRepresentation.from_cartesian {doc}

        Converts 3D rectangular cartesian coordinates to cylindrical polar
        coordinates.
        

## CylindricalRepresentation.to_cartesian {doc}

        Converts cylindrical polar coordinates to 3D rectangular cartesian
        coordinates.
        

## MetaBaseDifferential {doc}
Set default ``attr_classes`` and component getters on a Differential.

    For these, the components are those of the base representation prefixed
    by 'd_', and the class is `~astropy.units.Quantity`.
    

## MetaBaseDifferential.__init__#if:cls.__name__ in ('BaseDifferential', 'BaseSphericalDifferential', 'BaseSphericalCosLatDifferential') {lead}
Don't do anything for base helper classes.

## MetaBaseDifferential.__init__#if:not hasattr(cls, 'attr_classes') {lead}
If not defined explicitly, create attr_classes.

## MetaBaseDifferential.__init__#if:'recommended_units' in dct/call:dct.setdefault {lead}
Ensure we don't override the property that warns about the
deprecation, but that the value remains the same.

## MetaBaseDifferential.__init__#for:component in cls.attr_classes {lead}
If not defined explicitly, create properties for the components.

## BaseDifferential {doc}
A base class representing differentials of representations.

    These represent differences or derivatives along each component.
    E.g., for physics spherical coordinates, these would be
    :math:`\delta r, \delta \theta, \delta \phi`.

    Parameters
    ----------
    d_comp1, d_comp2, d_comp3 : `~astropy.units.Quantity` or subclass
        The components of the 3D differentials.  The names are the keys and the
        subclasses the values of the ``attr_classes`` attribute.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.

    Notes
    -----
    All differential representation classes should subclass this base class,
    and define an ``base_representation`` attribute with the class of the
    regular `~astropy.coordinates.BaseRepresentation` for which differential
    coordinates are provided. This will set up a default ``attr_classes``
    instance with names equal to the base component names prefixed by ``d_``,
    and all classes set to `~astropy.units.Quantity`, plus properties to access
    those, and a default ``__init__`` for initialization.
    

## BaseDifferential._get_deriv_key {doc}
Given a base (representation instance), determine the unit of the
        derivative by removing the representation unit from the component units
        of this differential.
        

## BaseDifferential._get_deriv_key#call:self._check_base {lead}
This check is just a last resort so we don't return a strange unit key
from accidentally passing in the wrong base.

## BaseDifferential._get_deriv_key#for:name in base.components/if:d_comp is not None/return {lead}
Get the si unit without a scale by going via Quantity;
`.si` causes the scale to be included in the value.

## BaseDifferential._get_base_vectors {doc}
Get unit vectors and scale factors from base.

        Parameters
        ----------
        base : instance of ``self.base_representation``
            The points for which the unit vectors and scale factors should be
            retrieved.

        Returns
        -------
        unit_vectors : dict of `CartesianRepresentation`
            In the directions of the coordinates of base.
        scale_factors : dict of `~astropy.units.Quantity`
            Scale factors for each of the coordinates

        Raises
        ------
        TypeError : if the base is not of the correct type
        

## BaseDifferential.to_cartesian {doc}
Convert the differential to 3D rectangular cartesian coordinates.

        Parameters
        ----------
        base : instance of ``self.base_representation``
             The points for which the differentials are to be converted: each of
             the components is multiplied by its unit vectors and scale factors.

        Returns
        -------
        This object as a `CartesianDifferential`
        

## BaseDifferential.from_cartesian {doc}
Convert the differential from 3D rectangular cartesian coordinates to
        the desired class.

        Parameters
        ----------
        other :
            The object to convert into this differential.
        base : instance of ``self.base_representation``
             The points for which the differentials are to be converted: each of
             the components is multiplied by its unit vectors and scale factors.

        Returns
        -------
        A new differential object that is this class' type.
        

## BaseDifferential.represent_as {doc}
Convert coordinates to another representation.

        If the instance is of the requested class, it is returned unmodified.
        By default, conversion is done via cartesian coordinates.

        Parameters
        ----------
        other_class : `~astropy.coordinates.BaseRepresentation` subclass
            The type of representation to turn the coordinates into.
        base : instance of ``self.base_representation``, optional
            Base relative to which the differentials are defined.  If the other
            class is a differential representation, the base will be converted
            to its ``base_representation``.
        

## BaseDifferential.represent_as#assign:self_cartesian {lead}
The default is to convert via cartesian coordinates.

## BaseDifferential.from_representation {doc}
Create a new instance of this representation from another one.

        Parameters
        ----------
        representation : `~astropy.coordinates.BaseRepresentation` instance
            The presentation that should be converted to this class.
        base : instance of ``cls.base_representation``
            The base relative to which the differentials will be defined. If
            the representation is a differential itself, the base will be
            converted to its ``base_representation`` to help convert it.
        

## BaseDifferential._scale_operation {doc}
Scale all components.

        Parameters
        ----------
        op : `~operator` callable
            Operator to apply (e.g., `~operator.mul`, `~operator.neg`, etc.
        *args
            Any arguments required for the operator (typically, what is to
            be multiplied with, divided by).
        

## BaseDifferential._combine_operation {doc}
Combine two differentials, or a differential with a representation.

        If ``other`` is of the same differential type as ``self``, the
        components will simply be combined.  If ``other`` is a representation,
        it will be used as a base for which to evaluate the differential,
        and the result is a new representation.

        Parameters
        ----------
        op : `~operator` callable
            Operator to apply (e.g., `~operator.add`, `~operator.sub`, etc.
        other : `~astropy.coordinates.BaseRepresentation` instance
            The other differential or representation.
        reverse : bool
            Whether the operands should be reversed (e.g., as we got here via
            ``self.__rsub__`` because ``self`` is a subclass of ``other``).
        

## BaseDifferential.__sub__#if:isinstance(other, BaseRepresentation) {lead}
avoid "differential - representation".

## BaseDifferential.norm {doc}
Vector norm.

        The norm is the standard Frobenius norm, i.e., the square root of the
        sum of the squares of all components with non-angular units.

        Parameters
        ----------
        base : instance of ``self.base_representation``
            Base relative to which the differentials are defined. This is
            required to calculate the physical size of the differential for
            all but cartesian differentials.

        Returns
        -------
        norm : `astropy.units.Quantity`
            Vector norm, with the same shape as the representation.
        

## CartesianDifferential {doc}
Differentials in of points in 3D cartesian coordinates.

    Parameters
    ----------
    d_x, d_y, d_z : `~astropy.units.Quantity` or array
        The x, y, and z coordinates of the differentials. If ``d_x``, ``d_y``,
        and ``d_z`` have different shapes, they should be broadcastable. If not
        quantities, ``unit`` should be set.  If only ``d_x`` is given, it is
        assumed that it contains an array with the 3 coordinates stored along
        ``xyz_axis``.
    unit : `~astropy.units.Unit` or str
        If given, the differentials will be converted to this unit (or taken to
        be in this unit if not given.
    xyz_axis : int, optional
        The axis along which the coordinates are stored when a single array is
        provided instead of distinct ``d_x``, ``d_y``, and ``d_z`` (default: 0).
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## CartesianDifferential.get_d_xyz {doc}
Return a vector array of the x, y, and z coordinates.

        Parameters
        ----------
        xyz_axis : int, optional
            The axis in the final array along which the x, y, z components
            should be stored (default: 0).

        Returns
        -------
        xyz : `~astropy.units.Quantity`
            With dimension 3 along ``xyz_axis``.
        

## BaseSphericalDifferential._d_lon_coslat {doc}
Convert longitude differential d_lon to d_lon_coslat.

        Parameters
        ----------
        base : instance of ``cls.base_representation``
            The base from which the latitude will be taken.
        

## BaseSphericalDifferential._get_d_lon {doc}
Convert longitude differential d_lon_coslat to d_lon.

        Parameters
        ----------
        d_lon_coslat : `~astropy.units.Quantity`
            Longitude differential that includes ``cos(lat)``.
        base : instance of ``cls.base_representation``
            The base from which the latitude will be taken.
        

## BaseSphericalDifferential._combine_operation {doc}
Combine two differentials, or a differential with a representation.

        If ``other`` is of the same differential type as ``self``, the
        components will simply be combined.  If both are different parts of
        a `~astropy.coordinates.SphericalDifferential` (e.g., a
        `~astropy.coordinates.UnitSphericalDifferential` and a
        `~astropy.coordinates.RadialDifferential`), they will combined
        appropriately.

        If ``other`` is a representation, it will be used as a base for which
        to evaluate the differential, and the result is a new representation.

        Parameters
        ----------
        op : `~operator` callable
            Operator to apply (e.g., `~operator.add`, `~operator.sub`, etc.
        other : `~astropy.coordinates.BaseRepresentation` instance
            The other differential or representation.
        reverse : bool
            Whether the operands should be reversed (e.g., as we got here via
            ``self.__rsub__`` because ``self`` is a subclass of ``other``).
        

## UnitSphericalDifferential {doc}
Differential(s) of points on a unit sphere.

    Parameters
    ----------
    d_lon, d_lat : `~astropy.units.Quantity`
        The longitude and latitude of the differentials.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## UnitSphericalDifferential.represent_as#if:issubclass(other_class, UnitSphericalCosLatDifferential) {lead}
Only have enough information to represent other unit-spherical.

## UnitSphericalDifferential.from_representation#if:isinstance(representation, SphericalDifferential) {lead}
All spherical differentials can be done without going to Cartesian,
though CosLat needs base for the latitude.

## SphericalDifferential {doc}
Differential(s) of points in 3D spherical coordinates.

    Parameters
    ----------
    d_lon, d_lat : `~astropy.units.Quantity`
        The differential longitude and latitude.
    d_distance : `~astropy.units.Quantity`
        The differential distance.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## SphericalDifferential.represent_as#if:issubclass(other_class, UnitSphericalDifferential) {lead}
All spherical differentials can be done without going to Cartesian,
though CosLat needs base for the latitude.

## SphericalDifferential.from_representation#if:isinstance(representation, SphericalCosLatDifferential) {lead}
Other spherical differentials can be done without going to Cartesian,
though CosLat needs base for the latitude.

## BaseSphericalCosLatDifferential {doc}
Differtials from points on a spherical base representation.

    With cos(lat) assumed to be included in the longitude differential.
    

## BaseSphericalCosLatDifferential._get_base_vectors {doc}
Get unit vectors and scale factors from (unit)spherical base.

        Parameters
        ----------
        base : instance of ``self.base_representation``
            The points for which the unit vectors and scale factors should be
            retrieved.

        Returns
        -------
        unit_vectors : dict of `CartesianRepresentation`
            In the directions of the coordinates of base.
        scale_factors : dict of `~astropy.units.Quantity`
            Scale factors for each of the coordinates.  The scale factor for
            longitude does not include the cos(lat) factor.

        Raises
        ------
        TypeError : if the base is not of the correct type
        

## BaseSphericalCosLatDifferential._d_lon {doc}
Convert longitude differential with cos(lat) to one without.

        Parameters
        ----------
        base : instance of ``cls.base_representation``
            The base from which the latitude will be taken.
        

## BaseSphericalCosLatDifferential._get_d_lon_coslat {doc}
Convert longitude differential d_lon to d_lon_coslat.

        Parameters
        ----------
        d_lon : `~astropy.units.Quantity`
            Value of the longitude differential without ``cos(lat)``.
        base : instance of ``cls.base_representation``
            The base from which the latitude will be taken.
        

## BaseSphericalCosLatDifferential._combine_operation {doc}
Combine two differentials, or a differential with a representation.

        If ``other`` is of the same differential type as ``self``, the
        components will simply be combined.  If both are different parts of
        a `~astropy.coordinates.SphericalDifferential` (e.g., a
        `~astropy.coordinates.UnitSphericalDifferential` and a
        `~astropy.coordinates.RadialDifferential`), they will combined
        appropriately.

        If ``other`` is a representation, it will be used as a base for which
        to evaluate the differential, and the result is a new representation.

        Parameters
        ----------
        op : `~operator` callable
            Operator to apply (e.g., `~operator.add`, `~operator.sub`, etc.
        other : `~astropy.coordinates.BaseRepresentation` instance
            The other differential or representation.
        reverse : bool
            Whether the operands should be reversed (e.g., as we got here via
            ``self.__rsub__`` because ``self`` is a subclass of ``other``).
        

## UnitSphericalCosLatDifferential {doc}
Differential(s) of points on a unit sphere.

    Parameters
    ----------
    d_lon_coslat, d_lat : `~astropy.units.Quantity`
        The longitude and latitude of the differentials.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## UnitSphericalCosLatDifferential.represent_as#if:issubclass(other_class, UnitSphericalDifferential) {lead}
Only have enough information to represent other unit-spherical.

## UnitSphericalCosLatDifferential.from_representation#if:isinstance(representation, SphericalCosLatDifferential) {lead}
All spherical differentials can be done without going to Cartesian,
though w/o CosLat needs base for the latitude.

## SphericalCosLatDifferential {doc}
Differential(s) of points in 3D spherical coordinates.

    Parameters
    ----------
    d_lon_coslat, d_lat : `~astropy.units.Quantity`
        The differential longitude (with cos(lat) included) and latitude.
    d_distance : `~astropy.units.Quantity`
        The differential distance.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## SphericalCosLatDifferential.represent_as#if:issubclass(other_class, UnitSphericalCosLatDifferential) {lead}
All spherical differentials can be done without going to Cartesian,
though some need base for the latitude to remove cos(lat).

## SphericalCosLatDifferential.from_representation#if:isinstance(representation, SphericalDifferential) {lead}
Other spherical differentials can be done without going to Cartesian,
though we need base for the latitude to remove coslat.

## RadialDifferential {doc}
Differential(s) of radial distances.

    Parameters
    ----------
    d_distance : `~astropy.units.Quantity`
        The differential distance.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## PhysicsSphericalDifferential {doc}
Differential(s) of 3D spherical coordinates using physics convention.

    Parameters
    ----------
    d_phi, d_theta : `~astropy.units.Quantity`
        The differential azimuth and inclination.
    d_r : `~astropy.units.Quantity`
        The differential radial distance.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    

## PhysicsSphericalDifferential.represent_as#if:issubclass(other_class, SphericalDifferential) {lead}
All spherical differentials can be done without going to Cartesian,
though CosLat needs base for the latitude. For those, explicitly
do the equivalent of self._d_lon_coslat in SphericalDifferential.

## PhysicsSphericalDifferential.from_representation#if:isinstance(representation, SphericalDifferential) {lead}
Other spherical differentials can be done without going to Cartesian,
though we need base for the latitude to remove coslat. For that case,
do the equivalent of cls._d_lon in SphericalDifferential.

## CylindricalDifferential {doc}
Differential(s) of points in cylindrical coordinates.

    Parameters
    ----------
    d_rho : `~astropy.units.Quantity`
        The differential cylindrical radius.
    d_phi : `~astropy.units.Quantity`
        The differential azimuth.
    d_z : `~astropy.units.Quantity`
        The differential height.
    copy : bool, optional
        If `True` (default), arrays will be copied rather than referenced.
    
