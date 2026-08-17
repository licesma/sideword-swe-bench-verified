---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module defines the `Quantity` object, which represents a number with some
associated units. `Quantity` objects support operations like ordinary numbers,
but will deal with unit conversions internally.


## <module>#import:numbers {lead}
STDLIB

## <module>#import:numpy {lead}
THIRD PARTY

## <module>#import:astropy {lead}
LOCAL

## __doctest_skip__ {lead}
We don't want to run doctests in the docstrings we inherit from Numpy

## Conf {doc}

    Configuration parameters for Quantity.
    

## QuantityIterator {doc}

    Flat iterator object to iterate over Quantities.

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

## QuantityIterator.base#decorator:property {lead}
\### properties and methods to match `numpy.ndarray.flatiter` ####

## QuantityIterator.base {doc}
A reference to the array that is iterated over.

## QuantityIterator.coords {doc}
An N-dimensional tuple of current coordinates.

## QuantityIterator.index {doc}
Current flat index into the array.

## QuantityIterator.copy {doc}
Get a copy of the iterator as a 1-D array.

## QuantityInfoBase.attrs_from_parent {lead}
This is on a base class rather than QuantityInfo directly, so that
it can be used for EarthLocationInfo yet make clear that that class
should not be considered a typical Quantity subclass by Table.

## QuantityInfoBase.attrs_from_parent#item:"dtype" {trail}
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
        col : `~astropy.units.Quantity` (or subclass)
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

## QuantityInfo.get_sortable_arrays {doc}

        Return a list of arrays which can be lexically sorted to represent
        the order of the parent column.

        For Quantity this is just the quantity itself.


        Returns
        -------
        arrays : list of ndarray
        

## Quantity {doc}
A `~astropy.units.Quantity` represents a number with some associated unit.

    See also: https://docs.astropy.org/en/stable/units/quantity.html

    Parameters
    ----------
    value : number, `~numpy.ndarray`, `~astropy.units.Quantity` (sequence), or str
        The numerical value of this quantity in the units given by unit.  If a
        `Quantity` or sequence of them (or any other valid object with a
        ``unit`` attribute), creates a new `Quantity` object, converting to
        `unit` units as needed.  If a string, it is converted to a number or
        `Quantity`, depending on whether a unit is present.

    unit : unit-like
        An object that represents the unit associated with the input value.
        Must be an `~astropy.units.UnitBase` object or a string parseable by
        the :mod:`~astropy.units` package.

    dtype : ~numpy.dtype, optional
        The dtype of the resulting Numpy array or scalar that will
        hold the value.  If not provided, it is determined from the input,
        except that any integer and (non-Quantity) object inputs are converted
        to float by default.
        If `None`, the normal `numpy.dtype` introspection is used, e.g.
        preventing upcasting of integers.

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
        should have.  Ones will be prepended to the shape as needed to meet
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
    :class:`~astropy.units.Unit`. See https://docs.astropy.org/en/latest/units/

    Unless the ``dtype`` argument is explicitly specified, integer
    or (non-Quantity) object inputs are converted to `float` by default.
    

## Quantity._equivalencies {lead}
Need to set a class-level default for _equivalencies, or
Constants can not initialize properly

## Quantity._default_unit {lead}
Default unit for initialization; can be overridden by subclasses,
possibly to `None` to indicate there is no default unit.

## Quantity._unit {lead}
Ensures views have an undefined unit.

## Quantity.__class_getitem__#import:._typing {lead}
LOCAL

## Quantity.__class_getitem__#if:isinstance(unit_shape_dtype, tuple) {lead}
process whether [unit] or [unit, shape, ptype]

## Quantity.__class_getitem__#if:isinstance(unit_shape_dtype, tuple) {trail}
unit, shape, dtype

## Quantity.__class_getitem__#if:isinstance(unit_shape_dtype, tuple)/else {trail}
just unit

## Quantity.__class_getitem__#try {lead}
Allowed unit/physical types. Errors if neither.

