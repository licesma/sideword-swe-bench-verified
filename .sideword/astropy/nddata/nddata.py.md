---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst
This module implements the base NDData class.

## NDData.meta {lead}
Instead of a custom property use the MetaData descriptor also used for
Tables. It will check if the meta is dict-like or raise an exception.

## NDData.__init__#call:super().__init__ {lead}
Rather pointless since the NDDataBase does not implement any setting
but before the NDDataBase did call the uncertainty
setter. But if anyone wants to alter this behavior again the call
to the superclass NDDataBase should be in here.

## NDData.__init__#if:isinstance(data, NDData) {lead}
Check if data is any type from which to collect some implicitly
passed parameters.

## NDData.__init__#if:isinstance(data, NDData) {trail}
don't use self.__class__ (issue #4137)

## NDData.__init__#if:isinstance(data, NDData)/if:unit is None and data.unit is not None {lead~1}
Of course we need to check the data because subclasses with other
init-logic might be passed in here. We could skip these
tests if we compared for self.__class__ but that has other
drawbacks.

## NDData.__init__#if:isinstance(data, NDData)/if:unit is None and data.unit is not None {lead~2}
Comparing if there is an explicit and an implicit unit parameter.
If that is the case use the explicit one and issue a warning
that there might be a conflict. In case there is no explicit
unit just overwrite the unit parameter with the NDData.unit
and proceed as if that one was given as parameter. Same for the
other parameters.

## NDData.__init__#if:isinstance(data, NDData)/assign:data {lead}
get the data attribute as it is, and continue to process it:

## NDData.__init__#if:isinstance(data, Masked) {lead}
if the data is wrapped by astropy.utils.masked.Masked:

## NDData.__init__#if:isinstance(data, Masked)/if:hasattr(data, "mask") {lead}
first get the mask if one is available:

## NDData.__init__#if:isinstance(data, Masked)/if:isinstance(data, MaskedNDArray)/assign:data {lead}
now get the unmasked ndarray:

## NDData.__init__#if:isinstance(data, Masked)/if:isinstance(data, Quantity)/if:unit is not None and data.unit != unit {lead}
this is a Quantity:

## NDData.__init__#if:isinstance(data, Quantity)/if:unit is not None and data.unit != unit {lead}
this is a Quantity:

## NDData.__init__#if:isinstance(data, np.ndarray)/if:hasattr(data, "mask") {lead}
check for mask from np.ma.masked_ndarray

## NDData.__init__#if:not hasattr(data, "shape") or not hasattr(data, "__getitem__") or not hasattr(data, "__array__") {lead}
Quick check on the parameters if they match the requirements.

## NDData.__init__#if:not hasattr(data, "shape") or not hasattr(data, "__getitem__") or not hasattr(data, "__array__")/assign:data {lead}
Data doesn't look like a numpy array, try converting it to
one.

## NDData.__init__#if:data.dtype == "O" {lead}
Another quick check to see if what we got looks like an array
rather than an object (since numpy will convert a
non-numerical/non-string inputs to an array of objects).

## NDData.__init__#if:copy/assign:data {lead}
Data might have been copied before but no way of validating
without another variable.

## NDData.__init__#if:copy/assign:unit {lead}
Actually - copying the unit is unnecessary but better safe
than sorry :-)

## NDData._data {lead}
Store the attributes

## NDData.__init__#if:wcs is not None/assign:self.wcs {lead}
Validate the wcs

## NDData.__init__#assign:self.meta {trail}
TODO: Make this call the setter sometime

## NDData.__init__#assign:self.uncertainty {lead}
Call the setter for uncertainty to further check the uncertainty

## NDData.data {doc}

        `~numpy.ndarray`-like : The stored dataset.
        

## NDData.mask~1 {doc}

        any type : Mask for the dataset, if any.

        Masks should follow the ``numpy`` convention that valid data points are
        marked by ``False`` and invalid ones with ``True``.
        

## NDData.unit {doc}

        `~astropy.units.Unit` : Unit for the dataset, if any.
        

## NDData.wcs~1 {doc}

        any type : A world coordinate system (WCS) for the dataset, if any.
        

## NDData.uncertainty~1 {doc}

        any type : Uncertainty in the dataset, if any.

        Should have an attribute ``uncertainty_type`` that defines what kind of
        uncertainty is stored, such as ``'std'`` for standard deviation or
        ``'var'`` for variance. A metaclass defining such an interface is
        `~astropy.nddata.NDUncertainty` but isn't mandatory.
        

## NDData.uncertainty~2#if:value is not None/if:not hasattr(value, "uncertainty_type") {lead}
There is one requirements on the uncertainty: That
it has an attribute 'uncertainty_type'.
If it does not match this requirement convert it to an unknown
uncertainty.

## NDData.uncertainty~2#if:value is not None/if:isinstance(value, NDUncertainty) {lead}
If it is a subclass of NDUncertainty we must set the
parent_nddata attribute. (#4152)

## NDData.uncertainty~2#if:value is not None/if:isinstance(value, NDUncertainty)/if:value._parent_nddata is not None {lead}
In case the uncertainty already has a parent create a new
instance because we need to assume that we don't want to
steal the uncertainty from another NDData object

## NDData.uncertainty~2#if:value is not None/if:isinstance(value, NDUncertainty)/assign:value.parent_nddata {lead}
Then link it to this NDData instance (internally this needs
to be saved as weakref but that's done by NDUncertainty
setter).
