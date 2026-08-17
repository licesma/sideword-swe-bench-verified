---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst
This module implements the Arithmetic mixin to the NDData class.

## _arit_doc {lead~1}
Global so it doesn't pollute the class dict unnecessarily:

## _arit_doc {lead~2}
Docstring templates for add, subtract, multiply, divide methods.

## NDArithmeticMixin._arithmetic {doc}

        Base method which calculates the result of the arithmetic operation.

        This method determines the result of the arithmetic operation on the
        ``data`` including their units and then forwards to other methods
        to calculate the other properties for the result (like uncertainty).

        Parameters
        ----------
        operation : callable
            The operation that is performed on the `NDData`. Supported are
            `numpy.add`, `numpy.subtract`, `numpy.multiply` and
            `numpy.true_divide`.

        operand : same type (class) as self
            see :meth:`NDArithmeticMixin.add`

        propagate_uncertainties : `bool` or ``None``, optional
            see :meth:`NDArithmeticMixin.add`

        handle_mask : callable, ``'first_found'`` or ``None``, optional
            see :meth:`NDArithmeticMixin.add`

        handle_meta : callable, ``'first_found'`` or ``None``, optional
            see :meth:`NDArithmeticMixin.add`

        compare_wcs : callable, ``'first_found'`` or ``None``, optional
            see :meth:`NDArithmeticMixin.add`

        uncertainty_correlation : ``Number`` or `~numpy.ndarray`, optional
            see :meth:`NDArithmeticMixin.add`

        operation_ignores_mask : bool, optional
            When True, masked values will be excluded from operations;
            otherwise the operation will be performed on all values,
            including masked ones.

        axis : int or tuple of ints, optional
            axis or axes over which to perform collapse operations like min, max, sum or mean.

        kwargs :
            Any other parameter that should be passed to the
            different :meth:`NDArithmeticMixin._arithmetic_mask` (or wcs, ...)
            methods.

        Returns
        -------
        result : ndarray or `~astropy.units.Quantity`
            The resulting data as array (in case both operands were without
            unit) or as quantity if at least one had a unit.

        kwargs : `dict`
            The kwargs should contain all the other attributes (besides data
            and unit) needed to create a new instance for the result. Creating
            the new instance is up to the calling method, for example
            :meth:`NDArithmeticMixin.add`.

        

## NDArithmeticMixin._arithmetic#assign:kwds2 {lead}
Find the appropriate keywords for the appropriate method (not sure
if data and uncertainty are ever used ...)

## NDArithmeticMixin._arithmetic#if:compare_wcs is None {lead}
First check that the WCS allows the arithmetic operation

## NDArithmeticMixin._arithmetic#assign:use_masked_arith {lead}
collapse operations on masked quantities/arrays which are supported by
the astropy.utils.masked or np.ma modules should use those modules to
do the arithmetic on the data and propagate masks.

## NDArithmeticMixin._arithmetic#if:use_masked_arith/if:not operation_ignores_mask {lead}
if we're *including* masked values in the operation,
use the astropy Masked module:

## NDArithmeticMixin._arithmetic#if:use_masked_arith/if:not operation_ignores_mask/if:self.unit is not None and not hasattr(self.data, "unit") {lead}
call the numpy operation on a Masked NDDataArray
representation of the nddata, with units when available:

## NDArithmeticMixin._arithmetic#if:use_masked_arith/if:not operation_ignores_mask/else {lead}
if we're *excluding* masked values in the operation,
we use the numpy.ma module:

## NDArithmeticMixin._arithmetic#if:use_masked_arith/if:not hasattr(result, "mask") {lead}
since result may be e.g. a float if operation is a sum over all axes,
let's ensure that result is a masked array, since we'll assume this later:

## NDArithmeticMixin._arithmetic#if:use_masked_arith/else/assign:result {lead}
Then calculate the resulting data (which can but needs not be a
quantity)

## NDArithmeticMixin._arithmetic#if:not hasattr(result, "unit") and hasattr(self, "unit") {lead}
preserve original units