## Quantity.__class_getitem__#try/except:(TypeError, ValueError)/try/except:(TypeError, ValueError, KeyError) {trail}
KeyError for Enum

## Quantity.__class_getitem__#if:not HAS_ANNOTATED {lead}
Allow to sort of work for python 3.8- / no typing_extensions
instead of bailing out, return the unit for `quantity_input`

## Quantity.__class_getitem__#return {lead}
Quantity does not (yet) properly extend the NumPy generics types,
introduced in numpy v1.22+, instead just including the unit info as
metadata using Annotated.
TODO: ensure we do interact with NDArray.__class_getitem__.

## Quantity.__new__#if:unit is not None/assign:unit {lead}
convert unit first, to avoid multiple string->unit conversions

## Quantity.__new__#assign:float_default {lead}
inexact -> upcast to float dtype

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

## Quantity.__new__#if:not isinstance(value, np.ndarray)/if:isinstance(value, str)/elif:isiterable(value) and len(value) > 0/if:all(isinstance(v, Quantity) for v in value) {lead}
Iterables like lists and tuples.

## Quantity.__new__#if:not isinstance(value, np.ndarray)/if:isinstance(value, str)/elif:isiterable(value) and len(value) > 0/if:all(isinstance(v, Quantity) for v in value)/if:unit is None {lead}
If a list/tuple containing only quantities, convert all
to the same unit.

## Quantity.__new__#if:not isinstance(value, np.ndarray)/if:isinstance(value, str)/elif:isiterable(value) and len(value) > 0/if:all(isinstance(v, Quantity) for v in value)/assign:value_unit {trail}
signal below that conversion has been done

## Quantity.__new__#if:not isinstance(value, np.ndarray)/if:isinstance(value, str)/elif:isiterable(value) and len(value) > 0/if:all(isinstance(v, Quantity) for v in value)/elif:dtype is None and not hasattr(value, "dtype") and isinstance(unit, StructuredUnit)/assign:dtype {lead}
Special case for list/tuple of values and a structured unit:
``np.array(value, dtype=None)`` would treat tuples as lower
levels of the array, rather than as elements of a structured
array, so we use the structure of the unit to help infer the
structured dtype of the value.

## Quantity.__new__#if:value_unit is None/assign:value_unit {lead}
If the value has a `unit` attribute and if not None
(for Columns with uninitialized unit), treat it like a quantity.

## Quantity.__new__#if:value_unit is None/if:value_unit is None/if:unit is None {lead}
Default to dimensionless for no (initialized) unit attribute.

## Quantity.__new__#if:value_unit is None/if:value_unit is None/assign:value_unit {trail}
signal below that no conversion is needed

## Quantity.__new__#if:value_unit is None/if:value_unit is None/else/if:unit is None/elif:unit is not value_unit/assign:copy {trail}
copy will be made in conversion at end

## Quantity.__new__#if:using_default_unit and value.dtype.names is not None {lead}
For no-user-input unit, make sure the constructed unit matches the
structure of the data.

## Quantity.__new__#if:value.dtype.kind in "OSU" and not ( value.dtype.kind == "O" and isinstance(value.item(0), numbers.Number) ) {lead}
check that array contains numbers or long int objects

## Quantity.__new__#if:float_default and value.dtype.kind in "iuO" {lead}
by default, cast any integer, boolean, etc., to float

## Quantity.__new__#if:subok {lead}
if we allow subclasses, allow a class from the unit.

## Quantity.__new__#if:unit is value_unit/else/return {lead}
here we had non-Quantity input that had a "unit" attribute
with a unit different from the desired one.  So, convert.

## Quantity.__array_finalize__#assign:super_array_finalize {lead}
Check whether super().__array_finalize should be called
(sadly, ndarray.__array_finalize__ is None; we cannot be sure
what is above us).

## Quantity.__array_finalize__#if:obj is None or obj.__class__ is np.ndarray {lead}
If we're a new object or viewing an ndarray, nothing has to be done.

## Quantity.__array_finalize__#if:self._unit is None {lead}
Copy over the unit and possibly info.  Note that the only way the
unit can already be set is if one enters via _new_view(), where the
unit is often different from that of self, and where propagation of
info is not always desirable.

