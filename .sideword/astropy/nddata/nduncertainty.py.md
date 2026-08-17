---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:astropy {lead}
from astropy.utils.compat import ignored

## collapse_to_variance_mapping {lead}
mapping from collapsing operations to the complementary methods used for `to_variance`

## _move_preserved_axes_first#assign:zeroth_axis_after_reshape {lead}
When collapsing an ND array and preserving M axes, move the
preserved axes to the first M axes of the output. For example,
if arr.shape == (6, 5, 4, 3, 2) and we're preserving axes (1, 2),
then the output should have shape (20, 6, 3, 2). Axes 1 and 2 have
shape 5 and 4, so we take their product and put them both in the zeroth
axis.

## _unravel_preserved_axes#if:collapsed_arr.ndim != len(preserve_axes) {lead}
After reshaping an array with _move_preserved_axes_first and collapsing
the result, convert the reshaped first axis back into the shape of each
of the original preserved axes.
For example, if arr.shape == (6, 5, 4, 3, 2) and we're preserving axes (1, 2),
then the output of _move_preserved_axes_first should have shape (20, 6, 3, 2).
This method unravels the first axis in the output *after* a collapse, so the
output with shape (20,) becomes shape (5, 4).

## from_variance_for_mean#if:axis is None/assign:denom {lead}
do operation on all dimensions:

## collapse_from_variance_mapping {lead}
mapping from collapsing operations to the complementary methods used for `from_variance`

## IncompatibleUncertaintiesException {doc}
This exception should be used to indicate cases in which uncertainties
    with two different classes can not be propagated.
    

## MissingDataAssociationException {doc}
This exception should be used to indicate that an uncertainty instance
    has not been associated with a parent `~astropy.nddata.NDData` object.
    

## NDUncertainty {doc}
This is the metaclass for uncertainty classes used with `NDData`.

    Parameters
    ----------
    array : any type, optional
        The array or value (the parameter name is due to historical reasons) of
        the uncertainty. `numpy.ndarray`, `~astropy.units.Quantity` or
        `NDUncertainty` subclasses are recommended.
        If the `array` is `list`-like or `numpy.ndarray`-like it will be cast
        to a plain `numpy.ndarray`.
        Default is ``None``.

    unit : unit-like, optional
        Unit for the uncertainty ``array``. Strings that can be converted to a
        `~astropy.units.Unit` are allowed.
        Default is ``None``.

    copy : `bool`, optional
        Indicates whether to save the `array` as a copy. ``True`` copies it
        before saving, while ``False`` tries to save every parameter as
        reference. Note however that it is not always possible to save the
        input as reference.
        Default is ``True``.

    Raises
    ------
    IncompatibleUncertaintiesException
        If given another `NDUncertainty`-like class as ``array`` if their
        ``uncertainty_type`` is different.
    

## NDUncertainty.__init__#if:isinstance(array, NDUncertainty)/if:array.uncertainty_type != self.uncertainty_type {lead}
Given an NDUncertainty class or subclass check that the type
is the same.

## NDUncertainty.__init__#if:isinstance(array, NDUncertainty)/if:unit is not None and unit != array._unit {lead}
Check if two units are given and take the explicit one then.

## NDUncertainty.__init__#if:isinstance(array, NDUncertainty)/if:unit is not None and unit != array._unit/call:log.info {lead}
TODO : Clarify it (see NDData.init for same problem)?

## NDUncertainty.__init__#if:isinstance(array, NDUncertainty)/elif:isinstance(array, Quantity)/if:unit is not None and array.unit is not None and unit != array.unit {lead}
Check if two units are given and take the explicit one then.

## NDUncertainty.__init__#assign:self.parent_nddata {trail}
no associated NDData - until it is set!

## NDUncertainty.uncertainty_type {doc}
`str` : Short description of the type of uncertainty.

        Defined as abstract property so subclasses *have* to override this.
        

## NDUncertainty.supports_correlated {doc}
`bool` : Supports uncertainty propagation with correlated uncertainties?

        .. versionadded:: 1.2
        

## NDUncertainty.array~1 {doc}
`numpy.ndarray` : the uncertainty's value.

## NDUncertainty.unit~1 {doc}
`~astropy.units.Unit` : The unit of the uncertainty, if any.