## NDArithmeticMixin._arithmetic#if:propagate_uncertainties is None {lead}
Determine the other properties

## NDArithmeticMixin._arithmetic#if:self.psf is not None or (operand is not None and operand.psf is not None) {lead}
If both are None, there is nothing to do.

## NDArithmeticMixin._arithmetic#if:handle_mask is None/elif:hasattr(result, "mask")/assign:kwargs["mask"] {lead}
if numpy.ma or astropy.utils.masked is being used, the constructor
will pick up the mask from the masked object:

## NDArithmeticMixin._arithmetic#return {lead}
Wrap the individual results into a new instance of the same class.

## NDArithmeticMixin._arithmetic_data {doc}

        Calculate the resulting data.

        Parameters
        ----------
        operation : callable
            see `NDArithmeticMixin._arithmetic` parameter description.

        operand : `NDData`-like instance
            The second operand wrapped in an instance of the same class as
            self.

        kwds :
            Additional parameters.

        Returns
        -------
        result_data : ndarray or `~astropy.units.Quantity`
            If both operands had no unit the resulting data is a simple numpy
            array, but if any of the operands had a unit the return is a
            Quantity.
        

## NDArithmeticMixin._arithmetic_data#if:self.unit is None {lead}
Do the calculation with or without units

## NDArithmeticMixin._arithmetic_uncertainty {doc}

        Calculate the resulting uncertainty.

        Parameters
        ----------
        operation : callable
            see :meth:`NDArithmeticMixin._arithmetic` parameter description.

        operand : `NDData`-like instance
            The second operand wrapped in an instance of the same class as
            self.

        result : `~astropy.units.Quantity` or `~numpy.ndarray`
            The result of :meth:`NDArithmeticMixin._arithmetic_data`.

        correlation : number or `~numpy.ndarray`
            see :meth:`NDArithmeticMixin.add` parameter description.

        kwds :
            Additional parameters.

        Returns
        -------
        result_uncertainty : `NDUncertainty` subclass instance or None
            The resulting uncertainty already saved in the same `NDUncertainty`
            subclass that ``self`` had (or ``operand`` if self had no
            uncertainty). ``None`` only if both had no uncertainty.
        

## NDArithmeticMixin._arithmetic_uncertainty#if:self.uncertainty is not None and not isinstance( self.uncertainty, NDUncertainty ) {lead}
Make sure these uncertainties are NDUncertainties so this kind of
propagation is possible.

## NDArithmeticMixin._arithmetic_uncertainty#if:self.uncertainty is None and ( not hasattr(operand, "uncertainty") or operand.uncertainty is None ) {lead}
Now do the uncertainty propagation
TODO: There is no enforced requirement that actually forbids the
uncertainty to have negative entries but with correlation the
sign of the uncertainty DOES matter.

## NDArithmeticMixin._arithmetic_uncertainty#if:self.uncertainty is None and ( not hasattr(operand, "uncertainty") or operand.uncertainty is None )/return {lead}
Neither has uncertainties so the result should have none.