## Quantity.__array_finalize__#if:self._unit is None/if:"info" in obj.__dict__ {lead}
Copy info if the original had `info` defined.  Because of the way the
DataInfo works, `'info' in obj.__dict__` is False until the
`info` attribute is accessed or set.

## Quantity.__array_wrap__#if:context is None/return {lead}
Methods like .squeeze() created a new `ndarray` and then call
__array_wrap__ to turn the array into self's subclass.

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
        result : `~astropy.units.Quantity` or `NotImplemented`
            Results of the ufunc, with the unit set properly.
        

## Quantity.__array_ufunc__#try {lead}
Determine required conversion functions -- to bring the unit of the
input to that expected (e.g., radian for np.sin), or to get
consistent units between two inputs (e.g., in np.add) --
and the unit of the result (or tuple of units for nout > 1).

## Quantity.__array_ufunc__#try/if:out is not None {lead}
Avoid loop back by turning any Quantity output into array views.

## Quantity.__array_ufunc__#try/if:out is not None/if:function.nout == 1 {lead}
If pre-allocated output is used, check it is suitable.
This also returns array view, to ensure we don't loop back.

## Quantity.__array_ufunc__#try/if:out is not None/assign:kwargs["out"] {lead}
Ensure output argument remains a tuple.

## Quantity.__array_ufunc__#try/if:method == "reduce" and "initial" in kwargs and unit is not None/assign:kwargs["initial"] {lead}
Special-case for initial argument for reductions like
np.add.reduce.  This should be converted to the output unit as
well, which is typically the same as the input unit (but can
in principle be different: unitless for np.equal, radian
for np.arctan2, though those are not necessarily useful!)

## Quantity.__array_ufunc__#try/assign:arrays {lead}
Same for inputs, but here also convert if necessary.

## Quantity.__array_ufunc__#try/assign:result {lead}
Call our superclass's __array_ufunc__

## Quantity.__array_ufunc__#try/if:unit is None or result is None or result is NotImplemented {lead}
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
        result : ndarray or tuple thereof
            Array(s) which need to be turned into quantity.
        unit : `~astropy.units.Unit`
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

## Quantity._result_as_quantity#if:out is None/elif:isinstance(out, Quantity)/call:out._set_unit {lead}
For given Quantity output, just set the unit. We know the unit
is not None and the output is of the correct Quantity subclass,
as it was passed through check_output.
(We cannot do this unconditionally, though, since it is possible
for out to be ndarray and the unit to be dimensionless.)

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
            - `~astropy.units.Quantity` subclass
            - bool: True if subclasses of the given class are ok
        

## Quantity._new_view {doc}
Create a Quantity view of some array-like input, and set the unit.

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

        unit : unit-like, optional
            The unit of the resulting object.  It is used to select a
            subclass, and explicitly assigned to the view if given.
            If not given, the subclass and unit will be that of ``self``.

        propagate_info : bool, optional
            Whether to transfer ``info`` if present.  Default: `True`, as
            appropriate for, e.g., unit conversions or slicing, where the
            nature of the object does not change.

        Returns
        -------
        view : `~astropy.units.Quantity` subclass

        

## Quantity._new_view#if:unit is None {lead}
Determine the unit and quantity subclass that we need for the view.

## Quantity._new_view#if:unit is None/elif:unit is self.unit and self.__class__ is Quantity/assign:quantity_subclass {lead}
The second part is because we should not presume what other
classes want to do for the same unit.  E.g., Constant will
always want to fall back to Quantity, and relies on going
through `__quantity_subclass__`.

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
        initializer, in ``__imul__`` and ``__itruediv__`` for in-place
        multiplication and division by another unit, as well as in
        ``__array_finalize__`` for wrapping up views.  For Quantity, it just
        sets the unit, but subclasses can override it to check that, e.g.,
        a unit is consistent.
        

## Quantity._set_unit#if:not isinstance(unit, UnitBase)/if:isinstance(self._unit, StructuredUnit) or isinstance( unit, StructuredUnit )/else/assign:unit {lead}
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

