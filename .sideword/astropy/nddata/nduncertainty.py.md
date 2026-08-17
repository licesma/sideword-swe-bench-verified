---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:.. {lead}
from ..utils.compat import ignored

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

    unit : `~astropy.units.Unit` or str, optional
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
`bool` : Supports uncertainty propagation with correlated \
                 uncertainties?

        .. versionadded:: 1.2
        

## NDUncertainty.array~1 {doc}
`numpy.ndarray` : the uncertainty's value.
        

## NDUncertainty.unit {doc}
`~astropy.units.Unit` : The unit of the uncertainty, if any.

        Even though it is not enforced the unit should be convertible to the
        ``parent_nddata`` unit. Otherwise uncertainty propagation might give
        wrong results.

        If the unit is not set the unit of the parent will be returned.
        

## NDUncertainty.parent_nddata~1 {doc}
`NDData` : reference to `NDData` instance with this uncertainty.

        In case the reference is not set uncertainty propagation will not be
        possible since propagation might need the uncertain data besides the
        uncertainty.
        

## NDUncertainty.parent_nddata~1#try/if:self._parent_nddata is None/else/if:isinstance(self._parent_nddata, weakref.ref) {lead}
The NDData is saved as weak reference so we must call it
to get the object the reference points to.

## NDUncertainty.parent_nddata~2#if:value is not None and not isinstance(value, weakref.ref)/assign:value {lead}
Save a weak reference on the uncertainty that points to this
instance of NDData. Direct references should NOT be used:
https://github.com/astropy/astropy/pull/4799#discussion_r61236832

## NDUncertainty.__repr__#try/except:AttributeError/assign:body {lead}
In case it wasn't possible to use array2string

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

        result_data : `~astropy.units.Quantity` or `numpy.ndarray`
            The result of the arithmetic operations on the data.

        correlation : `numpy.ndarray` or number
            The correlation (rho) is defined between the uncertainties in
            sigma_AB = sigma_A * sigma_B * rho. A value of ``0`` means
            uncorrelated operands.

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

## NDUncertainty.propagate#assign:other_uncert {lead}
Get the other uncertainty (and convert it to a matching one)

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
        

## UnknownUncertainty._convert_uncertainty {doc}
Raise an Exception because unknown uncertainty types cannot
        implement propagation.
        

## UnknownUncertainty._propagate_add {doc}
Not possible for unknown uncertainty types.
        

## StdDevUncertainty.supports_correlated {doc}
`True` : `StdDevUncertainty` allows to propagate correlated \
                    uncertainties.

        ``correlation`` must be given, this class does not implement computing
        it by itself.
        

## StdDevUncertainty.uncertainty_type {doc}
``"std"`` : `StdDevUncertainty` implements standard deviation.
        

## StdDevUncertainty._propagate_add#if:self.array is None/if:other_uncert.unit is not None and ( result_data.unit != other_uncert.unit) {lead}
Formula: sigma = dB

## StdDevUncertainty._propagate_add#if:self.array is None/if:other_uncert.unit is not None and ( result_data.unit != other_uncert.unit)/return {lead}
If the other uncertainty has a unit and this unit differs
from the unit of the result convert it to the results unit

## StdDevUncertainty._propagate_add#if:self.array is None/if:other_uncert.unit is not None and ( result_data.unit != other_uncert.unit)/else/return {lead}
Copy the result because _propagate will not copy it but for
arithmetic operations users will expect copies.

## StdDevUncertainty._propagate_add#if:self.array is None/elif:other_uncert.array is None/if:self.unit is not None and self.unit != self.parent_nddata.unit {lead}
Formula: sigma = dA

## StdDevUncertainty._propagate_add#if:self.array is None/elif:other_uncert.array is None/if:self.unit is not None and self.unit != self.parent_nddata.unit/return {lead}
If the uncertainty has a different unit than the result we
need to convert it to the results unit.

## StdDevUncertainty._propagate_add#if:self.array is None/elif:other_uncert.array is None/if:self.unit is not None and self.unit != self.parent_nddata.unit/else/return {lead}
Copy the result because _propagate will not copy it but for
arithmetic operations users will expect copies.

## StdDevUncertainty._propagate_add#if:self.array is None/else/if:self.unit != other_uncert.unit {lead~1}
Formula: sigma = sqrt(dA**2 + dB**2 + 2*cor*dA*dB)

## StdDevUncertainty._propagate_add#if:self.array is None/else/if:self.unit != other_uncert.unit {lead~2}
Calculate: dA (this) and dB (other)

## StdDevUncertainty._propagate_add#if:self.array is None/else/if:self.unit != other_uncert.unit/assign:this {lead}
In case the two uncertainties (or data) have different units
we need to use quantity operations. The case where only one
has a unit and the other doesn't is not possible with
addition and would have raised an exception in the data
computation

## StdDevUncertainty._propagate_add#if:self.array is None/else/if:self.unit != other_uncert.unit/else/assign:this {lead}
Since both units are the same or None we can just use
numpy operations

## StdDevUncertainty._propagate_add#if:self.array is None/else/if:isinstance(correlation, np.ndarray) or correlation != 0 {lead}
Determine the result depending on the correlation

## StdDevUncertainty._propagate_add#if:self.array is None/else/if:isinstance(result, Quantity)/return {lead}
In case we worked with quantities we need to return the
uncertainty that has the same unit as the resulting data.
Note that this call is fast if the units are the same.

## StdDevUncertainty._propagate_subtract#param:self {post}
Since the formulas are equivalent to addition you should look at the
explanations provided in _propagate_add

