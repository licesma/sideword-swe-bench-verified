---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst
This module contains a class equivalent to pre-1.0 NDData.

## NDDataArray {doc}

    An ``NDData`` object with arithmetic. This class is functionally equivalent
    to ``NDData`` in astropy  versions prior to 1.0.

    The key distinction from raw numpy arrays is the presence of
    additional metadata such as uncertainties, a mask, units, flags,
    and/or a coordinate system.

    Parameters
    -----------
    data : `~numpy.ndarray` or `NDData`
        The actual data contained in this `NDData` object. Not that this
        will always be copies by *reference* , so you should make copy
        the ``data`` before passing it in if that's the  desired behavior.

    uncertainty : `~astropy.nddata.NDUncertainty`, optional
        Uncertainties on the data.

    mask : `~numpy.ndarray`-like, optional
        Mask for the data, given as a boolean Numpy array or any object that
        can be converted to a boolean Numpy array with a shape
        matching that of the data. The values must be ``False`` where
        the data is *valid* and ``True`` when it is not (like Numpy
        masked arrays). If ``data`` is a numpy masked array, providing
        ``mask`` here will causes the mask from the masked array to be
        ignored.

    flags : `~numpy.ndarray`-like or `~astropy.nddata.FlagCollection`, optional
        Flags giving information about each pixel. These can be specified
        either as a Numpy array of any type (or an object which can be converted
        to a Numpy array) with a shape matching that of the
        data, or as a `~astropy.nddata.FlagCollection` instance which has a
        shape matching that of the data.

    wcs : undefined, optional
        WCS-object containing the world coordinate system for the data.

        .. warning::
            This is not yet defind because the discussion of how best to
            represent this class's WCS system generically is still under
            consideration. For now just leave it as None

    meta : `dict`-like object, optional
        Metadata for this object.  "Metadata" here means all information that
        is included with this object but not part of any other attribute
        of this particular object.  e.g., creation date, unique identifier,
        simulation parameters, exposure time, telescope name, etc.

    unit : `~astropy.units.UnitBase` instance or str, optional
        The units of the data.


    Raises
    ------
    ValueError :
        If the `uncertainty` or `mask` inputs cannot be broadcast (e.g., match
        shape) onto ``data``.
    

## NDDataArray.__init__#call:super().__init__ {lead}
Initialize with the parent...

## NDDataArray.__init__#assign:self.uncertainty {lead}
...then reset uncertainty to force it to go through the
setter logic below. In base NDData all that is done is to
set self._uncertainty to whatever uncertainty is passed in.

## NDDataArray.__init__#assign:self.mask {lead}
Same thing for mask.

## NDDataArray.__init__#if:isinstance(data, NDDataArray) {lead}
Initial flags because it is no longer handled in NDData
or NDDataBase.

## NDDataArray.uncertainty~1#decorator:property {lead}
Implement uncertainty as NDUncertainty to support propagation of
uncertainties in arithmetic operations

## NDDataArray.uncertainty~2#if:value is not None/if:isinstance(value, NDUncertainty)/if:self.unit and value._unit/elif:not self.unit and value._unit/raise:ValueError {lead}
Raise an error if uncertainty has unit and data does not

## NDDataArray.unit~1#decorator:property {lead}
Override unit so that we can add a setter.

## NDDataArray.unit~2#try/except:AttributeError/pass {lead}
raised if self._unit has not been set yet, in which case the
warning is irrelevant

## NDDataArray.mask~1#decorator:property {lead}
Implement mask in a way that converts nicely to a numpy masked array

## NDDataArray.mask~2#if:(value is not None) and (value is not np.ma.nomask) {lead}
Check that value is not either type of null mask.

## NDDataArray.mask~2#if:(value is not None) and (value is not np.ma.nomask)/else/assign:self._mask {lead}
internal representation should be one numpy understands

## NDDataArray.shape {doc}

        shape tuple of this object's data.
        

## NDDataArray.size {doc}

        integer size of this object's data.
        

## NDDataArray.dtype {doc}

        `numpy.dtype` of this object's data.
        

## NDDataArray.ndim {doc}

        integer dimensions of this object's data
        

## NDDataArray.__array__ {doc}

        This allows code that requests a Numpy array to use an NDData
        object as a Numpy array.
        

## NDDataArray.__array_prepare__ {doc}

        This ensures that a masked array is returned if self is masked.
        

## NDDataArray.convert_unit_to {doc}

        Returns a new `NDData` object whose values have been converted
        to a new unit.

        Parameters
        ----------
        unit : `astropy.units.UnitBase` instance or str
            The unit to convert to.

        equivalencies : list of equivalence pairs, optional
           A list of equivalence pairs to try if the units are not
           directly convertible.  See :ref:`unit_equivalencies`.

        Returns
        -------
        result : `~astropy.nddata.NDData`
            The resulting dataset

        Raises
        ------
        UnitsError
            If units are inconsistent.

        

## NDDataArray.convert_unit_to#if:self.uncertainty is not None/assign:uncertainty {lead}
should work for any uncertainty class

## NDDataArray.convert_unit_to#assign:result {lead}
Call __class__ in case we are dealing with an inherited type