## NDArithmeticMixin.uncertainty {lead}
Create a temporary uncertainty to allow uncertainty propagation
to yield the correct results. (issue #4152)

## NDArithmeticMixin._arithmetic_uncertainty#if:self.uncertainty is None and ( not hasattr(operand, "uncertainty") or operand.uncertainty is None )/elif:self.uncertainty is None/assign:self.uncertainty~2 {lead}
Delete the temporary uncertainty again.

## NDArithmeticMixin._arithmetic_uncertainty#if:self.uncertainty is None and ( not hasattr(operand, "uncertainty") or operand.uncertainty is None )/elif:operand is not None and operand.uncertainty is None/assign:operand.uncertainty~1 {lead}
As with self.uncertainty is None but the other way around.

## NDArithmeticMixin._arithmetic_uncertainty#if:self.uncertainty is None and ( not hasattr(operand, "uncertainty") or operand.uncertainty is None )/else/assign:axis_kwarg {lead~1}
Both have uncertainties so just propagate.

## NDArithmeticMixin._arithmetic_uncertainty#if:self.uncertainty is None and ( not hasattr(operand, "uncertainty") or operand.uncertainty is None )/else/assign:axis_kwarg {lead~2}
only supply the axis kwarg if one has been specified for a collapsing operation

## NDArithmeticMixin._arithmetic_mask {doc}

        Calculate the resulting mask.

        This is implemented as the piecewise ``or`` operation if both have a
        mask.

        Parameters
        ----------
        operation : callable
            see :meth:`NDArithmeticMixin._arithmetic` parameter description.
            By default, the ``operation`` will be ignored.

        operand : `NDData`-like instance
            The second operand wrapped in an instance of the same class as
            self.

        handle_mask : callable
            see :meth:`NDArithmeticMixin.add`

        kwds :
            Additional parameters given to ``handle_mask``.

        Returns
        -------
        result_mask : any type
            If only one mask was present this mask is returned.
            If neither had a mask ``None`` is returned. Otherwise
            ``handle_mask`` must create (and copy) the returned mask.
        

## NDArithmeticMixin._arithmetic_mask#if:( self.mask is None and operand is not None and operand.mask is None ) or handle_mask is None {lead}
If only one mask is present we need not bother about any type checks

## NDArithmeticMixin._arithmetic_mask#if:( self.mask is None and operand is not None and operand.mask is None ) or handle_mask is None/elif:self.mask is None and operand is not None/return {lead}
Make a copy so there is no reference in the result.

## NDArithmeticMixin._arithmetic_mask#if:( self.mask is None and operand is not None and operand.mask is None ) or handle_mask is None/else/return {lead}
Now lets calculate the resulting mask (operation enforces copy)

## NDArithmeticMixin._arithmetic_wcs {doc}

        Calculate the resulting wcs.

        There is actually no calculation involved but it is a good place to
        compare wcs information of both operands. This is currently not working
        properly with `~astropy.wcs.WCS` (which is the suggested class for
        storing as wcs property) but it will not break it neither.

        Parameters
        ----------
        operation : callable
            see :meth:`NDArithmeticMixin._arithmetic` parameter description.
            By default, the ``operation`` will be ignored.

        operand : `NDData` instance or subclass
            The second operand wrapped in an instance of the same class as
            self.

        compare_wcs : callable
            see :meth:`NDArithmeticMixin.add` parameter description.

        kwds :
            Additional parameters given to ``compare_wcs``.

        Raises
        ------
        ValueError
            If ``compare_wcs`` returns ``False``.

        Returns
        -------
        result_wcs : any type
            The ``wcs`` of the first operand is returned.
        

## NDArithmeticMixin._arithmetic_wcs#param:self {post}
ok, not really arithmetic but we need to check which wcs makes sense
for the result and this is an ideal place to compare the two WCS,
too.

## NDArithmeticMixin._arithmetic_wcs#if:not compare_wcs(self.wcs, operand.wcs, **kwds) {lead}
I'll assume that the comparison returned None or False in case they
are not equal.

## NDArithmeticMixin._arithmetic_meta {doc}

        Calculate the resulting meta.

        Parameters
        ----------
        operation : callable
            see :meth:`NDArithmeticMixin._arithmetic` parameter description.
            By default, the ``operation`` will be ignored.

        operand : `NDData`-like instance
            The second operand wrapped in an instance of the same class as
            self.

        handle_meta : callable
            see :meth:`NDArithmeticMixin.add`

        kwds :
            Additional parameters given to ``handle_meta``.

        Returns
        -------
        result_meta : any type
            The result of ``handle_meta``.
        

## NDArithmeticMixin._arithmetic_meta#return {lead}
Just return what handle_meta does with both of the metas.

## NDArithmeticMixin.min#assign:propagate_uncertainties {lead}
use the provided propagate_uncertainties if available, otherwise default is False:

## NDArithmeticMixin.max#assign:propagate_uncertainties {lead}
use the provided propagate_uncertainties if available, otherwise default is False:

## NDArithmeticMixin._prepare_then_do_arithmetic {doc}
Intermediate method called by public arithmetic (i.e. ``add``)
        before the processing method (``_arithmetic``) is invoked.

        .. warning::
            Do not override this method in subclasses.

        This method checks if it was called as instance or as class method and
        then wraps the operands and the result from ``_arithmetic`` in the
        appropriate subclass.

        Parameters
        ----------
        self_or_cls : instance or class
            ``sharedmethod`` behaves like a normal method if called on the
            instance (then this parameter is ``self``) but like a classmethod
            when called on the class (then this parameter is ``cls``).

        operations : callable
            The operation (normally a numpy-ufunc) that represents the
            appropriate action.

        operand, operand2, kwargs :
            See for example ``add``.

        Result
        ------
        result : `~astropy.nddata.NDData`-like
            Depending how this method was called either ``self_or_cls``
            (called on class) or ``self_or_cls.__class__`` (called on instance)
            is the NDData-subclass that is used as wrapper for the result.
        

## NDArithmeticMixin._prepare_then_do_arithmetic#param:self_or_cls {post}
DO NOT OVERRIDE THIS METHOD IN SUBCLASSES.

## NDArithmeticMixin._prepare_then_do_arithmetic#if:isinstance(self_or_cls, NDArithmeticMixin)/assign:cls {lead}
True means it was called on the instance, so self_or_cls is
a reference to self

## NDArithmeticMixin._prepare_then_do_arithmetic#if:isinstance(self_or_cls, NDArithmeticMixin)/if:operand2 is None/assign:operand2 {lead}
Only one operand was given. Set operand2 to operand and
operand to self so that we call the appropriate method of the
operand.

## NDArithmeticMixin._prepare_then_do_arithmetic#if:isinstance(self_or_cls, NDArithmeticMixin)/if:operand2 is None/else/assign:operand {lead}
Convert the first operand to the class of this method.
This is important so that always the correct _arithmetics is
called later that method.

## NDArithmeticMixin._prepare_then_do_arithmetic#if:isinstance(self_or_cls, NDArithmeticMixin)/else/assign:cls {lead}
It was used as classmethod so self_or_cls represents the cls

## NDArithmeticMixin._prepare_then_do_arithmetic#if:isinstance(self_or_cls, NDArithmeticMixin)/else/if:operand2 is None {lead}
It was called on the class so we expect two operands!

## NDArithmeticMixin._prepare_then_do_arithmetic#if:isinstance(self_or_cls, NDArithmeticMixin)/else/assign:operand {lead}
Convert to this class. See above comment why.

## NDArithmeticMixin._prepare_then_do_arithmetic#if:operand2 is not None and not issubclass( operand2.__class__, NDArithmeticMixin ) {lead}
At this point operand, operand2, kwargs and cls are determined.

## NDArithmeticMixin._prepare_then_do_arithmetic#if:operand2 is not None and not issubclass( operand2.__class__, NDArithmeticMixin )/assign:operand2 {lead}
Let's try to convert operand2 to the class of operand to allow for
arithmetic operations with numbers, lists, numpy arrays, numpy masked
arrays, astropy quantities, masked quantities and of other subclasses
of NDData.

## NDArithmeticMixin._prepare_then_do_arithmetic#if:operand2 is not None and not issubclass( operand2.__class__, NDArithmeticMixin )/assign:result, init_kwds {lead}
Now call the _arithmetics method to do the arithmetic.

## NDArithmeticMixin._prepare_then_do_arithmetic#if:operand2 is not None and not issubclass( operand2.__class__, NDArithmeticMixin )/elif:issubclass(operand2.__class__, NDArithmeticMixin)/assign:result, init_kwds {lead}
calling as class method:

## NDArithmeticMixin._prepare_then_do_arithmetic#if:operand2 is not None and not issubclass( operand2.__class__, NDArithmeticMixin )/else/assign:result, init_kwds {lead}
otherwise call the _arithmetic method on self for a collapse operation:
for collapse operations, use astropy.utils.masked rather than handle_mask

## NDArithmeticMixin._prepare_then_do_arithmetic#return {lead}
Return a new class based on the result
