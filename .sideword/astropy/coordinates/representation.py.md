---
style: numpy
---

## <module> {doc}

In this module, we define the coordinate representation classes, which are
used to represent low-level cartesian, spherical, cylindrical, and other
coordinates.


## REPRESENTATION_CLASSES {lead}
Module-level dict mapping representation string alias names to classes.
This is populated by __init_subclass__ when called by Representation or
Differential classes so that they are all registered automatically.

## DUPLICATE_REPRESENTATIONS {lead}
set for tracking duplicates

## _REPRDIFF_HASH {lead}
a hash for the content of the above two dicts, cached for speed.

## _fqn_class {doc}
Get the fully qualified name of a class.

## get_reprdiff_cls_hash {doc}

    Returns a hash value that should be invariable if the
    `REPRESENTATION_CLASSES` and `DIFFERENTIAL_CLASSES` dictionaries have not
    changed.
    

## BaseRepresentationOrDifferentialInfo {doc}

    Container for meta information like name, description, format.  This is
    required when the object is used as a mixin column within a table, but can
    be used as a general way to store meta information.
    

## BaseRepresentationOrDifferentialInfo.attrs_from_parent#item:"unit" {trail}
Indicates unit is read-only

## BaseRepresentationOrDifferentialInfo.default_format#assign:components {lead}
Create numpy dtype so that numpy formatting will work.

## BaseRepresentationOrDifferentialInfo.new_like {doc}

        Return a new instance like ``reps`` with ``length`` rows.

        This is intended for creating an empty column object whose elements can
        be set in-place for table operations like join or vstack.

        Parameters
        ----------
        reps : list
            List of input representations or differentials.
        length : int
            Length of the output column object
        metadata_conflicts : str ('warn'|'error'|'silent')
            How to handle metadata conflicts
        name : str
            Output column name

        Returns
        -------
        col : `~astropy.coordinates.BaseRepresentation` or `~astropy.coordinates.BaseDifferential` subclass instance
            Empty instance of this class consistent with ``cols``

        

## BaseRepresentationOrDifferentialInfo.new_like#assign:attrs {lead}
Get merged info attributes like shape, dtype, format, description, etc.

## BaseRepresentationOrDifferentialInfo.new_like#assign:indexes {lead}
Make a new representation or differential with the desired length
using the _apply / __getitem__ machinery to effectively return
rep0[[0, 0, ..., 0, 0]]. This will have the right shape, and
include possible differentials.

## BaseRepresentationOrDifferentialInfo.new_like#for:rep in reps[1:] {lead}
Use __setitem__ machinery to check whether all representations
can represent themselves as this one without loss of information.

## BaseRepresentationOrDifferentialInfo.new_like#for:attr in ("name", "meta", "description") {lead}
Set (merged) info attributes.

## BaseRepresentationOrDifferential {doc}
3D coordinate representations and differentials.

    Parameters
    ----------
    comp1, comp2, comp3 : `~astropy.units.Quantity` or subclass
        The components of the 3D point or differential.  The names are the
        keys and the subclasses the values of the ``attr_classes`` attribute.
    copy : bool, optional
        If `True` (default), arrays will be copied; if `False`, they will be
        broadcast together but not use new memory.
    

## BaseRepresentationOrDifferential.__array_priority__ {lead}
Ensure multiplication/division with ndarray or Quantity doesn't lead to
object arrays.

## BaseRepresentationOrDifferential.__init__#assign:args {lead}
make argument a list, so we can pop them off.

## BaseRepresentationOrDifferential.__init__#assign:attrs~1 {lead}
Pass attributes through the required initializing classes.

## BaseRepresentationOrDifferential.__init__#assign:attrs~2 {lead}
The output of np.broadcast_arrays() has limitations on writeability, so we perform
additional handling to enable writeability in most situations.  This is primarily
relevant for allowing the changing of the wrap angle of longitude components.

If the shape has changed for a given component, broadcasting is needed:
    If copy=True, we make a copy of the broadcasted array to ensure writeability.
        Note that array had already been copied prior to the broadcasting.
        TODO: Find a way to avoid the double copy.
    If copy=False, we use the broadcasted array, and writeability may still be
        limited.
If the shape has not changed for a given component, we can proceed with using the
    non-broadcasted array, which avoids writeability issues from np.broadcast_arrays().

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
        other : `~astropy.coordinates.CartesianRepresentation`
            The representation to turn into this class

        Returns
        -------
        representation : `~astropy.coordinates.BaseRepresentation` subclass instance
            A new representation of this class's type.
        

## BaseRepresentationOrDifferential.from_cartesian#raise:NotImplementedError {lead}
Note: the above docstring gets overridden for differentials.

## BaseRepresentationOrDifferential.to_cartesian#raise:NotImplementedError {lead}
Note: the above docstring gets overridden for differentials.

## BaseRepresentationOrDifferential.components {doc}
A tuple with the in-order names of the coordinate components.

## BaseRepresentationOrDifferential.__eq__ {doc}
Equality operator.

        This implements strict equality and requires that the representation
        classes are identical and that the representation data are exactly equal.
        