## Quantity._to_value#if:not self.dtype.names or isinstance(self.unit, StructuredUnit)/return {lead}
Standard path, let unit to do work.

## Quantity._to_value#if:not self.dtype.names or isinstance(self.unit, StructuredUnit)/else/assign:result {lead}
The .to() method of a simple unit cannot convert a structured
dtype, so we work around it, by recursing.
TODO: deprecate this?
Convert simple to Structured on initialization?

## Quantity.to {doc}

        Return a new `~astropy.units.Quantity` object with the specified unit.

        Parameters
        ----------
        unit : unit-like
            An object that represents the unit to convert to. Must be
            an `~astropy.units.UnitBase` object or a string parseable
            by the `~astropy.units` package.

        equivalencies : list of tuple
            A list of equivalence pairs to try if the units are not
            directly convertible.  See :ref:`astropy:unit_equivalencies`.
            If not provided or ``[]``, class default equivalencies will be used
            (none for `~astropy.units.Quantity`, but may be set for subclasses)
            If `None`, no equivalencies will be applied at all, not even any
            set globally or within a context.

        copy : bool, optional
            If `True` (default), then the value is copied.  Otherwise, a copy
            will only be made if necessary.

        See Also
        --------
        to_value : get the numerical value in a given unit.
        

## Quantity.to#assign:unit {lead}
We don't use `to_value` below since we always want to make a copy
and don't want to slow down this method (esp. the scalar case).

## Quantity.to#if:copy/assign:value {lead}
Avoid using to_value to ensure that we make a copy. We also
don't want to slow down this method (esp. the scalar case).

## Quantity.to#if:copy/else/assign:value {lead}
to_value only copies if necessary

## Quantity.to_value {doc}

        The numerical value, possibly in a different unit.

        Parameters
        ----------
        unit : unit-like, optional
            The unit in which the value should be given. If not given or `None`,
            use the current unit.

        equivalencies : list of tuple, optional
            A list of equivalence pairs to try if the units are not directly
            convertible (see :ref:`astropy:unit_equivalencies`). If not provided
            or ``[]``, class default equivalencies will be used (none for
            `~astropy.units.Quantity`, but may be set for subclasses).
            If `None`, no equivalencies will be applied at all, not even any
            set globally or within a context.

        Returns
        -------
        value : ndarray or scalar
            The value in the units specified. For arrays, this will be a view
            of the data if no unit conversion was necessary.

        See Also
        --------
        to : Get a new instance in a different unit.
        

## Quantity.to_value#if:unit is None or unit is self.unit/elif:not self.dtype.names/assign:unit {lead}
For non-structured, we attempt a short-cut, where we just get
the scale.  If that is 1, we do not have to do anything.

## Quantity.to_value#if:unit is None or unit is self.unit/elif:not self.dtype.names/try {lead}
We want a view if the unit does not change.  One could check
with "==", but that calculates the scale that we need anyway.
TODO: would be better for `unit.to` to have an in-place flag.

## Quantity.to_value#if:unit is None or unit is self.unit/elif:not self.dtype.names/try/except:Exception/assign:value {lead}
Short-cut failed; try default (maybe equivalencies help).

## Quantity.to_value#if:unit is None or unit is self.unit/elif:not self.dtype.names/try/else/if:not is_effectively_unity(scale)/assign:value {lead}
not in-place!

## Quantity.to_value#if:unit is None or unit is self.unit/else/assign:value {lead}
For structured arrays, we go the default route.

## Quantity.to_value#return {lead}
Index with empty tuple to decay array scalars in to numpy scalars.

## Quantity.unit {doc}

        A `~astropy.units.UnitBase` object representing the unit of this
        quantity.
        

## Quantity.equivalencies {doc}

        A list of equivalencies that will be applied by default during
        unit conversions.
        

## Quantity._recursively_apply {doc}
Apply function recursively to every field.

        Returns a copy with the result.
        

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
Equality needs to be handled explicitly as ndarray.__eq__ gives
DeprecationWarnings on any error, which is distracting, and does not
deal well with structured arrays (nor does the ufunc).