## NDUncertainty.unit~2 {doc}

        The unit should be set to a value consistent with the parent NDData
        unit and the uncertainty type.
        

## NDUncertainty.unit~2#if:value is not None/if:self._parent_nddata is not None {lead}
Check the hidden attribute below, not the property. The property
raises an exception if there is no parent_nddata.

## NDUncertainty.unit~2#if:value is not None/if:self._parent_nddata is not None/try/call:self._data_unit_to_uncertainty_unit(parent_unit).to {lead}
Check for consistency with the unit of the parent_nddata

## NDUncertainty.quantity {doc}

        This uncertainty as an `~astropy.units.Quantity` object.
        

## NDUncertainty.parent_nddata~1 {doc}
`NDData` : reference to `NDData` instance with this uncertainty.

        In case the reference is not set uncertainty propagation will not be
        possible since propagation might need the uncertain data besides the
        uncertainty.
        

## NDUncertainty.parent_nddata~1#try/else/if:parent is None/else/if:isinstance(self._parent_nddata, weakref.ref) {lead}
The NDData is saved as weak reference so we must call it
to get the object the reference points to. However because
we have a weak reference here it's possible that the parent
was deleted because its reference count dropped to zero.

## NDUncertainty.parent_nddata~2#if:value is not None and not isinstance(value, weakref.ref)/assign:value {lead}
Save a weak reference on the uncertainty that points to this
instance of NDData. Direct references should NOT be used:
https://github.com/astropy/astropy/pull/4799#discussion_r61236832

## NDUncertainty._parent_nddata {lead}
Set _parent_nddata here and access below with the property because value
is a weakref

## NDUncertainty.parent_nddata~2#if:value is not None {lead}
set uncertainty unit to that of the parent if it was not already set, unless initializing
with empty parent (Value=None)

## NDUncertainty.parent_nddata~2#if:value is not None/assign:parent_data_unit {lead}
this will get the unit for masked quantity input:

## NDUncertainty.parent_nddata~2#if:value is not None/if:parent_unit is None and parent_data_unit is None/elif:self.unit is None and parent_unit is not None/assign:self.unit {lead}
Set the uncertainty's unit to the appropriate value

## NDUncertainty.parent_nddata~2#if:value is not None/if:parent_unit is None and parent_data_unit is None/elif:parent_data_unit is not None/assign:self.unit {lead}
if the parent_nddata object has a unit, use it:

## NDUncertainty.parent_nddata~2#if:value is not None/if:parent_unit is None and parent_data_unit is None/else/assign:unit_from_data {lead}
Check that units of uncertainty are compatible with those of
the parent. If they are, no need to change units of the
uncertainty or the data. If they are not, let the user know.

## NDUncertainty._data_unit_to_uncertainty_unit {doc}

        Subclasses must override this property. It should take in a data unit
        and return the correct unit for the uncertainty given the uncertainty
        type.
        

## NDUncertainty.__repr__#try/except:AttributeError/assign:body {lead}
In case it wasn't possible to use array2string

## NDUncertainty.__getstate__#try {lead}
Because of the weak reference the class wouldn't be picklable.

## NDUncertainty.__getstate__#try/except:MissingDataAssociationException/return {lead}
In case there's no parent

## NDUncertainty.__getitem__ {doc}
Normal slicing on the array, keep the unit and return a reference.

## NDUncertainty.propagate {doc}
Calculate the resulting uncertainty given an operation on the data.

        .. versionadded:: 1.2

        Parameters
        ----------
        operation : callable
            The operation that is performed on the `NDData`. Supported are
            `numpy.add`, `numpy.subtract`, `numpy.multiply` and
            `numpy.true_divide` (or `numpy.divide`).

        other_nddata : `NDData` instance
            The second operand in the arithmetic operation.

        result_data : `~astropy.units.Quantity` or ndarray
            The result of the arithmetic operations on the data.

        correlation : `numpy.ndarray` or number
            The correlation (rho) is defined between the uncertainties in
            sigma_AB = sigma_A * sigma_B * rho. A value of ``0`` means
            uncorrelated operands.

        axis : int or tuple of ints, optional
            Axis over which to perform a collapsing operation.

        Returns
        -------
        resulting_uncertainty : `NDUncertainty` instance
            Another instance of the same `NDUncertainty` subclass containing
            the uncertainty of the result.

        Raises
        ------
        ValueError
            If the ``operation`` is not supported or if correlation is not zero
            but the subclass does not support correlated uncertainties.

        Notes
        -----
        First this method checks if a correlation is given and the subclass
        implements propagation with correlated uncertainties.
        Then the second uncertainty is converted (or an Exception is raised)
        to the same class in order to do the propagation.
        Then the appropriate propagation method is invoked and the result is
        returned.
        