## BaseRepresentationOrDifferential._apply {doc}
Create a new representation or differential with ``method`` applied
        to the component data.

        In typical usage, the method is any of the shape-changing methods for
        `~numpy.ndarray` (``reshape``, ``swapaxes``, etc.), as well as those
        picking particular elements (``__getitem__``, ``take``, etc.), which
        are all defined in `~astropy.utils.shapes.ShapedLikeNDArray`. It will be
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
        *args : tuple
            Any positional arguments for ``method``.
        **kwargs : dict
            Any keyword arguments for ``method``.
        

## BaseRepresentationOrDifferential._apply#if:"info" in self.__dict__ {lead}
Copy other 'info' attr only if it has actually been defined.
See PR #3898 for further explanation and justification, along
with Quantity.__array_finalize__

## BaseRepresentationOrDifferential.shape~1 {doc}
The shape of the instance and underlying arrays.

        Like `~numpy.ndarray.shape`, can be set to a new shape by assigning a
        tuple.  Note that if different instances share some but not all
        underlying data, setting the shape of one instance can make the other
        instance unusable.  Hence, it is strongly recommended to get new,
        reshaped instances with the ``reshape`` method.

        Raises
        ------
        ValueError
            If the new shape has the wrong total number of elements.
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

## BaseRepresentation {doc}
Base for representing a point in a 3D coordinate system.

    Parameters
    ----------
    comp1, comp2, comp3 : `~astropy.units.Quantity` or subclass
        The components of the 3D points.  The names are the keys and the
        subclasses the values of the ``attr_classes`` attribute.
    differentials : dict, `~astropy.coordinates.BaseDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single `~astropy.coordinates.BaseDifferential`
        subclass instance, or a dictionary with keys set to a string
        representation of the SI unit with which the differential (derivative)
        is taken. For example, for a velocity differential on a positional
        representation, the key would be ``'s'`` for seconds, indicating that
        the derivative is a time derivative.
    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.

    Notes
    -----
    All representation classes should subclass this base representation class,
    and define an ``attr_classes`` attribute, a `dict`
    which maps component names to the class that creates them. They must also
    define a ``to_cartesian`` method and a ``from_cartesian`` class method. By
    default, transformations are done via the cartesian system, but classes
    that want to define a smarter transformation path can overload the
    ``represent_as`` method. If one wants to use an associated differential
    class, one should also define ``unit_vectors`` and ``scale_factors``
    methods (see those methods for details).
    

## BaseRepresentation.__init_subclass__#if:cls.__name__ == "BaseRepresentation" {lead}
Register representation name (except for BaseRepresentation)

## BaseRepresentation.__init_subclass__#if:repr_name in REPRESENTATION_CLASSES {lead}
first time a duplicate is added
remove first entry and add both using their qualnames

## BaseRepresentation.__init_subclass__#if:repr_name in REPRESENTATION_CLASSES/elif:repr_name in DUPLICATE_REPRESENTATIONS {lead}
further definitions with the same name, just add qualname

## BaseRepresentation.__init_subclass__#for:component in cls.attr_classes {lead}
define getters for any component that does not yet have one.

## BaseRepresentation.__init__#call:super().__init__ {lead}
Handle any differentials passed in.

## BaseRepresentation._validate_differentials {doc}

        Validate that the provided differentials are appropriate for this
        representation and recast/reshape as necessary and then return.

        Note that this does *not* set the differentials on
        ``self._differentials``, but rather leaves that for the caller.
        

## BaseRepresentation._validate_differentials#if:differentials is None {lead}
Now handle the actual validation of any specified differential classes

## BaseRepresentation._validate_differentials#if:differentials is None/elif:isinstance(differentials, BaseDifferential)/if:isinstance(differentials, RadialDifferential) and isinstance( self, UnitSphericalRepresentation ) {lead}
We can't handle auto-determining the key for this combo

## BaseRepresentation._validate_differentials#for:key in differentials/if:isinstance(diff, RadialDifferential) and isinstance( self, UnitSphericalRepresentation )/pass {lead}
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
        unit_vectors : dict of `~astropy.coordinates.CartesianRepresentation`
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
        By default, conversion is done via Cartesian coordinates.
        Also note that orientation information at the origin is *not* preserved by
        conversions through Cartesian coordinates. See the docstring for
        :meth:`~astropy.coordinates.BaseRepresentationOrDifferential.to_cartesian`
        for an example.

        Parameters
        ----------
        other_class : `~astropy.coordinates.BaseRepresentation` subclass
            The type of representation to turn the coordinates into.
        differential_class : dict of `~astropy.coordinates.BaseDifferential`, optional
            Classes in which the differentials should be represented.
            Can be a single class if only a single differential is attached,
            otherwise it should be a `dict` keyed by the same keys as the
            differentials.
        

## BaseRepresentation.represent_as#if:other_class is self.__class__ and not differential_class/else/if:other_class is not self.__class__/assign:new_rep {lead}
The default is to convert via cartesian coordinates

## BaseRepresentation.transform {doc}
Transform coordinates using a 3x3 matrix in a Cartesian basis.

        This returns a new representation and does not modify the original one.
        Any differentials attached to this representation will also be
        transformed.

        Parameters
        ----------
        matrix : (3,3) array-like
            A 3x3 (or stack thereof) matrix, such as a rotation matrix.

        

## BaseRepresentation.transform#assign:difs_cls~1 {lead}
route transformation through Cartesian

## BaseRepresentation.transform#assign:difs_cls~2 {lead}
move back to original representation

## BaseRepresentation.with_differentials {doc}

        Create a new representation with the same positions as this
        representation, but with these new differentials.

        Differential keys that already exist in this object's differential dict
        are overwritten.

        Parameters
        ----------
        differentials : sequence of `~astropy.coordinates.BaseDifferential` subclass instance
            The differentials for the new representation to have.

        Returns
        -------
        `~astropy.coordinates.BaseRepresentation` subclass instance
            A copy of this representation, but with the ``differentials`` as
            its differentials.
        

## BaseRepresentation.with_differentials#assign:new_rep {lead}
We shallow copy the differentials dictionary so we don't update the
current object's dictionary when adding new keys

## BaseRepresentation.without_differentials {doc}
Return a copy of the representation without attached differentials.

        Returns
        -------
        `~astropy.coordinates.BaseRepresentation` subclass instance
            A shallow copy of this representation, without any differentials.
            If no differentials were present, no copy is made.
        

## BaseRepresentation.from_representation {doc}
Create a new instance of this representation from another one.

        Parameters
        ----------
        representation : `~astropy.coordinates.BaseRepresentation` instance
            The presentation that should be converted to this class.
        

## BaseRepresentation.__eq__ {doc}
Equality operator for BaseRepresentation.

        This implements strict equality and requires that the representation
        classes are identical, the differentials are identical, and that the
        representation data are exactly equal.
        

## BaseRepresentation.__eq__#assign:out {lead}
BaseRepresentationOrDifferental (checks classes and compares components)

## BaseRepresentation.__eq__#if:self._differentials.keys() != value._differentials.keys() {lead}
super() checks that the class is identical so can this even happen?
(same class, different differentials ?)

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
        *args : tuple
            Any positional arguments for ``method``.
        **kwargs : dict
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
        other : `~astropy.coordinates.BaseRepresentation` subclass instance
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
        mean : `~astropy.coordinates.BaseRepresentation` subclass instance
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
        sum : `~astropy.coordinates.BaseRepresentation` subclass instance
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
        other : `~astropy.coordinates.BaseRepresentation` subclass instance
            The representation to take the cross product with.

        Returns
        -------
        cross_product : `~astropy.coordinates.BaseRepresentation` subclass instance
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
    unit : unit-like
        If given, the coordinates will be converted to this unit (or taken to
        be in this unit if not given.
    xyz_axis : int, optional
        The axis along which the coordinates are stored when a single array is
        provided rather than distinct ``x``, ``y``, and ``z`` (default: 0).

    differentials : dict, `~astropy.coordinates.CartesianDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single
        `~astropy.coordinates.CartesianDifferential` instance, or a dictionary of
        `~astropy.coordinates.CartesianDifferential` s with keys set to a string representation of
        the SI unit with which the differential (derivative) is taken. For
        example, for a velocity differential on a positional representation, the
        key would be ``'s'`` for seconds, indicating that the derivative is a
        time derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