## Quantity.__lshift__ {lead}
Unit conversion operator (<<).

## Quantity.__ilshift__#try~1/except:UnitTypeError/return {trail}
try other.__rlshift__(self)

## Quantity.__ilshift__#try~2/except:UnitConversionError {trail}
incompatible, or requires an Equivalency

## Quantity.__ilshift__#try~2/except:AttributeError {trail}
StructuredUnit does not have `_to`

## Quantity.__ilshift__#try~2/except:AttributeError/return {lead}
In principle, in-place might be possible.

## Quantity.__ilshift__#try~3/assign:view {trail}
operates on view

## Quantity.__ilshift__#try~3/except:TypeError/return {lead}
The error is `numpy.core._exceptions._UFuncOutputCastingError`,
which inherits from `TypeError`.

## Quantity.__rrshift__ {lead}
Give warning for other >> self, since probably other << self was meant.

## Quantity.__rshift__ {lead}
Also define __rshift__ and __irshift__ so we override default ndarray
behaviour, but instead of emitting a warning here, let it be done by
other (which likely is a unit if this was a mistake).

## Quantity.__mul__ {lead}
Arithmetic operations

## Quantity.__mul__ {doc}
Multiplication between `Quantity` objects and other objects.

## Quantity.__mul__#if:isinstance(other, (UnitBase, str))/try/except:UnitsError {trail}
let other try to deal with it

## Quantity.__imul__ {doc}
In-place multiplication between `Quantity` objects and others.

## Quantity.__rmul__ {doc}

        Right Multiplication between `Quantity` objects and other objects.
        

## Quantity.__truediv__ {doc}
Division between `Quantity` objects and other objects.

## Quantity.__truediv__#if:isinstance(other, (UnitBase, str))/try/except:UnitsError {trail}
let other try to deal with it

## Quantity.__itruediv__ {doc}
Inplace division between `Quantity` objects and other objects.

## Quantity.__rtruediv__ {doc}
Right Division between `Quantity` objects and other objects.

## Quantity.__pow__#if:isinstance(other, Fraction)/return {lead}
Avoid getting object arrays by raising the value to a Fraction.

## Quantity.__hash__ {lead}
other overrides of special functions

## Quantity.__iter__.quantity_iter {lead}
Otherwise return a generator

## Quantity.__getitem__#try/except:IndexError/if:self.isscalar {lead}
We want zero-dimensional Quantity objects to behave like scalars,
so they should raise a TypeError rather than an IndexError.

## Quantity.__getitem__#if:not isinstance(out, np.ndarray) {lead}
For single elements, ndarray.__getitem__ returns scalars; these
need a new view as a Quantity.

## Quantity.__setitem__#if:isinstance(i, str)/assign:self[i][...] {lead}
Indexing will cause a different unit, so by doing this in
two steps we effectively try with the right unit.

