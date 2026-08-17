---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module defines the `Quantity` object, which represents a number with some
associated units. `Quantity` objects support operations like ordinary numbers,
but will deal with unit conversions internally.


## <module>#import:re {lead}
Standard library

## <module>#import:.core {lead}
AstroPy

## __doctest_skip__ {lead}
We don't want to run doctests in the docstrings we inherit from Numpy

## Conf {doc}

    Configuration parameters for Quantity
    

## QuantityIterator {doc}

    Flat iterator object to iterate over Quantities

    A `QuantityIterator` iterator is returned by ``q.flat`` for any Quantity
    ``q``.  It allows iterating over the array as if it were a 1-D array,
    either in a for-loop or by calling its `next` method.

    Iteration is done in C-contiguous style, with the last index varying the
    fastest. The iterator can also be indexed using basic slicing or
    advanced indexing.

    See Also
    --------
    Quantity.flatten : Returns a flattened copy of an array.

    Notes
    -----
    `QuantityIterator` is inspired by `~numpy.ma.core.MaskedIterator`.  It
    is not exported by the `~astropy.units` module.  Instead of
    instantiating a `QuantityIterator` directly, use `Quantity.flat`.
    

## QuantityIterator.__getitem__#if:isinstance(out, type(self._quantity)) {lead}
For single elements, ndarray.flat.__getitem__ returns scalars; these
need a new view as a Quantity.

## QuantityIterator.__next__ {doc}

        Return the next value, or raise StopIteration.
        

## QuantityIterator.__next__#return {lead}
ndarray.flat._dataiter returns scalars, so need a view as a Quantity.

## QuantityInfoBase.attrs_from_parent {lead}
This is on a base class rather than QuantityInfo directly, so that
it can be used for EarthLocationInfo yet make clear that that class
should not be considered a typical Quantity subclass by Table.

## QuantityInfoBase.attrs_from_parent#item:'dtype' {trail}
dtype and unit taken from parent

## QuantityInfoBase.possible_string_format_functions {doc}
Iterate through possible string-derived format functions.

        A string can either be a format specifier for the format built-in,
        a new-style format string, or an old-style format string.

        This method is overridden in order to suppress printing the unit
        in each row since it is already at the top in the column header.
        

## QuantityInfo {doc}

    Container for meta information like name, description, format.  This is
    required when the object is used as a mixin column within a table, but can
    be used as a general way to store meta information.
    