## CartesianRepresentation.__init__#if:y is None and z is None/if:isinstance(x, np.ndarray) and x.dtype.kind not in "OV"/assign:x {lead}
Short-cut for 3-D array input.

## CartesianRepresentation.__init__#if:y is None and z is None/if:isinstance(x, np.ndarray) and x.dtype.kind not in "OV"/assign:self._xyz {lead}
Keep a link to the array with all three coordinates
so that we can return it quickly if needed in get_xyz.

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
            With dimension 3 along ``xyz_axis``.  Note that, if possible,
            this will be a view.
        

## CartesianRepresentation.get_xyz#return {lead}
Create combined array.  TO DO: keep it in _xyz for repeated use?
But then in-place changes have to cancel it. Likely best to
also update components.

## CartesianRepresentation.transform#assign:p {lead}
erfa rxp: Multiply a p-vector by an r-matrix.

## CartesianRepresentation.transform#assign:rep {lead}
transformed representation

## CartesianRepresentation.transform#assign:new_diffs {lead}
Handle differentials attached to this representation

## CartesianRepresentation.norm {doc}
Vector norm.

        The norm is the standard Frobenius norm, i.e., the square root of the
        sum of the squares of all components with non-angular units.

        Note that any associated differentials will be dropped during this
        operation.

        Returns
        -------
        norm : `astropy.units.Quantity`
            Vector norm, with the same shape as the representation.
        