## NDUncertainty.propagate#if:not self.supports_correlated {lead}
Check if the subclass supports correlation

## NDUncertainty.propagate#if:other_nddata is not None/assign:other_uncert {lead}
Get the other uncertainty (and convert it to a matching one)

## NDUncertainty.propagate#if:other_nddata is not None/else/assign:result {lead}
assume this is a collapsing operation:

## NDUncertainty._convert_uncertainty {doc}
Checks if the uncertainties are compatible for propagation.

        Checks if the other uncertainty is `NDUncertainty`-like and if so
        verify that the uncertainty_type is equal. If the latter is not the
        case try returning ``self.__class__(other_uncert)``.

        Parameters
        ----------
        other_uncert : `NDUncertainty` subclass
            The other uncertainty.

        Returns
        -------
        other_uncert : `NDUncertainty` subclass
            but converted to a compatible `NDUncertainty` subclass if
            possible and necessary.

        Raises
        ------
        IncompatibleUncertaintiesException:
            If the other uncertainty cannot be converted to a compatible
            `NDUncertainty` subclass.
        

## NDUncertainty.represent_as {doc}
Convert this uncertainty to a different uncertainty type.

        Parameters
        ----------
        other_uncert : `NDUncertainty` subclass
            The `NDUncertainty` subclass to convert to.

        Returns
        -------
        resulting_uncertainty : `NDUncertainty` instance
            An instance of ``other_uncert`` subclass containing the uncertainty
            converted to the new uncertainty type.

        Raises
        ------
        TypeError
            If either the initial or final subclasses do not support
            conversion, a `TypeError` is raised.
        

## UnknownUncertainty {doc}
This class implements any unknown uncertainty type.

    The main purpose of having an unknown uncertainty class is to prevent
    uncertainty propagation.

    Parameters
    ----------
    args, kwargs :
        see `NDUncertainty`
    

## UnknownUncertainty.supports_correlated {doc}
`False` : Uncertainty propagation is *not* possible for this class.

## UnknownUncertainty.uncertainty_type {doc}
``"unknown"`` : `UnknownUncertainty` implements any unknown \
                           uncertainty type.
        

## UnknownUncertainty._data_unit_to_uncertainty_unit {doc}

        No way to convert if uncertainty is unknown.
        

## UnknownUncertainty._convert_uncertainty {doc}
Raise an Exception because unknown uncertainty types cannot
        implement propagation.
        

## UnknownUncertainty._propagate_add {doc}
Not possible for unknown uncertainty types.

## _VariancePropagationMixin {doc}

    Propagation of uncertainties for variances, also used to perform error
    propagation for variance-like uncertainties (standard deviation and inverse
    variance).
    

## _VariancePropagationMixin._propagate_collapse {doc}

        Error propagation for collapse operations on variance or
        variance-like uncertainties. Uncertainties are calculated using the
        formulae for variance but can be used for uncertainty convertible to
        a variance.

        Parameters
        ----------
        numpy_op : function
            Numpy operation like `np.sum` or `np.max` to use in the collapse

        subtract : bool, optional
            If ``True``, propagate for subtraction, otherwise propagate for
            addition.

        axis : tuple, optional
            Axis on which to compute collapsing operations.
        

## _VariancePropagationMixin._propagate_collapse#if:self.array is not None/if:numpy_op in [np.min, np.max] {lead}
Formula: sigma**2 = dA

## _VariancePropagationMixin._propagate_collapse#if:self.array is not None/if:numpy_op in [np.min, np.max]/return {lead}
Find the indices of the min/max in parent data along each axis,
return the uncertainty at the corresponding entry:

## _VariancePropagationMixin._propagate_collapse#if:self.array is not None/if:numpy_op in [np.min, np.max]/else {lead}
np.sum and np.mean operations use similar pattern
to `_propagate_add_sub`, for example:

## _VariancePropagationMixin._propagate_collapse#if:self.array is not None/if:numpy_op in [np.min, np.max]/else/assign:to_variance {lead}
lookup the mapping for to_variance and from_variance for this
numpy operation:

## _VariancePropagationMixin._propagate_collapse#if:self.array is not None/if:numpy_op in [np.min, np.max]/else/if:self.unit is not None and to_variance(self.unit) != self.parent_nddata.unit**2/assign:this {lead}
If the uncertainty has a different unit than the result we
need to convert it to the results unit.

## _VariancePropagationMixin._get_err_at_extremum {doc}

        Return the value of the ``uncertainty`` array at the indices
        which satisfy the ``extremum`` function applied to the ``measurement`` array,
        where we expect ``extremum`` to be np.argmax or np.argmin, and
        we expect a two-dimensional output.

        Assumes the ``measurement`` and ``uncertainty`` array dimensions
        are ordered such that the zeroth dimension is the one to preserve.
        For example, if you start with array with shape (a, b, c), this
        function applies the ``extremum`` function to the last two dimensions,
        with shapes b and c.

        This operation is difficult to cast in a vectorized way. Here
        we implement it with a list comprehension, which is likely not the
        most performant solution.
        

## _VariancePropagationMixin._get_err_at_extremum#if:axis is not None and not hasattr(axis, "__len__")/assign:axis {lead}
this is a single axis:

## _VariancePropagationMixin._get_err_at_extremum#if:axis is None/assign:ind {lead}
collapse over all dimensions

## _VariancePropagationMixin._get_err_at_extremum#assign:preserve_axes {lead}
collapse an ND array over arbitrary dimensions:

## _VariancePropagationMixin._propagate_add_sub {doc}

        Error propagation for addition or subtraction of variance or
        variance-like uncertainties. Uncertainties are calculated using the
        formulae for variance but can be used for uncertainty convertible to
        a variance.

        Parameters
        ----------
        other_uncert : `~astropy.nddata.NDUncertainty` instance
            The uncertainty, if any, of the other operand.

        result_data : `~astropy.nddata.NDData` instance
            The results of the operation on the data.

        correlation : float or array-like
            Correlation of the uncertainties.

        subtract : bool, optional
            If ``True``, propagate for subtraction, otherwise propagate for
            addition.

        to_variance : function, optional
            Function that will transform the input uncertainties to variance.
            The default assumes the uncertainty is the variance.

        from_variance : function, optional
            Function that will convert from variance to the input uncertainty.
            The default assumes the uncertainty is the variance.
        

## _VariancePropagationMixin._propagate_add_sub#if:other_uncert.array is not None/if:other_uncert.unit is not None and result_unit_sq != to_variance( other_uncert.unit ) {lead}
Formula: sigma**2 = dB

## _VariancePropagationMixin._propagate_add_sub#if:other_uncert.array is not None/if:other_uncert.unit is not None and result_unit_sq != to_variance( other_uncert.unit )/assign:other {lead}
If the other uncertainty has a unit and this unit differs
from the unit of the result convert it to the results unit

## _VariancePropagationMixin._propagate_add_sub#if:self.array is not None/if:self.unit is not None and to_variance(self.unit) != self.parent_nddata.unit**2 {lead}
Formula: sigma**2 = dA

## _VariancePropagationMixin._propagate_add_sub#if:self.array is not None/if:self.unit is not None and to_variance(self.unit) != self.parent_nddata.unit**2/assign:this {lead}
If the uncertainty has a different unit than the result we
need to convert it to the results unit.

## _VariancePropagationMixin._propagate_add_sub#if:isinstance(correlation, np.ndarray) or correlation != 0 {lead~1}
Formula: sigma**2 = dA + dB +/- 2*cor*sqrt(dA*dB)
Formula: sigma**2 = sigma_other + sigma_self +/- 2*cor*sqrt(dA*dB)
    (sign depends on whether addition or subtraction)

## _VariancePropagationMixin._propagate_add_sub#if:isinstance(correlation, np.ndarray) or correlation != 0 {lead~2}
Determine the result depending on the correlation