## Quantity.__setitem__#if:not self.isscalar and "info" in self.__dict__ {lead}
update indices in info if the info property has been accessed
(in which case 'info' in self.__dict__ is True; this is guaranteed
to be the case if we're part of a table).

## Quantity.__bool__ {lead}
__contains__ is OK

## Quantity.__bool__ {doc}
This method raises ValueError, since truthiness of quantities is ambiguous,
        especially for logarithmic units and temperatures. Use explicit comparisons.
        

## Quantity.__float__ {lead}
Numerical types

## Quantity.__index__#try {lead}
for indices, we do not want to mess around with scaling at all,
so unlike for float, int, we insist here on unscaled dimensionless

## Quantity._unitstr#decorator:property {lead}
TODO: we may want to add a hook for dimensionless quantities?

## Quantity.to_string {doc}

        Generate a string representation of the quantity and its unit.

        The behavior of this function can be altered via the
        `numpy.set_printoptions` function and its various keywords.  The
        exception to this is the ``threshold`` keyword, which is controlled via
        the ``[units.quantity]`` configuration item ``latex_array_threshold``.
        This is treated separately because the numpy default of 1000 is too big
        for most browsers to handle.

        Parameters
        ----------
        unit : unit-like, optional
            Specifies the unit.  If not provided,
            the unit used to initialize the quantity will be used.

        precision : number, optional
            The level of decimal precision. If `None`, or not provided,
            it will be determined from NumPy print options.

        format : str, optional
            The format of the result. If not provided, an unadorned
            string is returned. Supported values are:

            - 'latex': Return a LaTeX-formatted string

            - 'latex_inline': Return a LaTeX-formatted string that uses
              negative exponents instead of fractions

        subfmt : str, optional
            Subformat of the result. For the moment, only used for
            ``format='latex'`` and ``format='latex_inline'``. Supported
            values are:

            - 'inline': Use ``$ ... $`` as delimiters.

            - 'display': Use ``$\\displaystyle ... $`` as delimiters.

        Returns
        -------
        str
            A string with the contents of this Quantity
        

## Quantity.to_string#if:format not in formats/elif:format is None/if:precision is None/return {lead}
Use default formatting settings

## Quantity.to_string#if:format not in formats/elif:format is None/if:precision is None/else/return {lead}
np.array2string properly formats arrays as well as scalars

## Quantity.to_string#assign:pops {lead~1}
else, for the moment we assume format="latex" or "latex_inline".

## Quantity.to_string#assign:pops {lead~2}
Set the precision if set, otherwise use numpy default

## Quantity.to_string#assign:latex_value~1 {lead}
The view is needed for the scalar case - self.value might be float.

## Quantity.to_string#if:self.unit is None {lead}
Format unit
[1:-1] strips the '$' on either side needed for math mode

## Quantity.to_string#if:self.unit is None/elif:format == "latex"/assign:latex_unit {trail}
note this is unicode

## Quantity._repr_latex_ {doc}

        Generate a latex representation of the quantity and its unit.

        Returns
        -------
        lstr
            A LaTeX string with the contents of this Quantity
        

## Quantity._repr_latex_#return {lead}
NOTE: This should change to display format in a future release

## Quantity.__format__#try/except:ValueError/if:format_spec in Base.registry {lead}
We might have a unit format not implemented in `to_string()`.

## Quantity.__format__#try/except:ValueError/try {lead}
Can the value be formatted on its own?

## Quantity.__format__#try/except:ValueError/try/except:ValueError/return {lead}
Format the whole thing as a single string.

## Quantity.decompose {doc}

        Generates a new `Quantity` with the units
        decomposed. Decomposed units have only irreducible units in
        them (see `astropy.units.UnitBase.decompose`).

        Parameters
        ----------
        bases : sequence of `~astropy.units.UnitBase`, optional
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

        

## Quantity._decompose#if:not allowscaledunits and hasattr(new_unit, "scale") {lead}
Be careful here because self.value usually is a view of self;
be sure that the original value is not being modified.

## Quantity.item {lead}
These functions need to be overridden to take into account the units
Array conversion
https://numpy.org/doc/stable/reference/arrays.ndarray.html#array-conversion

## Quantity.item {doc}
Copy an element of an array to a scalar Quantity and return it.

        Like :meth:`~numpy.ndarray.item` except that it always
        returns a `Quantity`, not a Python scalar.

        

## Quantity._to_own_unit {doc}
Convert value to one's own unit (or that given).

        Here, non-quantities are treated as dimensionless, and care is taken
        for values of 0, infinity or nan, which are allowed to have any unit.

        Parameters
        ----------
        value : anything convertible to `~astropy.units.Quantity`
            The value to be converted to the requested unit.
        check_precision : bool
            Whether to forbid conversion of float to integer if that changes
            the input number.  Default: `True`.
        unit : `~astropy.units.Unit` or None
            The unit to convert to.  By default, the unit of ``self``.

        Returns
        -------
        value : number or `~numpy.ndarray`
            In the requested units.

        

## Quantity._to_own_unit#try/except:AttributeError/if:value is np.ma.masked or ( value is np.ma.masked_print_option and self.dtype.kind == "O" ) {lead}
We're not a Quantity.
First remove two special cases (with a fast test):
1) Maybe masked printing? MaskedArray with quantities does not
work very well, but no reason to break even repr and str.
2) np.ma.masked? useful if we're a MaskedQuantity.