## CartesianRepresentation.norm#return {lead}
erfa pm: Modulus of p-vector.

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
        other : `~astropy.coordinates.BaseRepresentation` subclass instance
            If not already cartesian, it is converted.

        Returns
        -------
        dot_product : `~astropy.units.Quantity`
            The sum of the product of the x, y, and z components of ``self``
            and ``other``.
        

## CartesianRepresentation.dot#return {lead}
erfa pdp: p-vector inner (=scalar=dot) product.

## CartesianRepresentation.cross {doc}
Cross product of two representations.

        Parameters
        ----------
        other : `~astropy.coordinates.BaseRepresentation` subclass instance
            If not already cartesian, it is converted.

        Returns
        -------
        cross_product : `~astropy.coordinates.CartesianRepresentation`
            With vectors perpendicular to both ``self`` and ``other``.
        

## CartesianRepresentation.cross#assign:sxo {lead}
erfa pxp: p-vector outer (=vector=cross) product.

## UnitSphericalRepresentation {doc}

    Representation of points on a unit sphere.

    Parameters
    ----------
    lon, lat : `~astropy.units.Quantity` ['angle'] or str
        The longitude and latitude of the point(s), in angular units. The
        latitude should be between -90 and 90 degrees, and the longitude will
        be wrapped to an angle between 0 and 360 degrees. These can also be
        instances of `~astropy.coordinates.Angle`,
        `~astropy.coordinates.Longitude`, or `~astropy.coordinates.Latitude`.

    differentials : dict, `~astropy.coordinates.BaseDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single `~astropy.coordinates.BaseDifferential`
        instance (see `._compatible_differentials` for valid types), or a
        dictionary of of differential instances with keys set to a string
        representation of the SI unit with which the differential (derivative)
        is taken. For example, for a velocity differential on a positional
        representation, the key would be ``'s'`` for seconds, indicating that
        the derivative is a time derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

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
        

## UnitSphericalRepresentation.to_cartesian#assign:p {lead}
erfa s2c: Convert [unit]spherical coordinates to Cartesian.

## UnitSphericalRepresentation.from_cartesian {doc}

        Converts 3D rectangular cartesian coordinates to spherical polar
        coordinates.
        

## UnitSphericalRepresentation.from_cartesian#return {lead}
erfa c2s: P-vector to [unit]spherical coordinates.

## UnitSphericalRepresentation.represent_as#if:inspect.isclass(other_class) and not differential_class {lead}
Take a short cut if the other class is a spherical representation
TODO! for differential_class. This cannot (currently) be implemented
like in the other Representations since `_re_represent_differentials`
keeps differentials' unit keys, but this can result in a mismatch
between the UnitSpherical expected key (e.g. "s") and that expected
in the other class (here "s / m"). For more info, see PR #11467

## UnitSphericalRepresentation.transform {doc}
Transform the unit-spherical coordinates using a 3x3 matrix.

        This returns a new representation and does not modify the original one.
        Any differentials attached to this representation will also be
        transformed.

        Parameters
        ----------
        matrix : (3,3) array-like
            A 3x3 matrix, such as a rotation matrix (or a stack of matrices).

        Returns
        -------
        `~astropy.coordinates.UnitSphericalRepresentation` or `~astropy.coordinates.SphericalRepresentation`
            If ``matrix`` is O(3) -- :math:`M \dot M^T = I` -- like a rotation,
            then the result is a `~astropy.coordinates.UnitSphericalRepresentation`.
            All other matrices will change the distance, so the dimensional
            representation is used instead.

        

## UnitSphericalRepresentation.transform#if:np.all(is_O3(matrix)) {lead}
the transformation matrix does not need to be a rotation matrix,
so the unit-distance is not guaranteed. For speed, we check if the
matrix is in O(3) and preserves lengths.

## UnitSphericalRepresentation.transform#if:np.all(is_O3(matrix)) {trail}
remain in unit-rep

## UnitSphericalRepresentation.transform#if:np.all(is_O3(matrix))/assign:new_diffs {lead}
handle differentials

## UnitSphericalRepresentation.transform#if:np.all(is_O3(matrix))/else {trail}
switch to dimensional representation

## UnitSphericalRepresentation.norm {doc}
Vector norm.

        The norm is the standard Frobenius norm, i.e., the square root of the
        sum of the squares of all components with non-angular units, which is
        always unity for vectors on the unit sphere.

        Returns
        -------
        norm : `~astropy.units.Quantity` ['dimensionless']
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
        other : `~astropy.coordinates.BaseRepresentation` subclass instance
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
    distance : `~astropy.units.Quantity` ['length']
        The distance of the point(s) from the origin.

    differentials : dict, `~astropy.coordinates.BaseDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single `~astropy.coordinates.BaseDifferential`
        instance (see `._compatible_differentials` for valid types), or a
        dictionary of of differential instances with keys set to a string
        representation of the SI unit with which the differential (derivative)
        is taken. For example, for a velocity differential on a positional
        representation, the key would be ``'s'`` for seconds, indicating that
        the derivative is a time derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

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
        norm : `~astropy.units.Quantity` ['dimensionless']
            Dimensionless ones, with the same shape as the representation.
        

