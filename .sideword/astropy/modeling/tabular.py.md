---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _Tabular {doc}

    Returns an interpolated lookup table value.

    Parameters
    ----------
    points : tuple of ndarray of float, optional
        The points defining the regular grid in n dimensions.
        ndarray must have shapes (m1, ), ..., (mn, ),
    lookup_table : array-like
        The data on a regular grid in n dimensions.
        Must have shapes (m1, ..., mn, ...)
    method : str, optional
        The method of interpolation to perform. Supported are "linear" and
        "nearest", and "splinef2d". "splinef2d" is only supported for
        2-dimensional data. Default is "linear".
    bounds_error : bool, optional
        If True, when interpolated values are requested outside of the
        domain of the input data, a ValueError is raised.
        If False, then ``fill_value`` is used.
    fill_value : float or `~astropy.units.Quantity`, optional
        If provided, the value to use for points outside of the
        interpolation domain. If None, values outside
        the domain are extrapolated.  Extrapolation is not supported by method
        "splinef2d". If Quantity is given, it will be converted to the unit of
        ``lookup_table``, if applicable.

    Returns
    -------
    value : ndarray
        Interpolated values at input coordinates.

    Raises
    ------
    ImportError
        Scipy is not installed.

    Notes
    -----
    Uses `scipy.interpolate.interpn`.

    

## _Tabular.evaluate {doc}

        Return the interpolated values at the input coordinates.

        Parameters
        ----------
        inputs : list of scalar or list of ndarray
            Input coordinates. The number of inputs must be equal
            to the dimensions of the lookup table.
        

## _Tabular.evaluate#if:isinstance(self.lookup_table, u.Quantity) and not isinstance( self.points[0], u.Quantity ) {lead}
return_units not respected when points has no units

## _Tabular.inverse#if:self.n_inputs == 1/if:np.all(np.diff(self.lookup_table) > 0) {lead}
If the wavelength array is descending instead of ascending, both
points and lookup_table need to be reversed in the inverse transform
for scipy.interpolate to work properly

## _Tabular.inverse#if:self.n_inputs == 1/if:np.all(np.diff(self.lookup_table) > 0)/assign:points {lead}
ascending case

## _Tabular.inverse#if:self.n_inputs == 1/if:np.all(np.diff(self.lookup_table) > 0)/elif:np.all(np.diff(self.lookup_table) < 0)/assign:points {lead}
descending case, reverse order

## _Tabular.inverse#if:self.n_inputs == 1/if:np.all(np.diff(self.lookup_table) > 0)/else/raise:NotImplementedError {lead}
equal-valued or double-valued lookup_table