## QuantityInfo._construct_from_dict#assign:value {lead}
Need to pop value because different Quantity subclasses use
different first arg name for the value.  :-(

## QuantityInfo.new_like {doc}

        Return a new Quantity instance which is consistent with the
        input ``cols`` and has ``length`` rows.

        This is intended for creating an empty column object whose elements can
        be set in-place for table operations like join or vstack.

        Parameters
        ----------
        cols : list
            List of input columns
        length : int
            Length of the output column object
        metadata_conflicts : str ('warn'|'error'|'silent')
            How to handle metadata conflicts
        name : str
            Output column name

        Returns
        -------
        col : Quantity (or subclass)
            Empty instance of this class consistent with ``cols``

        

## QuantityInfo.new_like#assign:attrs {lead}
Get merged info attributes like shape, dtype, format, description, etc.

## QuantityInfo.new_like#assign:shape {lead}
Make an empty quantity using the unit of the last one.

## QuantityInfo.new_like#assign:data {lead}
Use zeros so we do not get problems for Quantity subclasses such
as Longitude and Latitude, which cannot take arbitrary values.

## QuantityInfo.new_like#assign:map {lead}
Get arguments needed to reconstruct class

## QuantityInfo.new_like#for:attr, value in attrs.items() {lead}
Set remaining info attributes

## Quantity {doc}
A `~astropy.units.Quantity` represents a number with some associated unit.

    Parameters
    ----------
    value : number, `~numpy.ndarray`, `Quantity` object (sequence), str
        The numerical value of this quantity in the units given by unit.  If a
        `Quantity` or sequence of them (or any other valid object with a
        ``unit`` attribute), creates a new `Quantity` object, converting to
        `unit` units as needed.  If a string, it is converted to a number or
        `Quantity`, depending on whether a unit is present.

    unit : `~astropy.units.UnitBase` instance, str
        An object that represents the unit associated with the input value.
        Must be an `~astropy.units.UnitBase` object or a string parseable by
        the :mod:`~astropy.units` package.

    dtype : ~numpy.dtype, optional
        The dtype of the resulting Numpy array or scalar that will
        hold the value.  If not provided, it is determined from the input,
        except that any input that cannot represent float (integer and bool)
        is converted to float.

    copy : bool, optional
        If `True` (default), then the value is copied.  Otherwise, a copy will
        only be made if ``__array__`` returns a copy, if value is a nested
        sequence, or if a copy is needed to satisfy an explicitly given
        ``dtype``.  (The `False` option is intended mostly for internal use,
        to speed up initialization where a copy is known to have been made.
        Use with care.)

    order : {'C', 'F', 'A'}, optional
        Specify the order of the array.  As in `~numpy.array`.  This parameter
        is ignored if the input is a `Quantity` and ``copy=False``.

    subok : bool, optional
        If `False` (default), the returned array will be forced to be a
        `Quantity`.  Otherwise, `Quantity` subclasses will be passed through,
        or a subclass appropriate for the unit will be used (such as
        `~astropy.units.Dex` for ``u.dex(u.AA)``).

    ndmin : int, optional
        Specifies the minimum number of dimensions that the resulting array
        should have.  Ones will be pre-pended to the shape as needed to meet
        this requirement.  This parameter is ignored if the input is a
        `Quantity` and ``copy=False``.

    Raises
    ------
    TypeError
        If the value provided is not a Python numeric type.
    TypeError
        If the unit provided is not either a :class:`~astropy.units.Unit`
        object or a parseable string unit.

    Notes
    -----
    Quantities can also be created by multiplying a number or array with a
    :class:`~astropy.units.Unit`. See http://docs.astropy.org/en/latest/units/

    

## Quantity._equivalencies {lead}
Need to set a class-level default for _equivalencies, or
Constants can not initialize properly

## Quantity._default_unit {lead}
Default unit for initialization; can be overridden by subclasses,
possibly to `None` to indicate there is no default unit.

## Quantity._unit {lead}
Ensures views have an undefined unit.

## Quantity.__new__#if:unit is not None/assign:unit {lead}
convert unit first, to avoid multiple string->unit conversions

## Quantity.__new__#if:unit is not None/if:subok {lead}
if we allow subclasses, allow a class from the unit.

## Quantity.__new__#if:isinstance(value, Quantity) {lead}
optimize speed for Quantity with no dtype given, copy=False

## Quantity.__new__#if:isinstance(value, Quantity)/if:unit is not None and unit is not value.unit/assign:copy {lead}
the above already makes a copy (with float dtype)

## Quantity.__new__#assign:value_unit {lead}
Maybe str, or list/tuple of Quantity? If so, this may set value_unit.
To ensure array remains fast, we short-circuit it.

## Quantity.__new__#if:not isinstance(value, np.ndarray)/if:isinstance(value, str)/assign:pattern {lead}
The first part of the regex string matches any integer/float;
the second parts adds possible trailing .+-, which will break
the float function below and ensure things like 1.2.3deg
will not work.

## Quantity.__new__#if:not isinstance(value, np.ndarray)/if:isinstance(value, str)/if:unit_string/if:unit is None/assign:unit {trail}
signal no conversion needed below.

## Quantity.__new__#if:not isinstance(value, np.ndarray)/if:isinstance(value, str)/elif:isiterable(value) and len(value) > 0 and all(isinstance(v, Quantity) for v in value)/if:unit is None {lead}
Convert all quantities to the same unit.

## Quantity.__new__#if:not isinstance(value, np.ndarray)/if:isinstance(value, str)/elif:isiterable(value) and len(value) > 0 and all(isinstance(v, Quantity) for v in value)/assign:value_unit {trail}
signal below that conversion has been done

## Quantity.__new__#if:value_unit is None/assign:value_unit {lead}
If the value has a `unit` attribute and if not None
(for Columns with uninitialized unit), treat it like a quantity.

## Quantity.__new__#if:value_unit is None/if:value_unit is None/if:unit is None {lead}
Default to dimensionless for no (initialized) unit attribute.

## Quantity.__new__#if:value_unit is None/if:value_unit is None/assign:value_unit {trail}
signal below that no conversion is needed

## Quantity.__new__#if:value_unit is None/if:value_unit is None/else/if:unit is None/elif:unit is not value_unit/assign:copy {trail}
copy will be made in conversion at end

## Quantity.__new__#if:value.dtype.kind in 'OSU' and not (value.dtype.kind == 'O' and isinstance(value.item(() if value.ndim == 0 else 0), numbers.Number)) {lead}
check that array contains numbers or long int objects

## Quantity.__new__#if:dtype is None and (not np.can_cast(np.float32, value.dtype) or value.dtype.kind == 'O') {lead}
by default, cast any integer, boolean, etc., to float

## Quantity.__new__#if:unit is value_unit/else/return {lead}
here we had non-Quantity input that had a "unit" attribute
with a unit different from the desired one.  So, convert.

## Quantity.__array_finalize__#if:obj is None or obj.__class__ is np.ndarray {lead}
If we're a new object or viewing an ndarray, nothing has to be done.

## Quantity.__array_finalize__#if:self._unit is None {lead}
If our unit is not set and obj has a valid one, use it.

## Quantity.__array_finalize__#if:'info' in obj.__dict__ {lead}
Copy info if the original had `info` defined.  Because of the way the
DataInfo works, `'info' in obj.__dict__` is False until the
`info` attribute is accessed or set.

## Quantity.__array_prepare__#param:self {post}
This method gets called by Numpy whenever a ufunc is called on the
array. The object passed in ``obj`` is an empty version of the
output array which we can e.g. change to an array sub-class, add
attributes to, etc. After this is called, then the ufunc is called
and the values in this empty array are set.

## Quantity.__array_prepare__#if:context is None {lead~1}
In principle, this should not be needed any more in numpy >= 1.13,
but it is still called in some np.linalg modules.

## Quantity.__array_prepare__#if:context is None {lead~2}
If no context is set, just return the input

## Quantity.__array_prepare__#assign:function {lead}
Find out which ufunc is being used

## Quantity.__array_prepare__#assign:converters, result_unit {lead}
determine required converter functions -- to bring the unit of the
input to that expected (e.g., radian for np.sin), or to get
consistent units between two inputs (e.g., in np.add) --
and the unit of the result

## Quantity.__array_prepare__#if:self is obj {lead}
We now prepare the output object

## Quantity.__array_prepare__#if:self is obj/call:check_output {lead~1}
this happens if the output object is self, which happens
for in-place operations such as q1 += q2

## Quantity.__array_prepare__#if:self is obj/call:check_output {lead~2}
Check that we're not trying to store a plain Numpy array or a
Quantity with an inconsistent unit (e.g., not angular for Angle),
and that we can handle the type (e.g., that we are not int when
float is required).

## Quantity.__array_prepare__#if:self is obj/assign:result {trail}
no view needed since already a Quantity.

## Quantity.__array_prepare__#if:self is obj/assign:result {post}
in principle, if self is also an argument, it could be rescaled
here, since it won't be needed anymore.  But maybe not change
inputs before the calculation even if they will get destroyed

## Quantity.__array_prepare__#if:self is obj/else {trail}
normal case: set up output as a Quantity

## Quantity.__array_prepare__#if:any(converters) {lead}
We now need to treat the case where the inputs have to be converted -
the issue is that we can't actually convert the inputs since that
would be changing the objects passed to the ufunc, which would not
be expected by the user.

## Quantity.__array_prepare__#if:any(converters)/if:self is obj and any(self is arg for arg in args) {lead}
If self is both output and input (which happens for in-place
operations), input will get overwritten with junk. To avoid
that, hide it in a new object

## Quantity.__array_prepare__#if:any(converters)/if:self is obj and any(self is arg for arg in args)/if:context[2] < function.nout - 1 {lead}
but with two outputs it would become unhidden too soon
[ie., np.modf(q1, q1, other)].  Bail.

## Quantity.__array_prepare__#if:any(converters)/if:self is obj and any(self is arg for arg in args)/if:self.flags['C_CONTIGUOUS'] {lead}
If self is already contiguous, we don't need to do
an additional copy back into the original array, so
we store it in `result._result`.  Otherwise, we
store it in `result._contiguous`.  `__array_wrap__`
knows how to handle putting either form back into
the original array.

## Quantity.__array_prepare__#if:any(converters)/assign:result._converters {lead}
ensure we remember the converter functions we need

## Quantity._catch_warnings {lead}
Filter out RuntimeWarning's caused by the ufunc being called on
the unscaled quantity first (e.g., np.arcsin(15*u.pc/u.kpc))

## Quantity.__array_prepare__#assign:result._result_unit {lead}
unit output will get (setting _unit could prematurely change input
if obj is self, which happens for in-place operations; see above)

## Quantity.__array_wrap__#if:context is None/return {lead}
Methods like .squeeze() created a new `ndarray` and then call
__array_wrap__ to turn the array into self's subclass.

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_result_unit') {lead}
with context defined, we are continuing after a ufunc evaluation.

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters') {lead}
We now need to re-calculate quantities for which the input
needed to be scaled.

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters')/if:hasattr(obj, '_result') {lead}
For in-place operations, input will get overwritten with
junk. To avoid that, we hid it in a new object in
__array_prepare__ and retrieve it here.

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters')/assign:obj_array {lead}
take array view to which output can be written without
getting back here

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters')/assign:function {lead}
Find out which ufunc was called and with which inputs

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters')/assign:inputs {lead}
Set the inputs, rescaling as necessary

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters')/for:arg, converter in zip(args, converters)/if:converter/else {trail}
with no conversion, input can be non-Quantity.

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters')/try {lead}
For output arrays that require scaling, we can reuse the
output array to perform the scaling in place, as long as the
array is not integral. Here, we set the obj_array to `None`
when it cannot be used to store the scaled result.
Use a try/except, since np.result_type can fail, which would
break the wrapping #4770.

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters')/try/except:(TypeError, ValueError) {lead}
Catch the appropriate exceptions: TypeError or ValueError in
case the result_type raised an Exception, i.e. inputs is list

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters')/try/else/if:not (result_unit is None or np.can_cast(tmp_dtype, obj_array.dtype)) {lead}
Explicitly check if it can store the result.

## Quantity.__array_wrap__#if:context is None/else/if:hasattr(obj, '_converters')/if:context[2] == 0 {lead}
Re-compute the output using the ufunc

## Quantity.__array_wrap__#if:context is None/else/if:result_unit is None {trail}
return a plain array

## Quantity.__array_wrap__#if:context is None/else/if:result_unit is None/elif:obj is self {trail}
all OK now, so set unit.

## Quantity.__array_ufunc__ {doc}
Wrap numpy ufuncs, taking care of units.

        Parameters
        ----------
        function : callable
            ufunc to wrap.
        method : str
            Ufunc method: ``__call__``, ``at``, ``reduce``, etc.
        inputs : tuple
            Input arrays.
        kwargs : keyword arguments
            As passed on, with ``out`` containing possible quantity output.

        Returns
        -------
        result : `~astropy.units.Quantity`
            Results of the ufunc, with the unit set properly.
        

## Quantity.__array_ufunc__#assign:converters, unit {lead}
Determine required conversion functions -- to bring the unit of the
input to that expected (e.g., radian for np.sin), or to get
consistent units between two inputs (e.g., in np.add) --
and the unit of the result (or tuple of units for nout > 1).

## Quantity.__array_ufunc__#if:out is not None {lead}
Avoid loop back by turning any Quantity output into array views.

## Quantity.__array_ufunc__#if:out is not None/if:function.nout == 1 {lead}
If pre-allocated output is used, check it is suitable.
This also returns array view, to ensure we don't loop back.

## Quantity.__array_ufunc__#if:out is not None/assign:kwargs['out'] {lead}
Ensure output argument remains a tuple.

## Quantity.__array_ufunc__#assign:arrays {lead}
Same for inputs, but here also convert if necessary.

## Quantity.__array_ufunc__#assign:result {lead}
Call our superclass's __array_ufunc__

## Quantity.__array_ufunc__#if:unit is None or result is None or result is NotImplemented {lead}
If unit is None, a plain array is expected (e.g., comparisons), which
means we're done.
We're also done if the result was None (for method 'at') or
NotImplemented, which can happen if other inputs/outputs override
__array_ufunc__; hopefully, they can then deal with us.

## Quantity._result_as_quantity {doc}
Turn result into a quantity with the given unit.

        If no output is given, it will take a view of the array as a quantity,
        and set the unit.  If output is given, those should be quantity views
        of the result arrays, and the function will just set the unit.

        Parameters
        ----------
        result : `~numpy.ndarray` or tuple of `~numpy.ndarray`
            Array(s) which need to be turned into quantity.
        unit : `~astropy.units.Unit` or None
            Unit for the quantities to be returned (or `None` if the result
            should not be a quantity).  Should be tuple if result is a tuple.
        out : `~astropy.units.Quantity` or None
            Possible output quantity. Should be `None` or a tuple if result
            is a tuple.

        Returns
        -------
        out : `~astropy.units.Quantity`
           With units set.
        

## Quantity._result_as_quantity#if:out is None/return {lead}
View the result array as a Quantity with the proper unit.

## Quantity._result_as_quantity#call:out._set_unit {lead}
For given output, just set the unit. We know the unit is not None and
the output is of the correct Quantity subclass, as it was passed
through check_output.

## Quantity.__quantity_subclass__ {doc}

        Overridden by subclasses to change what kind of view is
        created based on the output unit of an operation.

        Parameters
        ----------
        unit : UnitBase
            The unit for which the appropriate class should be returned

        Returns
        -------
        tuple :
            - `Quantity` subclass
            - bool: True if subclasses of the given class are ok
        

## Quantity._new_view {doc}

        Create a Quantity view of some array-like input, and set the unit

        By default, return a view of ``obj`` of the same class as ``self`` and
        with the same unit.  Subclasses can override the type of class for a
        given unit using ``__quantity_subclass__``, and can ensure properties
        other than the unit are copied using ``__array_finalize__``.

        If the given unit defines a ``_quantity_class`` of which ``self``
        is not an instance, a view using this class is taken.

        Parameters
        ----------
        obj : ndarray or scalar, optional
            The array to create a view of.  If obj is a numpy or python scalar,
            it will be converted to an array scalar.  By default, ``self``
            is converted.

        unit : `UnitBase`, or anything convertible to a :class:`~astropy.units.Unit`, optional
            The unit of the resulting object.  It is used to select a
            subclass, and explicitly assigned to the view if given.
            If not given, the subclass and unit will be that of ``self``.

        Returns
        -------
        view : Quantity subclass
        

## Quantity._new_view#if:unit is None {lead}
Determine the unit and quantity subclass that we need for the view.

## Quantity._new_view#if:unit is None/else/assign:unit {lead}
In principle, could gain time by testing unit is self.unit
as well, and then quantity_subclass = self.__class__, but
Constant relies on going through `__quantity_subclass__`.

## Quantity._new_view#if:obj is None {lead}
We only want to propagate information from ``self`` to our new view,
so obj should be a regular array.  By using ``np.array``, we also
convert python and numpy scalars, which cannot be viewed as arrays
and thus not as Quantity either, to zero-dimensional arrays.
(These are turned back into scalar in `.value`)
Note that for an ndarray input, the np.array call takes only double
``obj.__class is np.ndarray``. So, not worth special-casing.

## Quantity._new_view#assign:view {lead}
Take the view, set the unit, and update possible other properties
such as ``info``, ``wrap_angle`` in `Longitude`, etc.

## Quantity._set_unit {doc}
Set the unit.

        This is used anywhere the unit is set or modified, i.e., in the
        initilizer, in ``__imul__`` and ``__itruediv__`` for in-place
        multiplication and division by another unit, as well as in
        ``__array_finalize__`` for wrapping up views.  For Quantity, it just
        sets the unit, but subclasses can override it to check that, e.g.,
        a unit is consistent.
        

## Quantity._set_unit#if:not isinstance(unit, UnitBase)/assign:unit {lead}
Trying to go through a string ensures that, e.g., Magnitudes with
dimensionless physical unit become Quantity with units of mag.

## Quantity.__deepcopy__#return {lead}
If we don't define this, ``copy.deepcopy(quantity)`` will
return a bare Numpy array.

## Quantity.__reduce__#param:self {post}
patch to pickle Quantity objects (ndarray subclasses), see
http://www.mail-archive.com/numpy-discussion@scipy.org/msg02446.html

## Quantity.__setstate__#param:self {post}
patch to unpickle Quantity objects (ndarray subclasses), see
http://www.mail-archive.com/numpy-discussion@scipy.org/msg02446.html

## Quantity._to_value {doc}
Helper method for to and to_value.

## Quantity.to {doc}

        Return a new `~astropy.units.Quantity` object with the specified unit.

        Parameters
        ----------
        unit : `~astropy.units.UnitBase` instance, str
            An object that represents the unit to convert to. Must be
            an `~astropy.units.UnitBase` object or a string parseable
            by the `~astropy.units` package.

        equivalencies : list of equivalence pairs, optional
            A list of equivalence pairs to try if the units are not
            directly convertible.  See :ref:`unit_equivalencies`.
            If not provided or ``[]``, class default equivalencies will be used
            (none for `~astropy.units.Quantity`, but may be set for subclasses)
            If `None`, no equivalencies will be applied at all, not even any
            set globally or within a context.

        See also
        --------
        to_value : get the numerical value in a given unit.
        

## Quantity.to#assign:unit {lead}
We don't use `to_value` below since we always want to make a copy
and don't want to slow down this method (esp. the scalar case).

## Quantity.to_value {doc}

        The numerical value, possibly in a different unit.

        Parameters
        ----------
        unit : `~astropy.units.UnitBase` instance or str, optional
            The unit in which the value should be given. If not given or `None`,
            use the current unit.

        equivalencies : list of equivalence pairs, optional
            A list of equivalence pairs to try if the units are not directly
            convertible (see :ref:`unit_equivalencies`). If not provided or
            ``[]``, class default equivalencies will be used (none for
            `~astropy.units.Quantity`, but may be set for subclasses).
            If `None`, no equivalencies will be applied at all, not even any
            set globally or within a context.

        Returns
        -------
        value : `~numpy.ndarray` or scalar
            The value in the units specified. For arrays, this will be a view
            of the data if no unit conversion was necessary.

        See also
        --------
        to : Get a new instance in a different unit.
        

## Quantity.to_value#if:unit is None or unit is self.unit/else/try {lead}
We want a view if the unit does not change.  One could check
with "==", but that calculates the scale that we need anyway.
TODO: would be better for `unit.to` to have an in-place flag.

## Quantity.to_value#if:unit is None or unit is self.unit/else/try/except:Exception/assign:value {lead}
Short-cut failed; try default (maybe equivalencies help).

## Quantity.to_value#if:unit is None or unit is self.unit/else/try/else/if:not is_effectively_unity(scale)/assign:value {lead}
not in-place!

## Quantity.unit {doc}

        A `~astropy.units.UnitBase` object representing the unit of this
        quantity.
        

## Quantity.equivalencies {doc}

        A list of equivalencies that will be applied by default during
        unit conversions.
        

## Quantity.si {doc}

        Returns a copy of the current `Quantity` instance with SI units. The
        value of the resulting object will be scaled.
        

## Quantity.cgs {doc}

        Returns a copy of the current `Quantity` instance with CGS units. The
        value of the resulting object will be scaled.
        

## Quantity.isscalar {doc}

        True if the `value` of this quantity is a scalar, or False if it
        is an array-like object.

        .. note::
            This is subtly different from `numpy.isscalar` in that
            `numpy.isscalar` returns False for a zero-dimensional array
            (e.g. ``np.array(1)``), while this is True for quantities,
            since quantities cannot represent true numpy scalars.
        

## Quantity._include_easy_conversion_members {lead}
This flag controls whether convenience conversion members, such
as `q.m` equivalent to `q.to_value(u.m)` are available.  This is
not turned on on Quantity itself, but is on some subclasses of
Quantity, such as `astropy.coordinates.Angle`.

## Quantity.__dir__ {doc}

        Quantities are able to directly convert to other units that
        have the same physical type.  This function is implemented in
        order to make autocompletion still work correctly in IPython.
        

## Quantity.__getattr__ {doc}

        Quantities are able to directly convert to other units that
        have the same physical type.
        

## Quantity.__eq__ {lead}
Equality (return False if units do not match) needs to be handled
explicitly for numpy >=1.9, since it no longer traps errors.

## Quantity.__eq__#try/try/except:DeprecationWarning/return {lead}
We treat the DeprecationWarning separately, since it may
mask another Exception.  But we do not want to just use
np.equal, since super's __eq__ treats recarrays correctly.

## Quantity.__mul__ {lead}
Arithmetic operations

## Quantity.__mul__ {doc}
 Multiplication between `Quantity` objects and other objects.

## Quantity.__mul__#if:isinstance(other, (UnitBase, str))/try/except:UnitsError {trail}
let other try to deal with it

## Quantity.__imul__ {doc}
In-place multiplication between `Quantity` objects and others.

## Quantity.__rmul__ {doc}
 Right Multiplication between `Quantity` objects and other
        objects.
        

## Quantity.__truediv__ {doc}
 Division between `Quantity` objects and other objects.

## Quantity.__truediv__#if:isinstance(other, (UnitBase, str))/try/except:UnitsError {trail}
let other try to deal with it

## Quantity.__itruediv__ {doc}
Inplace division between `Quantity` objects and other objects.

## Quantity.__rtruediv__ {doc}
 Right Division between `Quantity` objects and other objects.

## Quantity.__div__ {doc}
 Division between `Quantity` objects. 

## Quantity.__idiv__ {doc}
 Division between `Quantity` objects. 

## Quantity.__rdiv__ {doc}
 Division between `Quantity` objects. 

## Quantity#if:not hasattr(np, 'divmod') {trail}
NUMPY_LT_1_13

## Quantity.__divmod__ {lead}
In numpy 1.13, divmod goes via a ufunc and thus works without change.

## Quantity.__pow__#if:isinstance(other, Fraction)/return {lead}
Avoid getting object arrays by raising the value to a Fraction.

## Quantity.__matmul__ {lead}
For Py>=3.5

## Quantity.__pos__~1 {lead}
Pre-numpy 1.13, there was no np.positive ufunc and the copy done
by ndarray did not properly work for scalar quantities.

## Quantity.__pos__~1 {doc}
Plus the quantity.

## Quantity.__pos__~2 {lead}
In numpy 1.13, a np.positive ufunc exists, but ndarray.__pos__
does not yet go through it, so we still need to define it, to allow
subclasses to override it inside __array_ufunc__.
Presumably, this can eventually be removed.

## Quantity.__pos__~2 {doc}
Plus the quantity.

## Quantity.__hash__ {lead}
other overrides of special functions

## Quantity.__iter__.quantity_iter {lead}
Otherwise return a generator

## Quantity.__getitem__#try/except:IndexError/if:self.isscalar {lead}
We want zero-dimensional Quantity objects to behave like scalars,
so they should raise a TypeError rather than an IndexError.

## Quantity.__getitem__#if:type(out) is not type(self) {lead}
For single elements, ndarray.__getitem__ returns scalars; these
need a new view as a Quantity.

## Quantity.__setitem__#if:not self.isscalar and 'info' in self.__dict__ {lead}
update indices in info if the info property has been accessed
(in which case 'info' in self.__dict__ is True; this is guaranteed
to be the case if we're part of a table).

## Quantity.__bool__ {lead}
__contains__ is OK

## Quantity.__bool__ {doc}
Quantities should always be treated as non-False; there is too much
        potential for ambiguity otherwise.
        

## Quantity.__float__ {lead}
Numerical types

## Quantity.__index__#try {lead}
for indices, we do not want to mess around with scaling at all,
so unlike for float, int, we insist here on unscaled dimensionless

## Quantity.__str__ {lead}
Display
TODO: we may want to add a hook for dimensionless quantities?

## Quantity._repr_latex_ {doc}

        Generate a latex representation of the quantity and its unit.

        The behavior of this function can be altered via the
        `numpy.set_printoptions` function and its various keywords.  The
        exception to this is the ``threshold`` keyword, which is controlled via
        the ``[units.quantity]`` configuration item ``latex_array_threshold``.
        This is treated separately because the numpy default of 1000 is too big
        for most browsers to handle.

        Returns
        -------
        lstr
            A LaTeX string with the contents of this Quantity
        

## Quantity._repr_latex_#assign:pops {lead}
need to do try/finally because "threshold" cannot be overridden
with array2string

## Quantity._repr_latex_#try/if:NUMPY_LT_1_14 {lead}
the view is needed for the scalar case - value might be float

## Quantity._repr_latex_#try/if:NUMPY_LT_1_14 {trail}
style deprecated in 1.14

## Quantity._repr_latex_#assign:latex_unit {lead~1}
Format unit
[1:-1] strips the '$' on either side needed for math mode

## Quantity._repr_latex_#assign:latex_unit {lead~2}
note this is unicode

## Quantity.__format__ {doc}

        Format quantities using the new-style python formatting codes
        as specifiers for the number.

        If the format specifier correctly applies itself to the value,
        then it is used to format only the value. If it cannot be
        applied to the value, then it is applied to the whole string.

        

## Quantity.decompose {doc}

        Generates a new `Quantity` with the units
        decomposed. Decomposed units have only irreducible units in
        them (see `astropy.units.UnitBase.decompose`).

        Parameters
        ----------
        bases : sequence of UnitBase, optional
            The bases to decompose into.  When not provided,
            decomposes down to any irreducible units.  When provided,
            the decomposed result will only contain the given units.
            This will raises a `~astropy.units.UnitsError` if it's not possible
            to do so.

        Returns
        -------
        newq : `~astropy.units.Quantity`
            A new object equal to this quantity with units decomposed.
        

## Quantity._decompose {doc}

        Generates a new `Quantity` with the units decomposed. Decomposed
        units have only irreducible units in them (see
        `astropy.units.UnitBase.decompose`).

        Parameters
        ----------
        allowscaledunits : bool
            If True, the resulting `Quantity` may have a scale factor
            associated with it.  If False, any scaling in the unit will
            be subsumed into the value of the resulting `Quantity`

        bases : sequence of UnitBase, optional
            The bases to decompose into.  When not provided,
            decomposes down to any irreducible units.  When provided,
            the decomposed result will only contain the given units.
            This will raises a `~astropy.units.UnitsError` if it's not possible
            to do so.

        Returns
        -------
        newq : `~astropy.units.Quantity`
            A new object equal to this quantity with units decomposed.

        

## Quantity._decompose#if:not allowscaledunits and hasattr(new_unit, 'scale') {lead}
Be careful here because self.value usually is a view of self;
be sure that the original value is not being modified.

## Quantity.item {lead}
These functions need to be overridden to take into account the units
Array conversion
http://docs.scipy.org/doc/numpy/reference/arrays.ndarray.html#array-conversion

## Quantity._to_own_unit#try/except:AttributeError/try {lead}
We're not a Quantity, so let's try a more general conversion.
Plain arrays will be converted to dimensionless in the process,
but anything with a unit attribute will use that.

## Quantity._to_own_unit#try/except:AttributeError/try/except:UnitsError/if:not hasattr(value, 'unit') and can_have_arbitrary_unit(value) {lead}
last chance: if this was not something with a unit
and is all 0, inf, or nan, we treat it as arbitrary unit.

## Quantity.fill {lead}
astype, byteswap, copy, view, getfield, setflags OK as is

## Quantity.flat~1#decorator:property {lead}
Shape manipulation: resize cannot be done (does not own data), but
shape, transpose, swapaxes, flatten, ravel, squeeze all OK.  Only
the flat iterator needs to be overwritten, otherwise single items are
returned as numbers.

## Quantity.flat~1 {doc}
A 1-D iterator over the Quantity array.

        This returns a ``QuantityIterator`` instance, which behaves the same
        as the `~numpy.flatiter` instance returned by `~numpy.ndarray.flat`,
        and is similar to, but not a subclass of, Python's built-in iterator
        object.
        

## Quantity.put {lead}
Item selection and manipulation
take, repeat, sort, compress, diagonal OK

## Quantity.argsort {lead}
ensure we do not return indices as quantities

## Quantity.searchsorted#return/arg:*args {trail}
avoid numpy 1.6 problem

## Quantity._wrap_function {lead}
Calculation -- override ndarray methods to take into account units.
We use the corresponding numpy functions to evaluate the results, since
the methods do not always allow calling with keyword arguments.
For instance, np.array([0.,2.]).clip(a_min=0., a_max=1.) gives
TypeError: 'a_max' is an invalid keyword argument for this function.

## Quantity._wrap_function {doc}
Wrap a numpy function that processes self, returning a Quantity.

        Parameters
        ----------
        function : callable
            Numpy function to wrap.
        args : positional arguments
            Any positional arguments to the function beyond the first argument
            (which will be set to ``self``).
        kwargs : keyword arguments
            Keyword arguments to the function.

        If present, the following arguments are treated specially:

        unit : `~astropy.units.Unit`
            Unit of the output result.  If not given, the unit of ``self``.
        out : `~astropy.units.Quantity`
            A Quantity instance in which to store the output.

        Notes
        -----
        Output should always be assigned via a keyword argument, otherwise
        no proper account of the unit is taken.

        Returns
        -------
        out : `~astropy.units.Quantity`
            Result of the function call, with the unit set properly.
        

## Quantity._wrap_function#assign:args {lead}
Ensure we don't loop back by turning any Quantity into array views.

## Quantity._wrap_function#if:out is not None/assign:arrays {lead}
If pre-allocated output is used, check it is suitable.
This also returns array view, to ensure we don't loop back.

## Quantity._wrap_function#assign:result {lead}
Apply the function and turn it back into a Quantity.

## Quantity.all {lead}
Calculation: override methods that do not make sense.

## Quantity.diff {lead}
Calculation: numpy functions that can be overridden with methods.

## SpecificTypeQuantity {doc}
Superclass for Quantities of specific physical type.

    Subclasses of these work just like :class:`~astropy.units.Quantity`, except
    that they are for specific physical types (and may have methods that are
    only appropriate for that type).  Astropy examples are
    :class:`~astropy.coordinates.Angle` and
    :class:`~astropy.coordinates.Distance`

    At a minimum, subclasses should set ``_equivalent_unit`` to the unit
    associated with the physical type.
    

## SpecificTypeQuantity._equivalent_unit {lead}
The unit for the specific physical type.  Instances can only be created
with units that are equivalent to this.

## SpecificTypeQuantity._unit {lead}
The default unit used for views.  Even with `None`, views of arrays
without units are possible, but will have an uninitalized unit.

## SpecificTypeQuantity._default_unit {lead}
Default unit for initialization through the constructor.

## SpecificTypeQuantity.__array_priority__ {lead}
ensure that we get precedence over our superclass.