## RadialRepresentation.transform {doc}
Radial representations cannot be transformed by a Cartesian matrix.

        Parameters
        ----------
        matrix : array-like
            The transformation matrix in a Cartesian basis.
            Must be a multiplication: a diagonal matrix with identical elements.
            Must have shape (..., 3, 3), where the last 2 indices are for the
            matrix on each other axis. Make sure that the matrix shape is
            compatible with the shape of this representation.

        Raises
        ------
        ValueError
            If the matrix is not a multiplication.

        

## RadialRepresentation.transform#if:np.any(matrix != scl[..., np.newaxis, np.newaxis] * np.identity(3)) {lead}
check that the matrix is a scaled identity matrix on the last 2 axes.

## _spherical_op_funcs {doc}
For given operator, return functions that adjust lon, lat, distance.

## _spherical_op_funcs#try/except:Exception/return {lead}
This should always work, even if perhaps we get a negative distance.

## SphericalRepresentation {doc}

    Representation of points in 3D spherical coordinates.

    Parameters
    ----------
    lon, lat : `~astropy.units.Quantity` ['angle']
        The longitude and latitude of the point(s), in angular units. The
        latitude should be between -90 and 90 degrees, and the longitude will
        be wrapped to an angle between 0 and 360 degrees. These can also be
        instances of `~astropy.coordinates.Angle`,
        `~astropy.coordinates.Longitude`, or `~astropy.coordinates.Latitude`.

    distance : `~astropy.units.Quantity` ['length']
        The distance to the point(s). If the distance is a length, it is
        passed to the :class:`~astropy.coordinates.Distance` class, otherwise
        it is passed to the :class:`~astropy.units.Quantity` class.

    differentials : dict, `~astropy.coordinates.BaseDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single `~astropy.coordinates.BaseDifferential`
        instance (see `._compatible_differentials` for valid types), or a
        dictionary of of differential instances with keys set to a string
        representation of the SI unit with which the differential (derivative)
        is taken. For example, for a velocity differential on a positional
        representation, the key would be ``'s'`` for seconds, indicating that
        the derivative is a time derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

## SphericalRepresentation.lon {doc}

        The longitude of the point(s).
        

## SphericalRepresentation.lat {doc}

        The latitude of the point(s).
        

## SphericalRepresentation.distance {doc}

        The distance from the origin to the point(s).
        

## SphericalRepresentation.represent_as#param:self {post}
Take a short cut if the other class is a spherical representation

## SphericalRepresentation.to_cartesian {doc}

        Converts spherical polar coordinates to 3D rectangular cartesian
        coordinates.
        

## SphericalRepresentation.to_cartesian#if:isinstance(self.distance, Distance) {lead}
We need to convert Distance to Quantity to allow negative values.

## SphericalRepresentation.to_cartesian#assign:p {lead}
erfa s2p: Convert spherical polar coordinates to p-vector.

## SphericalRepresentation.from_cartesian {doc}

        Converts 3D rectangular cartesian coordinates to spherical polar
        coordinates.
        

## SphericalRepresentation.from_cartesian#return {lead}
erfa p2s: P-vector to spherical polar coordinates.

## SphericalRepresentation.transform {doc}
Transform the spherical coordinates using a 3x3 matrix.

        This returns a new representation and does not modify the original one.
        Any differentials attached to this representation will also be
        transformed.

        Parameters
        ----------
        matrix : (3,3) array-like
            A 3x3 matrix, such as a rotation matrix (or a stack of matrices).

        

## SphericalRepresentation.transform#assign:new_diffs {lead}
handle differentials

## SphericalRepresentation.norm {doc}
Vector norm.

        The norm is the standard Frobenius norm, i.e., the square root of the
        sum of the squares of all components with non-angular units.  For
        spherical coordinates, this is just the absolute value of the distance.

        Returns
        -------
        norm : `astropy.units.Quantity`
            Vector norm, with the same shape as the representation.
        

## SphericalRepresentation._scale_operation#if:any( differential.base_representation is not self.__class__ for differential in self.differentials.values() ) {lead}
TODO: expand special-casing to UnitSpherical and RadialDifferential.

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

    differentials : dict, `~astropy.coordinates.PhysicsSphericalDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single
        `~astropy.coordinates.PhysicsSphericalDifferential` instance, or a dictionary of of
        differential instances with keys set to a string representation of the
        SI unit with which the differential (derivative) is taken. For example,
        for a velocity differential on a positional representation, the key
        would be ``'s'`` for seconds, indicating that the derivative is a time
        derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

## PhysicsSphericalRepresentation.__init__#call:self._phi.wrap_at {lead}
Wrap/validate phi/theta
Note that _phi already holds our own copy if copy=True.

## PhysicsSphericalRepresentation.phi {doc}

        The azimuth of the point(s).
        

## PhysicsSphericalRepresentation.theta {doc}

        The elevation of the point(s).
        

## PhysicsSphericalRepresentation.r {doc}

        The distance from the origin to the point(s).
        