## _VariancePropagationMixin._propagate_multiply_divide {doc}

        Error propagation for multiplication or division of variance or
        variance-like uncertainties. Uncertainties are calculated using the
        formulae for variance but can be used for uncertainty convertible to
        a variance.

        Parameters
        ----------
        other_uncert : `~astropy.nddata.NDUncertainty` instance
            The uncertainty, if any, of the other operand.

        result_data : `~astropy.nddata.NDData` instance
            The results of the operation on the data.

        correlation : float or array-like
            Correlation of the uncertainties.

        divide : bool, optional
            If ``True``, propagate for division, otherwise propagate for
            multiplication.

        to_variance : function, optional
            Function that will transform the input uncertainties to variance.
            The default assumes the uncertainty is the variance.

        from_variance : function, optional
            Function that will convert from variance to the input uncertainty.
            The default assumes the uncertainty is the variance.
        

## _VariancePropagationMixin._propagate_multiply_divide#if:isinstance(result_data, Quantity) {lead}
For multiplication we don't need the result as quantity

## _VariancePropagationMixin._propagate_multiply_divide#if:other_uncert.array is not None/if:other_uncert.unit and to_variance(1 * other_uncert.unit) != ((1 * other_uncert.parent_nddata.unit) ** 2).unit {lead}
We want the result to have a unit consistent with the parent, so
we only need to convert the unit of the other uncertainty if it
is different from its data's unit.

## _VariancePropagationMixin._propagate_multiply_divide#if:other_uncert.array is not None/assign:right {lead}
Formula: sigma**2 = |A|**2 * d_b

## _VariancePropagationMixin._propagate_multiply_divide#if:self.array is not None/if:self.unit and to_variance(1 * self.unit) != ((1 * self.parent_nddata.unit) ** 2).unit {lead}
Just the reversed case

## _VariancePropagationMixin._propagate_multiply_divide#if:self.array is not None/assign:left {lead}
Formula: sigma**2 = |B|**2 * d_a

## _VariancePropagationMixin._propagate_multiply_divide#if:isinstance(correlation, np.ndarray) or correlation != 0 {lead}
Multiplication

The fundamental formula is:
  sigma**2 = |AB|**2*(d_a/A**2+d_b/B**2+2*sqrt(d_a)/A*sqrt(d_b)/B*cor)

This formula is not very handy since it generates NaNs for every
zero in A and B. So we rewrite it:

Multiplication Formula:
  sigma**2 = (d_a*B**2 + d_b*A**2 + (2 * cor * ABsqrt(dAdB)))
  sigma**2 = (left + right + (2 * cor * ABsqrt(dAdB)))

Division

The fundamental formula for division is:
  sigma**2 = |A/B|**2*(d_a/A**2+d_b/B**2-2*sqrt(d_a)/A*sqrt(d_b)/B*cor)

As with multiplication, it is convenient to rewrite this to avoid
nans where A is zero.

Division formula (rewritten):
  sigma**2 = d_a/B**2 + (A/B)**2 * d_b/B**2
                  - 2 * cor * A *sqrt(dAdB) / B**3
  sigma**2 = d_a/B**2 + (A/B)**2 * d_b/B**2
                  - 2*cor * sqrt(d_a)/B**2  * sqrt(d_b) * A / B
  sigma**2 = multiplication formula/B**4 (and sign change in
              the correlation)

## StdDevUncertainty.supports_correlated {doc}
`True` : `StdDevUncertainty` allows to propagate correlated \
                    uncertainties.

        ``correlation`` must be given, this class does not implement computing
        it by itself.
        

## StdDevUncertainty.uncertainty_type {doc}
``"std"`` : `StdDevUncertainty` implements standard deviation.

## StdDevUncertainty._propagate_collapse#return {lead}
defer to _VariancePropagationMixin

## VarianceUncertainty.uncertainty_type {doc}
``"var"`` : `VarianceUncertainty` implements variance.

## VarianceUncertainty.supports_correlated {doc}
`True` : `VarianceUncertainty` allows to propagate correlated \
                    uncertainties.

        ``correlation`` must be given, this class does not implement computing
        it by itself.
        

## _inverse {doc}
Just a simple inverse for use in the InverseVariance.

## InverseVariance.uncertainty_type {doc}
``"ivar"`` : `InverseVariance` implements inverse variance.

## InverseVariance.supports_correlated {doc}
`True` : `InverseVariance` allows to propagate correlated \
                    uncertainties.

        ``correlation`` must be given, this class does not implement computing
        it by itself.
        