## StdDevUncertainty._propagate_subtract#if:self.array is None/else/if:self.unit != other_uncert.unit {lead}
Formula: sigma = sqrt(dA**2 + dB**2 - 2*cor*dA*dB)

## StdDevUncertainty._propagate_subtract#if:self.array is None/else/if:isinstance(correlation, np.ndarray) or correlation != 0/assign:result {lead}
The only difference to addition is that the correlation is
subtracted.

## StdDevUncertainty._propagate_multiply#if:isinstance(result_data, Quantity) {lead}
For multiplication we don't need the result as quantity

## StdDevUncertainty._propagate_multiply#if:self.array is None/if:other_uncert.unit != other_uncert.parent_nddata.unit {lead~1}
Formula: sigma = |A| * dB

## StdDevUncertainty._propagate_multiply#if:self.array is None/if:other_uncert.unit != other_uncert.parent_nddata.unit {lead~2}
We want the result to have the same unit as the parent, so we
only need to convert the unit of the other uncertainty if it is
different from its data's unit.

## StdDevUncertainty._propagate_multiply#if:self.array is None/elif:other_uncert.array is None/if:self.unit != self.parent_nddata.unit {lead~1}
Formula: sigma = dA * |B|

## StdDevUncertainty._propagate_multiply#if:self.array is None/elif:other_uncert.array is None/if:self.unit != self.parent_nddata.unit {lead~2}
Just the reversed case

## StdDevUncertainty._propagate_multiply#if:self.array is None/else/if:self.unit != self.parent_nddata.unit {lead~1}
Formula: sigma = |AB|*sqrt((dA/A)**2+(dB/B)**2+2*dA/A*dB/B*cor)

## StdDevUncertainty._propagate_multiply#if:self.array is None/else/if:self.unit != self.parent_nddata.unit {lead~2}
This formula is not very handy since it generates NaNs for every
zero in A and B. So we rewrite it:

## StdDevUncertainty._propagate_multiply#if:self.array is None/else/if:self.unit != self.parent_nddata.unit {lead~3}
Formula: sigma = sqrt((dA*B)**2 + (dB*A)**2 + (2 * cor * ABdAdB))

## StdDevUncertainty._propagate_multiply#if:self.array is None/else/if:self.unit != self.parent_nddata.unit {lead~4}
Calculate: dA * B (left)

## StdDevUncertainty._propagate_multiply#if:self.array is None/else/if:self.unit != self.parent_nddata.unit/assign:left {lead}
To get the unit right we need to convert the unit of
each uncertainty to the same unit as it's parent

## StdDevUncertainty._propagate_multiply#if:self.array is None/else/if:other_uncert.unit != other_uncert.parent_nddata.unit {lead}
Calculate: dB * A (right)

## StdDevUncertainty._propagate_divide#if:isinstance(result_data, Quantity) {lead}
For division we don't need the result as quantity

## StdDevUncertainty._propagate_divide#if:self.array is None/if:other_uncert.unit != other_uncert.parent_nddata.unit {lead~1}
Formula: sigma = |(A / B) * (dB / B)|

## StdDevUncertainty._propagate_divide#if:self.array is None/if:other_uncert.unit != other_uncert.parent_nddata.unit {lead~2}
Calculate: dB / B (right)

## StdDevUncertainty._propagate_divide#if:self.array is None/if:other_uncert.unit != other_uncert.parent_nddata.unit/assign:right {lead}
We need (dB / B) to be dimensionless so we convert
(if necessary) dB to the same unit as B

## StdDevUncertainty._propagate_divide#if:self.array is None/elif:other_uncert.array is None/if:self.unit != self.parent_nddata.unit {lead~1}
Formula: sigma = dA / |B|.

## StdDevUncertainty._propagate_divide#if:self.array is None/elif:other_uncert.array is None/if:self.unit != self.parent_nddata.unit {lead~2}
Calculate: dA

## StdDevUncertainty._propagate_divide#if:self.array is None/elif:other_uncert.array is None/if:self.unit != self.parent_nddata.unit/assign:left {lead}
We need to convert dA to the unit of A to have a result that
matches the resulting data's unit.

## StdDevUncertainty._propagate_divide#if:self.array is None/else/if:self.unit != self.parent_nddata.unit {lead~1}
Formula: sigma = |A/B|*sqrt((dA/A)**2+(dB/B)**2-2*dA/A*dB/B*cor)

## StdDevUncertainty._propagate_divide#if:self.array is None/else/if:self.unit != self.parent_nddata.unit {lead~2}
As with multiplication this formula creates NaNs where A is zero.
So I'll rewrite it again:
=> sigma = sqrt((dA/B)**2 + (AdB/B**2)**2 - 2*cor*AdAdB/B**3)

## StdDevUncertainty._propagate_divide#if:self.array is None/else/if:self.unit != self.parent_nddata.unit {lead~3}
So we need to calculate dA/B in the same units as the result
and the dimensionless dB/B to get a resulting uncertainty with
the same unit as the data.

## StdDevUncertainty._propagate_divide#if:self.array is None/else/if:self.unit != self.parent_nddata.unit {lead~4}
Calculate: dA/B (left)

## StdDevUncertainty._propagate_divide#if:self.array is None/else/if:other_uncert.unit != other_uncert.parent_nddata.unit {lead}
Calculate: dB/B (right)

## StdDevUncertainty._propagate_divide#if:self.array is None/else/if:isinstance(correlation, np.ndarray) or correlation != 0/return {lead}
This differs from multiplication because the correlation
term needs to be subtracted
