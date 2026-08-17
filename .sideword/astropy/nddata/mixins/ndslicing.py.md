---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst
This module implements the Slicing mixin to the NDData class.

## NDSlicingMixin.__getitem__#if:self.data.shape == () {lead}
Abort slicing if the data is a single scalar.

## NDSlicingMixin.__getitem__#assign:kwargs {lead}
Let the other methods handle slicing.

## NDSlicingMixin._slice {doc}
Collects the sliced attributes and passes them back as `dict`.

        It passes uncertainty, mask and wcs to their appropriate ``_slice_*``
        method, while ``meta`` and ``unit`` are simply taken from the original.
        The data is assumed to be sliceable and is sliced directly.

        When possible the return should *not* be a copy of the data but a
        reference.

        Parameters
        ----------
        item : slice
            The slice passed to ``__getitem__``.

        Returns
        -------
        dict :
            Containing all the attributes after slicing - ready to
            use them to create ``self.__class__.__init__(**kwargs)`` in
            ``__getitem__``.
        

## NDSlicingMixin._slice#assign:kwargs['uncertainty'] {lead}
Try to slice some attributes

## NDSlicingMixin._slice#assign:kwargs['unit'] {lead}
Attributes which are copied and not intended to be sliced

## NDSlicingMixin._slice_uncertainty#try/except:TypeError/call:log.info {lead}
Catching TypeError in case the object has no __getitem__ method.
But let IndexError raise.

## NDSlicingMixin._handle_wcs_slicing_error {lead}
Implement this in a method to allow subclasses to customise the error.