## PhysicsSphericalRepresentation.represent_as#param:self {post}
Take a short cut if the other class is a spherical representation

## PhysicsSphericalRepresentation.to_cartesian {doc}

        Converts spherical polar coordinates to 3D rectangular cartesian
        coordinates.
        

## PhysicsSphericalRepresentation.to_cartesian#if:isinstance(self.r, Distance) {lead}
We need to convert Distance to Quantity to allow negative values.

## PhysicsSphericalRepresentation.from_cartesian {doc}

        Converts 3D rectangular cartesian coordinates to spherical polar
        coordinates.
        

## PhysicsSphericalRepresentation.transform {doc}
Transform the spherical coordinates using a 3x3 matrix.

        This returns a new representation and does not modify the original one.
        Any differentials attached to this representation will also be
        transformed.

        Parameters
        ----------
        matrix : (3,3) array-like
            A 3x3 matrix, such as a rotation matrix (or a stack of matrices).

        

## PhysicsSphericalRepresentation.transform#assign:xyz {lead}
apply transformation in unit-spherical coordinates

## PhysicsSphericalRepresentation.transform#assign:lon, lat, ur/arg:p {trail}
`ur` is transformed unit-`r`

## PhysicsSphericalRepresentation.transform#assign:rep {lead}
create transformed physics-spherical representation,
reapplying the distance scaling

## PhysicsSphericalRepresentation.norm {doc}
Vector norm.

        The norm is the standard Frobenius norm, i.e., the square root of the
        sum of the squares of all components with non-angular units.  For
        spherical coordinates, this is just the absolute value of the radius.

        Returns
        -------
        norm : `astropy.units.Quantity`
            Vector norm, with the same shape as the representation.
        

## PhysicsSphericalRepresentation._scale_operation#assign:result {lead}
Also run phi_op on theta to ensure theta remains between 0 and 180:
any time the scale is negative, we do -theta + 180 degrees.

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

    differentials : dict, `~astropy.coordinates.CylindricalDifferential`, optional
        Any differential classes that should be associated with this
        representation. The input must either be a single
        `~astropy.coordinates.CylindricalDifferential` instance, or a dictionary of of differential
        instances with keys set to a string representation of the SI unit with
        which the differential (derivative) is taken. For example, for a
        velocity differential on a positional representation, the key would be
        ``'s'`` for seconds, indicating that the derivative is a time
        derivative.

    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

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
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.

    Notes
    -----
    All differential representation classes should subclass this base class,
    and define an ``base_representation`` attribute with the class of the
    regular `~astropy.coordinates.BaseRepresentation` for which differential
    coordinates are provided. This will set up a default ``attr_classes``
    instance with names equal to the base component names prefixed by ``d_``,
    and all classes set to `~astropy.units.Quantity`, plus properties to access
    those, and a default ``__init__`` for initialization.
    

## BaseDifferential.__init_subclass__ {doc}
Set default ``attr_classes`` and component getters on a Differential.

        For these, the components are those of the base representation prefixed
        by 'd_', and the class is `~astropy.units.Quantity`.
        

## BaseDifferential.__init_subclass__#if:cls.__name__ in ( "BaseDifferential", "BaseSphericalDifferential", "BaseSphericalCosLatDifferential", ) {lead}
Don't do anything for base helper classes.

## BaseDifferential.__init_subclass__#if:not hasattr(cls, "attr_classes") {lead}
If not defined explicitly, create attr_classes.

## BaseDifferential.__init_subclass__#for:component in cls.attr_classes {lead}
If not defined explicitly, create properties for the components.

## BaseDifferential._get_deriv_key {doc}
Given a base (representation instance), determine the unit of the
        derivative by removing the representation unit from the component units
        of this differential.
        

## BaseDifferential._get_deriv_key#call:self._check_base {lead}
This check is just a last resort so we don't return a strange unit key
from accidentally passing in the wrong base.

## BaseDifferential._get_deriv_key#for:name in base.components/if:d_comp is not None/assign:d_unit_si {lead}
This is quite a bit faster than using to_system() or going
through Quantity()

## BaseDifferential._get_deriv_key#for:name in base.components/if:d_comp is not None/assign:d_unit_si._scale {trail}
remove the scale from the unit

## BaseDifferential._get_base_vectors {doc}
Get unit vectors and scale factors from base.

        Parameters
        ----------
        base : instance of ``self.base_representation``
            The points for which the unit vectors and scale factors should be
            retrieved.

        Returns
        -------
        unit_vectors : dict of `~astropy.coordinates.CartesianRepresentation`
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
        `~astropy.coordinates.CartesianDifferential`
            This object, converted.

        

## BaseDifferential.from_cartesian {doc}
Convert the differential from 3D rectangular cartesian coordinates to
        the desired class.

        Parameters
        ----------
        other
            The object to convert into this differential.
        base : `~astropy.coordinates.BaseRepresentation`
            The points for which the differentials are to be converted: each of
            the components is multiplied by its unit vectors and scale factors.
            Will be converted to ``cls.base_representation`` if needed.

        Returns
        -------
        `~astropy.coordinates.BaseDifferential` subclass instance
            A new differential object that is this class' type.
        