## Quantity._to_own_unit#try/except:AttributeError/try {lead}
Now, let's try a more general conversion.
Plain arrays will be converted to dimensionless in the process,
but anything with a unit attribute will use that.

## Quantity._to_own_unit#try/except:AttributeError/try/except:UnitsError/if:not hasattr(value, "unit") and can_have_arbitrary_unit( as_quantity.value ) {lead}
last chance: if this was not something with a unit
and is all 0, inf, or nan, we treat it as arbitrary unit.

## Quantity._to_own_unit#if:self.dtype.kind == "i" and check_precision/assign:_value {lead}
If, e.g., we are casting float to int, we want to fail if
precision is lost, but let things pass if it works.

## Quantity._to_own_unit#if:self.dtype.names {lead}
Setting names to ensure things like equality work (note that
above will have failed already if units did not match).

## Quantity.tostring {doc}
Not implemented, use ``.value.tostring()`` instead.

## Quantity.tobytes {doc}
Not implemented, use ``.value.tobytes()`` instead.

## Quantity.tofile {doc}
Not implemented, use ``.value.tofile()`` instead.

## Quantity.dump {doc}
Not implemented, use ``.value.dump()`` instead.

## Quantity.dumps {doc}
Not implemented, use ``.value.dumps()`` instead.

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
        

## Quantity.take {lead}
Item selection and manipulation
repeat, sort, compress, diagonal OK

## Quantity.take#if:type(out) is not type(self) {lead}
For single elements, ndarray.take returns scalars; these
need a new view as a Quantity.

## Quantity.argsort {lead}
ensure we do not return indices as quantities

## Quantity.searchsorted#return {trail}
avoid numpy 1.6 problem

## Quantity.__array_function__ {doc}
Wrap numpy functions, taking care of units.

        Parameters
        ----------
        function : callable
            Numpy function to wrap
        types : iterable of classes
            Classes that provide an ``__array_function__`` override. Can
            in principle be used to interact with other classes. Below,
            mostly passed on to `~numpy.ndarray`, which can only interact
            with subclasses.
        args : tuple
            Positional arguments provided in the function call.
        kwargs : dict
            Keyword arguments provided in the function call.

        Returns
        -------
        result: `~astropy.units.Quantity`, `~numpy.ndarray`
            As appropriate for the function.  If the function is not
            supported, `NotImplemented` is returned, which will lead to
            a `TypeError` unless another argument overrode the function.

        Raises
        ------
        ~astropy.units.UnitsError
            If operands have incompatible units.
        

## Quantity.__array_function__#if:function in SUBCLASS_SAFE_FUNCTIONS {lead}
A function should be in one of the following sets or dicts:
1. SUBCLASS_SAFE_FUNCTIONS (set), if the numpy implementation
   supports Quantity; we pass on to ndarray.__array_function__.
2. FUNCTION_HELPERS (dict), if the numpy implementation is usable
   after converting quantities to arrays with suitable units,
   and possibly setting units on the result.
3. DISPATCHED_FUNCTIONS (dict), if the function makes sense but
   requires a Quantity-specific implementation.
4. UNSUPPORTED_FUNCTIONS (set), if the function does not make sense.
For now, since we may not yet have complete coverage, if a
function is in none of the above, we simply call the numpy
implementation.

## Quantity.__array_function__#if:function in SUBCLASS_SAFE_FUNCTIONS/elif:function in FUNCTION_HELPERS/assign:result/arg:function {post}
Fall through to return section

## Quantity.__array_function__#if:function in SUBCLASS_SAFE_FUNCTIONS/elif:function in DISPATCHED_FUNCTIONS/try/except:NotImplementedError {post}
Fall through to return section