## BaseDifferential.represent_as {doc}
Convert coordinates to another representation.

        If the instance is of the requested class, it is returned unmodified.
        By default, conversion is done via cartesian coordinates.

        Parameters
        ----------
        other_class : `~astropy.coordinates.BaseRepresentation` subclass
            The type of representation to turn the coordinates into.
        base : instance of ``self.base_representation``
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
        

## BaseDifferential.transform {doc}
Transform differential using a 3x3 matrix in a Cartesian basis.

        This returns a new differential and does not modify the original one.

        Parameters
        ----------
        matrix : (3,3) array-like
            A 3x3 (or stack thereof) matrix, such as a rotation matrix.
        base : instance of ``cls.base_representation``
            Base relative to which the differentials are defined.  If the other
            class is a differential representation, the base will be converted
            to its ``base_representation``.
        transformed_base : instance of ``cls.base_representation``
            Base relative to which the transformed differentials are defined.
            If the other class is a differential representation, the base will
            be converted to its ``base_representation``.
        

## BaseDifferential.transform#assign:cdiff {lead}
route transformation through Cartesian

## BaseDifferential.transform#assign:diff {lead}
move back to original representation

## BaseDifferential._scale_operation {doc}
Scale all components.

        Parameters
        ----------
        op : `~operator` callable
            Operator to apply (e.g., `~operator.mul`, `~operator.neg`, etc.
        *args
            Any arguments required for the operator (typically, what is to
            be multiplied with, divided by).
        scaled_base : bool, optional
            Whether the base was scaled the same way. This affects whether
            differential components should be scaled. For instance, a differential
            in longitude should not be scaled if its spherical base is scaled
            in radius.
        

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
        other : `~astropy.coordinates.BaseRepresentation` subclass instance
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
            all but Cartesian differentials or radial differentials.

        Returns
        -------
        norm : `astropy.units.Quantity`
            Vector norm, with the same shape as the representation.
        

## BaseDifferential.norm#if:not isinstance(self, CartesianDifferential) and base is None {lead}
RadialDifferential overrides this function, so there is no handling here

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
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

## CartesianDifferential.__init__#if:d_y is None and d_z is None/if:isinstance(d_x, np.ndarray) and d_x.dtype.kind not in "OV"/assign:d_x {lead}
Short-cut for 3-D array input.

## CartesianDifferential.__init__#if:d_y is None and d_z is None/if:isinstance(d_x, np.ndarray) and d_x.dtype.kind not in "OV"/assign:self._d_xyz {lead}
Keep a link to the array with all three coordinates
so that we can return it quickly if needed in get_xyz.

## CartesianDifferential.transform {doc}
Transform differentials using a 3x3 matrix in a Cartesian basis.

        This returns a new differential and does not modify the original one.

        Parameters
        ----------
        matrix : (3,3) array-like
            A 3x3 (or stack thereof) matrix, such as a rotation matrix.
        base, transformed_base : `~astropy.coordinates.CartesianRepresentation` or None, optional
            Not used in the Cartesian transformation.
        

## CartesianDifferential.transform#assign:p {lead}
erfa rxp: Multiply a p-vector by an r-matrix.

## CartesianDifferential.get_d_xyz {doc}
Return a vector array of the x, y, and z coordinates.

        Parameters
        ----------
        xyz_axis : int, optional
            The axis in the final array along which the x, y, z components
            should be stored (default: 0).

        Returns
        -------
        d_xyz : `~astropy.units.Quantity`
            With dimension 3 along ``xyz_axis``.  Note that, if possible,
            this will be a view.
        

## CartesianDifferential.get_d_xyz#return {lead}
Create combined array.  TO DO: keep it in _d_xyz for repeated use?
But then in-place changes have to cancel it. Likely best to
also update components.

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
        other : `~astropy.coordinates.BaseRepresentation` subclass instance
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
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

## UnitSphericalDifferential.from_cartesian#assign:dimensional {lead}
Go via the dimensional equivalent, so that the longitude and latitude
differentials correctly take into account the norm of the base.

## UnitSphericalDifferential.represent_as#if:issubclass(other_class, UnitSphericalCosLatDifferential) {lead}
Only have enough information to represent other unit-spherical.

## UnitSphericalDifferential.from_representation#if:isinstance(representation, SphericalDifferential) {lead}
All spherical differentials can be done without going to Cartesian,
though CosLat needs base for the latitude.

## UnitSphericalDifferential.transform {doc}
Transform differential using a 3x3 matrix in a Cartesian basis.

        This returns a new differential and does not modify the original one.

        Parameters
        ----------
        matrix : (3,3) array-like
            A 3x3 (or stack thereof) matrix, such as a rotation matrix.
        base : instance of ``cls.base_representation``
            Base relative to which the differentials are defined.  If the other
            class is a differential representation, the base will be converted
            to its ``base_representation``.
        transformed_base : instance of ``cls.base_representation``
            Base relative to which the transformed differentials are defined.
            If the other class is a differential representation, the base will
            be converted to its ``base_representation``.
        

## UnitSphericalDifferential.transform#if:np.all(is_O3(matrix)) {lead}
the transformation matrix does not need to be a rotation matrix,
so the unit-distance is not guaranteed. For speed, we check if the
matrix is in O(3) and preserves lengths.

## UnitSphericalDifferential.transform#if:np.all(is_O3(matrix)) {trail}
remain in unit-rep

## UnitSphericalDifferential.transform#if:np.all(is_O3(matrix))/assign:diff {lead}
TODO! implement without Cartesian intermediate step.
some of this can be moved to the parent class.

## UnitSphericalDifferential.transform#if:np.all(is_O3(matrix))/else {trail}
switch to dimensional representation

## UnitSphericalDifferential.transform#if:np.all(is_O3(matrix))/else/assign:du {trail}
derivative unit

## SphericalDifferential {doc}
Differential(s) of points in 3D spherical coordinates.

    Parameters
    ----------
    d_lon, d_lat : `~astropy.units.Quantity`
        The differential longitude and latitude.
    d_distance : `~astropy.units.Quantity`
        The differential distance.
    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

## SphericalDifferential.represent_as#if:issubclass(other_class, UnitSphericalDifferential) {lead}
All spherical differentials can be done without going to Cartesian,
though CosLat needs base for the latitude.

## SphericalDifferential.from_representation#if:isinstance(representation, SphericalCosLatDifferential) {lead}
Other spherical differentials can be done without going to Cartesian,
though CosLat needs base for the latitude.

## BaseSphericalCosLatDifferential {doc}
Differentials from points on a spherical base representation.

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
        unit_vectors : dict of `~astropy.coordinates.CartesianRepresentation`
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
        other : `~astropy.coordinates.BaseRepresentation` subclass instance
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
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

## UnitSphericalCosLatDifferential.from_cartesian#assign:dimensional {lead}
Go via the dimensional equivalent, so that the longitude and latitude
differentials correctly take into account the norm of the base.

## UnitSphericalCosLatDifferential.represent_as#if:issubclass(other_class, UnitSphericalDifferential) {lead}
Only have enough information to represent other unit-spherical.

## UnitSphericalCosLatDifferential.from_representation#if:isinstance(representation, SphericalCosLatDifferential) {lead}
All spherical differentials can be done without going to Cartesian,
though w/o CosLat needs base for the latitude.

## UnitSphericalCosLatDifferential.transform {doc}
Transform differential using a 3x3 matrix in a Cartesian basis.

        This returns a new differential and does not modify the original one.

        Parameters
        ----------
        matrix : (3,3) array-like
            A 3x3 (or stack thereof) matrix, such as a rotation matrix.
        base : instance of ``cls.base_representation``
            Base relative to which the differentials are defined.  If the other
            class is a differential representation, the base will be converted
            to its ``base_representation``.
        transformed_base : instance of ``cls.base_representation``
            Base relative to which the transformed differentials are defined.
            If the other class is a differential representation, the base will
            be converted to its ``base_representation``.
        

## UnitSphericalCosLatDifferential.transform#if:np.all(is_O3(matrix)) {lead}
the transformation matrix does not need to be a rotation matrix,
so the unit-distance is not guaranteed. For speed, we check if the
matrix is in O(3) and preserves lengths.

## UnitSphericalCosLatDifferential.transform#if:np.all(is_O3(matrix)) {trail}
remain in unit-rep

## UnitSphericalCosLatDifferential.transform#if:np.all(is_O3(matrix))/assign:diff {lead}
TODO! implement without Cartesian intermediate step.

## UnitSphericalCosLatDifferential.transform#if:np.all(is_O3(matrix))/else {trail}
switch to dimensional representation

## UnitSphericalCosLatDifferential.transform#if:np.all(is_O3(matrix))/else/assign:du {trail}
derivative unit

## SphericalCosLatDifferential {doc}
Differential(s) of points in 3D spherical coordinates.

    Parameters
    ----------
    d_lon_coslat, d_lat : `~astropy.units.Quantity`
        The differential longitude (with cos(lat) included) and latitude.
    d_distance : `~astropy.units.Quantity`
        The differential distance.
    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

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
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

## PhysicsSphericalDifferential {doc}
Differential(s) of 3D spherical coordinates using physics convention.

    Parameters
    ----------
    d_phi, d_theta : `~astropy.units.Quantity`
        The differential azimuth and inclination.
    d_r : `~astropy.units.Quantity`
        The differential radial distance.
    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    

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
    d_rho : `~astropy.units.Quantity` ['speed']
        The differential cylindrical radius.
    d_phi : `~astropy.units.Quantity` ['angular speed']
        The differential azimuth.
    d_z : `~astropy.units.Quantity` ['speed']
        The differential height.
    copy : bool, optional
        If `True` (default), arrays will be copied. If `False`, arrays will
        be references, though possibly broadcast to ensure matching shapes.
    