## Quantity.__array_function__#if:unit is None or result is NotImplemented {lead}
If unit is None, a plain array is expected (e.g., boolean), which
means we're done.
We're also done if the result was NotImplemented, which can happen
if other inputs/outputs override __array_function__;
hopefully, they can then deal with us.

## Quantity._not_implemented_or_raise#if:any( issubclass(t, np.ndarray) and not issubclass(t, Quantity) for t in types ) {lead}
Our function helper or dispatcher found that the function does not
work with Quantity.  In principle, there may be another class that
knows what to do with us, for which we should return NotImplemented.
But if there is ndarray (or a non-Quantity subclass of it) around,
it quite likely coerces, so we should just break.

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
without units are possible, but will have an uninitialized unit.

## SpecificTypeQuantity._default_unit {lead}
Default unit for initialization through the constructor.

## SpecificTypeQuantity.__array_priority__ {lead}
ensure that we get precedence over our superclass.

## isclose {doc}

    Return a boolean array where two arrays are element-wise equal
    within a tolerance.

    Parameters
    ----------
    a, b : array-like or `~astropy.units.Quantity`
        Input values or arrays to compare
    rtol : array-like or `~astropy.units.Quantity`
        The relative tolerance for the comparison, which defaults to
        ``1e-5``.  If ``rtol`` is a :class:`~astropy.units.Quantity`,
        then it must be dimensionless.
    atol : number or `~astropy.units.Quantity`
        The absolute tolerance for the comparison.  The units (or lack
        thereof) of ``a``, ``b``, and ``atol`` must be consistent with
        each other.  If `None`, ``atol`` defaults to zero in the
        appropriate units.
    equal_nan : `bool`
        Whether to compare NaN’s as equal. If `True`, NaNs in ``a`` will
        be considered equal to NaN’s in ``b``.

    Notes
    -----
    This is a :class:`~astropy.units.Quantity`-aware version of
    :func:`numpy.isclose`. However, this differs from the `numpy` function in
    that the default for the absolute tolerance here is zero instead of
    ``atol=1e-8`` in `numpy`, as there is no natural way to set a default
    *absolute* tolerance given two inputs that may have differently scaled
    units.

    Raises
    ------
    `~astropy.units.UnitsError`
        If the dimensions of ``a``, ``b``, or ``atol`` are incompatible,
        or if ``rtol`` is not dimensionless.

    See Also
    --------
    allclose
    

## allclose {doc}

    Whether two arrays are element-wise equal within a tolerance.

    Parameters
    ----------
    a, b : array-like or `~astropy.units.Quantity`
        Input values or arrays to compare
    rtol : array-like or `~astropy.units.Quantity`
        The relative tolerance for the comparison, which defaults to
        ``1e-5``.  If ``rtol`` is a :class:`~astropy.units.Quantity`,
        then it must be dimensionless.
    atol : number or `~astropy.units.Quantity`
        The absolute tolerance for the comparison.  The units (or lack
        thereof) of ``a``, ``b``, and ``atol`` must be consistent with
        each other.  If `None`, ``atol`` defaults to zero in the
        appropriate units.
    equal_nan : `bool`
        Whether to compare NaN’s as equal. If `True`, NaNs in ``a`` will
        be considered equal to NaN’s in ``b``.

    Notes
    -----
    This is a :class:`~astropy.units.Quantity`-aware version of
    :func:`numpy.allclose`. However, this differs from the `numpy` function in
    that the default for the absolute tolerance here is zero instead of
    ``atol=1e-8`` in `numpy`, as there is no natural way to set a default
    *absolute* tolerance given two inputs that may have differently scaled
    units.

    Raises
    ------
    `~astropy.units.UnitsError`
        If the dimensions of ``a``, ``b``, or ``atol`` are incompatible,
        or if ``rtol`` is not dimensionless.

    See Also
    --------
    isclose
    

## _unquantify_allclose_arguments#if:atol is None/assign:atol {lead}
By default, we assume an absolute tolerance of zero in the
appropriate units.  The default value of None for atol is
needed because the units of atol must be consistent with the
units for a and b.
