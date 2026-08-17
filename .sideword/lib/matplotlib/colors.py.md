---
style: numpy
---

## <module> {doc}

A module for converting numbers or color arguments to *RGB* or *RGBA*.

*RGB* and *RGBA* are sequences of, respectively, 3 or 4 floats in the
range 0-1.

This module includes functions and classes for color specification
conversions, and for mapping numbers to colors in a 1-D array of colors called
a colormap.

Mapping data onto colors using a colormap typically involves two steps:
a data array is first mapped onto the range 0-1 using a subclass of
:class:`Normalize`, then this number is mapped to a color using
a subclass of :class:`Colormap`.  Two are provided here:
:class:`LinearSegmentedColormap`, which uses piecewise-linear interpolation
to define colormaps, and :class:`ListedColormap`, which makes a colormap
from a list of colors.

.. seealso::

  :doc:`/tutorials/colors/colormap-manipulation` for examples of how to
  make colormaps and

  :doc:`/tutorials/colors/colormaps` for a list of built-in colormaps.

  :doc:`/tutorials/colors/colormapnorms` for more details about data
  normalization

  More colormaps are available at palettable_.

The module also provides functions for checking whether an object can be
interpreted as a color (:func:`is_color_like`), for converting such an object
to an RGBA tuple (:func:`to_rgba`) or to an HTML-like hex string in the
`#rrggbb` format (:func:`to_hex`), and a sequence of colors to an `(n, 4)`
RGBA array (:func:`to_rgba_array`).  Caching is used for efficiency.

Matplotlib recognizes the following formats to specify a color:

* an RGB or RGBA tuple of float values in ``[0, 1]`` (e.g., ``(0.1, 0.2, 0.5)``
  or ``(0.1, 0.2, 0.5, 0.3)``);
* a hex RGB or RGBA string (e.g., ``'#0f0f0f'`` or ``'#0f0f0f80'``;
  case-insensitive);
* a string representation of a float value in ``[0, 1]`` inclusive for gray
  level (e.g., ``'0.5'``);
* one of ``{'b', 'g', 'r', 'c', 'm', 'y', 'k', 'w'}``;
* a X11/CSS4 color name (case-insensitive);
* a name from the `xkcd color survey`_, prefixed with ``'xkcd:'`` (e.g.,
  ``'xkcd:sky blue'``; case insensitive);
* one of the Tableau Colors from the 'T10' categorical palette (the default
  color cycle): ``{'tab:blue', 'tab:orange', 'tab:green', 'tab:red',
  'tab:purple', 'tab:brown', 'tab:pink', 'tab:gray', 'tab:olive', 'tab:cyan'}``
  (case-insensitive);
* a "CN" color spec, i.e. `'C'` followed by a number, which is an index into
  the default property cycle (``matplotlib.rcParams['axes.prop_cycle']``); the
  indexing is intended to occur at rendering time, and defaults to black if the
  cycle does not include color.

.. _palettable: https://jiffyclub.github.io/palettable/
.. _xkcd color survey: https://xkcd.com/color/rgb/


## <module>#call:_colors_full_map.update~1 {lead}
Set by reverse priority order.

## get_named_colors_mapping {doc}
Return the global mapping of names to named colors.

## _is_nth_color {doc}
Return whether *c* can be interpreted as an item in the color cycle.

## is_color_like {doc}
Return whether *c* can be interpreted as an RGB(A) color.

## is_color_like#if:_is_nth_color(c) {lead}
Special-case nth color syntax because it cannot be parsed during setup.

## same_color {doc}

    Compare two colors to see if they are the same.

    Parameters
    ----------
    c1, c2 : Matplotlib colors

    Returns
    -------
    bool
        ``True`` if *c1* and *c2* are the same color, otherwise ``False``.
    

## to_rgba {doc}

    Convert *c* to an RGBA color.

    Parameters
    ----------
    c : Matplotlib color or ``np.ma.masked``

    alpha : scalar, optional
        If *alpha* is not ``None``, it forces the alpha value, except if *c* is
        ``"none"`` (case-insensitive), which always maps to ``(0, 0, 0, 0)``.

    Returns
    -------
    tuple
        Tuple of ``(r, g, b, a)`` scalars.
    

## to_rgba#if:_is_nth_color(c) {lead}
Special-case nth color syntax because it should not be cached.

## to_rgba#try/except:(KeyError, TypeError) {trail}
Not in cache, or unhashable.

## to_rgba#if:rgba is None {trail}
Suppress exception chaining of cache lookup failure.

## _to_rgba_no_colorcycle {doc}
Convert *c* to an RGBA color, with no support for color-cycle syntax.

    If *alpha* is not ``None``, it forces the alpha value, except if *c* is
    ``"none"`` (case-insensitive), which always maps to ``(0, 0, 0, 0)``.
    

## _to_rgba_no_colorcycle#if:isinstance(c, str)~1/try {lead}
Named color.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~1/try/assign:c {lead}
This may turn c into a non-string, so we check again below.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~2/assign:match~1 {lead}
hex color with no alpha.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~2/assign:match~2 {lead}
hex color with alpha.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~2/try {lead}
string gray.

## _to_rgba_no_colorcycle#assign:c~1 {lead}
tuple color.

## _to_rgba_no_colorcycle#if:not np.can_cast(c.dtype, float, "same_kind") or c.ndim != 1/raise:ValueError {lead}
Test the dtype explicitly as `map(float, ...)`, `np.array(...,
float)` and `np.array(...).astype(float)` all convert "0.5" to 0.5.
Test dimensionality to reject single floats.

## _to_rgba_no_colorcycle#assign:c~2 {lead}
Return a tuple to prevent the cached value from being modified.

## to_rgba_array {doc}
Convert *c* to a (n, 4) array of RGBA colors.

    If *alpha* is not ``None``, it forces the alpha value.  If *c* is
    ``"none"`` (case-insensitive) or an empty list, an empty array is returned.
    If *c* is a masked array, an ndarray is returned with a (0, 0, 0, 0)
    row for each masked value or row in *c*.
    

## to_rgba_array#if:isinstance(c, np.ndarray) and c.dtype.kind in "if" and c.ndim == 2 and c.shape[1] in [3, 4] {lead}
Special-case inputs that are already arrays, for performance.  (If the
array has the wrong kind or shape, raise the error during one-at-a-time
conversion.)

## to_rgba_array#if:cbook._str_lower_equal(c, "none") {lead}
Handle single values.
Note that this occurs *after* handling inputs that are already arrays, as
`to_rgba(c, alpha)` (below) is expensive for such inputs, due to the need
to format the array in the ValueError message(!).

## to_rgba_array#assign:result {lead}
Convert one at a time.

## to_rgb {doc}
Convert *c* to an RGB color, silently dropping the alpha channel.

## to_hex {doc}
Convert *c* to a hex color.

    Uses the ``#rrggbb`` format if *keep_alpha* is False (the default),
    ``#rrggbbaa`` otherwise.
    

## cnames {lead}
\## Backwards-compatible color-conversion API

## ColorConverter {doc}

    This class is only kept for backwards compatibility.

    Its functionality is entirely provided by module-level functions.
    

## makeMappingArray {lead}
\## End of backwards-compatible color-conversion API

## makeMappingArray {doc}
Create an *N* -element 1-d lookup table.

    This assumes a mapping :math:`f : [0, 1] \rightarrow [0, 1]`. The returned
    data is an array of N values :math:`y = f(x)` where x is sampled from
    [0, 1].

    By default (*gamma* = 1) x is equidistantly sampled from [0, 1]. The
    *gamma* correction factor :math:`\gamma` distorts this equidistant
    sampling by :math:`x \rightarrow x^\gamma`.

    Parameters
    ----------
    N : int
        The number of elements of the created lookup table.
        This must be N >= 1.
    data : Mx3 array-like or callable
        Defines the mapping :math:`f`.

        If a Mx3 array-like, the rows define values (x, y0, y1). The x values
        must start with x=0, end with x=1, and all x values be in increasing
        order.

        A value between :math:`x_i` and :math:`x_{i+1}` is mapped to the range
        :math:`y^1_{i-1} \ldots y^0_i` by linear interpolation.

        For the simple case of a y-continuous mapping, y0 and y1 are identical.

        The two values of y are to allow for discontinuous mapping functions.
        E.g. a sawtooth with a period of 0.2 and an amplitude of 1 would be::

            [(0, 1, 0), (0.2, 1, 0), (0.4, 1, 0), ..., [(1, 1, 0)]

        In the special case of ``N == 1``, by convention the returned value
        is y0 for x == 1.

        If *data* is a callable, it must accept and return numpy arrays::

           data(x : ndarray) -> ndarray

        and map values between 0 - 1 to 0 - 1.
    gamma : float
        Gamma correction factor for input distribution x of the mapping.

        See also https://en.wikipedia.org/wiki/Gamma_correction.

    Returns
    -------
    lut : array
        The lookup table where ``lut[x * (N-1)]`` gives the closest value
        for values of x between 0 and 1.

    Notes
    -----
    This function is internally used for `.LinearSegmentedColormaps`.
    

## makeMappingArray#if:N == 1 {lead}
begin generation of lookup table

## makeMappingArray#if:N == 1/assign:lut {lead}
convention: use the y = f(x=1) value for a 1-element lookup table

## makeMappingArray#return {lead}
ensure that the lut is confined to values between 0 and 1 by clipping it

## Colormap {doc}

    Baseclass for all scalar to RGBA mappings.

    Typically Colormap instances are used to convert data values (floats) from
    the interval ``[0, 1]`` to the RGBA color that the respective Colormap
    represents. For scaling of data into the ``[0, 1]`` interval see
    :class:`matplotlib.colors.Normalize`. It is worth noting that
    :class:`matplotlib.cm.ScalarMappable` subclasses make heavy use of this
    ``data->normalize->map-to-color`` processing chain.

    

## Colormap.__init__ {doc}

        Parameters
        ----------
        name : str
            The name of the colormap.
        N : int
            The number of rgb quantization levels.

        

## Colormap.N#arg:N {trail}
ensure that N is always int

## Colormap._rgba_bad#item:0.0~1 {trail}
If bad, don't paint anything.

## Colormap.colorbar_extend {lead}
: When this colormap exists on a scalar mappable and colorbar_extend
: is not False, colorbar creation will pick up ``colorbar_extend`` as
: the default value for the ``extend`` keyword in the
: :class:`matplotlib.colorbar.Colorbar` constructor.

## Colormap.__call__ {doc}

        Parameters
        ----------
        X : scalar, ndarray
            The data value(s) to convert to RGBA.
            For floats, X should be in the interval ``[0.0, 1.0]`` to
            return the RGBA values ``X*100`` percent along the Colormap line.
            For integers, X should be in the interval ``[0, Colormap.N)`` to
            return RGBA values *indexed* from the Colormap with index ``X``.
        alpha : float, None
            Alpha must be a scalar between 0 and 1, or None.
        bytes : bool
            If False (default), the returned RGBA values will be floats in the
            interval ``[0, 1]`` otherwise they will be uint8s in the interval
            ``[0, 255]``.

        Returns
        -------
        Tuple of RGBA values if X is scalar, otherwise an array of
        RGBA values with a shape of ``X.shape + (4, )``.

        

## Colormap.__call__#if:not self._isinit {lead}
See class docstring for arg/kwarg documentation.

## Colormap.__call__#if:not np.iterable(X)/else/assign:xma/arg:X {trail}
Copy here to avoid side effects.

## Colormap.__call__#if:not np.iterable(X)/else/assign:mask_bad {trail}
Mask will be used below.

## Colormap.__call__#if:not np.iterable(X)/else/assign:xa {trail}
Fill to avoid infs, etc.

## Colormap.__call__#if:not xa.dtype.isnative {lead}
Calculations with native byteorder are faster, and avoid a
bug that otherwise can occur with putmask when the last
argument is a numpy scalar.

## Colormap.__call__#if:xa.dtype.kind == "f"/assign:xa[xa < 0] {lead}
Negative values are out of range, but astype(int) would truncate
them towards zero.

## Colormap.__call__#if:xa.dtype.kind == "f"/assign:xa[xa == self.N] {lead}
xa == 1 (== N after multiplication) is not out of range.

## Colormap.__call__#if:xa.dtype.kind == "f"/call:np.clip {lead}
Avoid converting large positive values to negative integers.

## Colormap.__call__#assign:xa[xa > self.N - 1] {lead}
Set the over-range indices before the under-range;
otherwise the under-range values get converted to over-range.

## Colormap.__call__#if:bytes/else/assign:lut {trail}
Don't let alpha modify original _lut.

## Colormap.__call__#if:alpha is not None/if:(lut[-1] == 0).all()/assign:lut[:-1, -1] {post}
All zeros is taken as a flag for the default bad
color, which is no color--fully transparent.  We
don't want to override this.

## Colormap.__call__#if:alpha is not None/if:(lut[-1] == 0).all()/else/assign:lut[:, -1] {post}
If the bad value is set to have a color, then we
override its alpha just as for any other value.

## Colormap.__copy__ {doc}
Create new object with the same class, update attributes
        

## Colormap.set_bad {doc}
Set color to be used for masked values.
        

## Colormap.set_under {doc}
Set color to be used for low out-of-range values.
           Requires norm.clip = False
        

## Colormap.set_over {doc}
Set color to be used for high out-of-range values.
           Requires norm.clip = False
        

## Colormap._init {doc}
Generate the lookup table, self._lut

## Colormap._resample {doc}

        Return a new color map with *lutsize* entries.
        

## Colormap.reversed {doc}

        Make a reversed instance of the Colormap.

        .. note:: Function not implemented for base class.

        Parameters
        ----------
        name : str, optional
            The name for the reversed colormap. If it's None the
            name will be the name of the parent colormap + "_r".

        See Also
        --------
        LinearSegmentedColormap.reversed
        ListedColormap.reversed
        

## LinearSegmentedColormap {doc}

    Colormap objects based on lookup tables using linear segments.

    The lookup table is generated using linear interpolation for each
    primary color, with the 0-1 domain divided into any number of
    segments.
    

## LinearSegmentedColormap.__init__ {doc}

        Create color map from linear mapping segments

        segmentdata argument is a dictionary with a red, green and blue
        entries. Each entry should be a list of *x*, *y0*, *y1* tuples,
        forming rows in a table. Entries for alpha are optional.

        Example: suppose you want red to increase from 0 to 1 over
        the bottom half, green to do the same over the middle half,
        and blue over the top half.  Then you would use::

            cdict = {'red':   [(0.0,  0.0, 0.0),
                               (0.5,  1.0, 1.0),
                               (1.0,  1.0, 1.0)],

                     'green': [(0.0,  0.0, 0.0),
                               (0.25, 0.0, 0.0),
                               (0.75, 1.0, 1.0),
                               (1.0,  1.0, 1.0)],

                     'blue':  [(0.0,  0.0, 0.0),
                               (0.5,  0.0, 0.0),
                               (1.0,  1.0, 1.0)]}

        Each row in the table for a given color is a sequence of
        *x*, *y0*, *y1* tuples.  In each sequence, *x* must increase
        monotonically from 0 to 1.  For any input value *z* falling
        between *x[i]* and *x[i+1]*, the output value of a given color
        will be linearly interpolated between *y1[i]* and *y0[i+1]*::

            row i:   x  y0  y1
                           /
                          /
            row i+1: x  y0  y1

        Hence y0 in the first row and y1 in the last row are never used.

        See Also
        --------
        LinearSegmentedColormap.from_list
            Static method; factory function for generating a smoothly-varying
            LinearSegmentedColormap.

        makeMappingArray
            For information about making a mapping array.
        

## LinearSegmentedColormap.monochrome {lead}
True only if all colors in map are identical; needed for contouring.

## LinearSegmentedColormap.set_gamma {doc}

        Set a new gamma value and regenerate color map.
        

## LinearSegmentedColormap.from_list {doc}

        Make a linear segmented colormap with *name* from a sequence
        of *colors* which evenly transitions from colors[0] at val=0
        to colors[-1] at val=1.  *N* is the number of rgb quantization
        levels.
        Alternatively, a list of (value, color) tuples can be given
        to divide the range unevenly.
        

## LinearSegmentedColormap.from_list#if:isinstance(colors[0], Sized) and len(colors[0]) == 2 and not isinstance(colors[0], str)/assign:vals, colors {lead}
List of value, color pairs

## LinearSegmentedColormap._resample {doc}

        Return a new color map with *lutsize* entries.
        

## LinearSegmentedColormap.reversed {doc}

        Make a reversed instance of the Colormap.

        Parameters
        ----------
        name : str, optional
            The name for the reversed colormap. If it's None the
            name will be the name of the parent colormap + "_r".

        Returns
        -------
        LinearSegmentedColormap
            The reversed colormap.
        

## LinearSegmentedColormap.reversed.factory {lead}
Function factory needed to deal with 'late binding' issue.

## ListedColormap {doc}

    Colormap object generated from a list of colors.

    This may be most useful when indexing directly into a colormap,
    but it can also be used to generate special colormaps for ordinary
    mapping.

    Parameters
    ----------
    colors : list, array
        List of Matplotlib color specifications, or an equivalent Nx3 or Nx4
        floating point array (*N* rgb or rgba values).
    name : str, optional
        String to identify the colormap.
    N : int, optional
        Number of entries in the map. The default is *None*, in which case
        there is one colormap entry for each element in the list of colors.
        If::

            N < len(colors)

        the list will be truncated at *N*. If::

            N > len(colors)

        the list will be extended by repetition.
    

## ListedColormap.monochrome {trail}
True only if all colors in map are

## ListedColormap.monochrome {post}
identical; needed for contouring.

## ListedColormap._resample {doc}

        Return a new color map with *lutsize* entries.
        

## ListedColormap.reversed {doc}

        Make a reversed instance of the Colormap.

        Parameters
        ----------
        name : str, optional
            The name for the reversed colormap. If it's None the
            name will be the name of the parent colormap + "_r".

        Returns
        -------
        ListedColormap
            A reversed instance of the colormap.
        

## Normalize {doc}

    A class which, when called, can normalize data into
    the ``[0.0, 1.0]`` interval.

    

## Normalize.__init__ {doc}

        If *vmin* or *vmax* is not given, they are initialized from the
        minimum and maximum value respectively of the first input
        processed.  That is, *__call__(A)* calls *autoscale_None(A)*.
        If *clip* is *True* and the given value falls outside the range,
        the returned value will be 0 or 1, whichever is closer.
        Returns 0 if::

            vmin==vmax

        Works with scalars or arrays, including masked arrays.  If
        *clip* is *True*, masked values are set to 1; otherwise they
        remain masked.  Clipping silently defeats the purpose of setting
        the over, under, and masked colors in the colormap, so it is
        likely to lead to surprises; therefore the default is
        *clip* = *False*.
        

## Normalize.process_value {doc}

        Homogenize the input *value* for easy and efficient normalization.

        *value* can be a scalar or sequence.

        Returns *result*, *is_scalar*, where *result* is a
        masked array matching *value*.  Float dtypes are preserved;
        integer types with two bytes or smaller are converted to
        np.float32, and larger types are converted to np.float64.
        Preserving float32 when possible, and using in-place operations,
        can greatly improve speed for large arrays.

        Experimental; we may want to add an option to force the
        use of float32.
        

## Normalize.process_value#if:np.issubdtype(dtype, np.integer) or dtype.type is np.bool_/assign:dtype {lead}
bool_/int8/int16 -> float32; int32/int64 -> float64

## Normalize.process_value#assign:mask {lead}
ensure data passed in as an ndarray subclass are interpreted as
an ndarray. See issue #6622.

## Normalize.__call__ {doc}

        Normalize *value* data in the ``[vmin, vmax]`` interval into
        the ``[0.0, 1.0]`` interval and return it.  *clip* defaults
        to *self.clip* (which defaults to *False*).  If not already
        initialized, *vmin* and *vmax* are initialized using
        *autoscale_None(value)*.
        

## Normalize.__call__#assign:(vmin,), _ {lead}
Convert at least to float, without losing precision.

## Normalize.__call__#if:vmin == vmax/call:result.fill/arg:0 {trail}
Or should it be all masked?  Or 0.5?

## Normalize.__call__#if:vmin == vmax/else/assign:resdat~1 {lead}
ma division is very slow; we can take a shortcut

## Normalize.autoscale {doc}
Set *vmin*, *vmax* to min, max of *A*.

## Normalize.autoscale_None {doc}
Autoscale only None-valued vmin or vmax.

## Normalize.scaled {doc}
Return whether vmin and vmax are set.

## DivergingNorm.autoscale_None {doc}

        Get vmin and vmax, and then clip at vcenter
        

## DivergingNorm.__call__ {doc}

        Map value to the interval [0, 1]. The clip argument is unused.
        

## DivergingNorm.__call__#call:self.autoscale_None/arg:result {trail}
sets self.vmin, self.vmax if None

## LogNorm {doc}
Normalize a given value to the 0-1 range on a log scale.

## LogNorm.__call__#if:vmin > vmax/else/assign:resdat~1 {lead}
in-place equivalent of above can be much faster

## LogNorm.autoscale#call:super().autoscale {lead}
docstring inherited.

## LogNorm.autoscale_None#call:super().autoscale_None {lead}
docstring inherited.

## SymLogNorm {doc}

    The symmetrical logarithmic scale is logarithmic in both the
    positive and negative directions from the origin.

    Since the values close to zero tend toward infinity, there is a
    need to have a range around zero that is linear.  The parameter
    *linthresh* allows the user to specify the size of this range
    (-*linthresh*, *linthresh*).
    

## SymLogNorm.__init__ {doc}

        *linthresh*:
        The range within which the plot is linear (to
        avoid having the plot go to infinity around zero).

        *linscale*:
        This allows the linear range (-*linthresh* to *linthresh*)
        to be stretched relative to the logarithmic range.  Its
        value is the number of decades to use for each half of the
        linear range.  For example, when *linscale* == 1.0 (the
        default), the space used for the positive and negative
        halves of the linear range will be equal to one decade in
        the logarithmic range. Defaults to 1.
        

## SymLogNorm.__call__#if:vmin > vmax/else/assign:resdat~1 {lead}
in-place equivalent of above can be much faster

## SymLogNorm._transform {doc}
Inplace transformation.

## SymLogNorm._inv_transform {doc}
Inverse inplace Transformation.

## SymLogNorm._transform_vmin_vmax {doc}
Calculates vmin and vmax in the transformed system.

## SymLogNorm.autoscale#call:super().autoscale {lead}
docstring inherited.

## SymLogNorm.autoscale_None#call:super().autoscale_None {lead}
docstring inherited.

## PowerNorm {doc}

    Linearly map a given value to the 0-1 range and then apply
    a power-law normalization over that range.
    

## BoundaryNorm {doc}

    Generate a colormap index based on discrete intervals.

    Unlike `Normalize` or `LogNorm`, `BoundaryNorm` maps values to integers
    instead of to the interval 0-1.

    Mapping to the 0-1 interval could have been done via piece-wise linear
    interpolation, but using integers seems simpler, and reduces the number of
    conversions back and forth between integer and floating point.
    

## BoundaryNorm.__init__ {doc}

        Parameters
        ----------
        boundaries : array-like
            Monotonically increasing sequence of boundaries
        ncolors : int
            Number of colors in the colormap to be used
        clip : bool, optional
            If clip is ``True``, out of range values are mapped to 0 if they
            are below ``boundaries[0]`` or mapped to ncolors - 1 if they are
            above ``boundaries[-1]``.

            If clip is ``False``, out of range values are mapped to -1 if
            they are below ``boundaries[0]`` or mapped to ncolors if they are
            above ``boundaries[-1]``. These are then converted to valid indices
            by :meth:`Colormap.__call__`.

        Notes
        -----
        *boundaries* defines the edges of bins, and data falling within a bin
        is mapped to the color with the same index.

        If the number of bins doesn't equal *ncolors*, the color is chosen
        by linear interpolation of the bin number onto color numbers.
        

## BoundaryNorm.__call__#if:is_scalar/assign:ret/arg:ret[0] {trail}
assume python scalar

## BoundaryNorm.inverse {doc}

        Raises
        ------
        ValueError
            BoundaryNorm is not invertible, so calling this method will always
            raise an error
        

## NoNorm {doc}

    Dummy replacement for `Normalize`, for the case where we want to use
    indices directly in a `~matplotlib.cm.ScalarMappable`.
    

## rgb_to_hsv {doc}

    Convert float rgb values (in the range [0, 1]), in a numpy array to hsv
    values.

    Parameters
    ----------
    arr : (..., 3) array-like
       All values must be in the range [0, 1]

    Returns
    -------
    hsv : (..., 3) ndarray
       Colors converted to hsv values in range [0, 1]
    

## rgb_to_hsv#if:arr.shape[-1] != 3 {lead}
check length of the last dimension, should be _some_ sort of rgb

## rgb_to_hsv#assign:arr~2/arg:dtype/arg:arr.dtype {trail}
Don't work on ints.

## rgb_to_hsv#assign:arr~2/arg:ndmin {trail}
In case input was 1D.

## rgb_to_hsv#assign:idx~1 {lead}
red is max

## rgb_to_hsv#assign:idx~2 {lead}
green is max

## rgb_to_hsv#assign:idx~3 {lead}
blue is max

## hsv_to_rgb {doc}

    Convert hsv values to rgb.

    Parameters
    ----------
    hsv : (..., 3) array-like
       All values assumed to be in range [0, 1]

    Returns
    -------
    rgb : (..., 3) ndarray
       Colors converted to RGB values in range [0, 1]
    

## hsv_to_rgb#if:hsv.shape[-1] != 3 {lead}
check length of the last dimension, should be _some_ sort of rgb

## hsv_to_rgb#assign:hsv~2/arg:dtype/arg:hsv.dtype {trail}
Don't work on ints.

## hsv_to_rgb#assign:hsv~2/arg:ndmin {trail}
In case input was 1D.

## _vector_magnitude#param:arr {post}
things that don't work here:
 * np.linalg.norm
   - doesn't broadcast in numpy 1.7
   - drops the mask from ma.array
 * using keepdims - broken on ma.array until 1.11.2
 * using sum - discards mask on ma.array unless entire vector is masked

## LightSource {doc}

    Create a light source coming from the specified azimuth and elevation.
    Angles are in degrees, with the azimuth measured
    clockwise from north and elevation up from the zero plane of the surface.

    The :meth:`shade` is used to produce "shaded" rgb values for a data array.
    :meth:`shade_rgb` can be used to combine an rgb image with
    The :meth:`shade_rgb`
    The :meth:`hillshade` produces an illumination map of a surface.
    

## LightSource.__init__ {doc}

        Specify the azimuth (measured clockwise from south) and altitude
        (measured up from the plane of the surface) of the light source
        in degrees.

        Parameters
        ----------
        azdeg : number, optional
            The azimuth (0-360, degrees clockwise from North) of the light
            source. Defaults to 315 degrees (from the northwest).
        altdeg : number, optional
            The altitude (0-90, degrees up from horizontal) of the light
            source.  Defaults to 45 degrees from horizontal.

        Notes
        -----
        For backwards compatibility, the parameters *hsv_min_val*,
        *hsv_max_val*, *hsv_min_sat*, and *hsv_max_sat* may be supplied at
        initialization as well.  However, these parameters will only be used if
        "blend_mode='hsv'" is passed into :meth:`shade` or :meth:`shade_rgb`.
        See the documentation for :meth:`blend_hsv` for more details.
        

## LightSource.direction {doc}
The unit vector direction towards the light source.

## LightSource.direction#assign:az {lead}
Azimuth is in degrees clockwise from North. Convert to radians
counterclockwise from East (mathematical notation).

## LightSource.hillshade {doc}

        Calculates the illumination intensity for a surface using the defined
        azimuth and elevation for the light source.

        This computes the normal vectors for the surface, and then passes them
        on to `shade_normals`

        Parameters
        ----------
        elevation : array-like
            A 2d array (or equivalent) of the height values used to generate an
            illumination map
        vert_exag : number, optional
            The amount to exaggerate the elevation values by when calculating
            illumination. This can be used either to correct for differences in
            units between the x-y coordinate system and the elevation
            coordinate system (e.g. decimal degrees vs meters) or to exaggerate
            or de-emphasize topographic effects.
        dx : number, optional
            The x-spacing (columns) of the input *elevation* grid.
        dy : number, optional
            The y-spacing (rows) of the input *elevation* grid.
        fraction : number, optional
            Increases or decreases the contrast of the hillshade.  Values
            greater than one will cause intermediate values to move closer to
            full illumination or shadow (and clipping any values that move
            beyond 0 or 1). Note that this is not visually or mathematically
            the same as vertical exaggeration.
        Returns
        -------
        intensity : ndarray
            A 2d array of illumination values between 0-1, where 0 is
            completely in shadow and 1 is completely illuminated.
        

## LightSource.hillshade#assign:dy {lead}
Because most image and raster GIS data has the first row in the array
as the "top" of the image, dy is implicitly negative.  This is
consistent to what `imshow` assumes, as well.

## LightSource.hillshade#assign:e_dy, e_dx {lead}
compute the normal vectors from the partial derivatives

## LightSource.hillshade#assign:normal~1 {lead}
.view is to keep subclasses

## LightSource.shade_normals {doc}

        Calculates the illumination intensity for the normal vectors of a
        surface using the defined azimuth and elevation for the light source.

        Imagine an artificial sun placed at infinity in some azimuth and
        elevation position illuminating our surface. The parts of the surface
        that slope toward the sun should brighten while those sides facing away
        should become darker.

        Parameters
        ----------
        fraction : number, optional
            Increases or decreases the contrast of the hillshade.  Values
            greater than one will cause intermediate values to move closer to
            full illumination or shadow (and clipping any values that move
            beyond 0 or 1). Note that this is not visually or mathematically
            the same as vertical exaggeration.

        Returns
        -------
        intensity : ndarray
            A 2d array of illumination values between 0-1, where 0 is
            completely in shadow and 1 is completely illuminated.
        

## LightSource.shade_normals#assign:imin, imax {lead}
Apply contrast stretch

## LightSource.shade_normals#if:(imax - imin) > 1e-6 {lead}
Rescale to 0-1, keeping range before contrast stretch
If constant slope, keep relative scaling (i.e. flat should be 0.5,
fully occluded 0, etc.)

## LightSource.shade_normals#if:(imax - imin) > 1e-6/assign:intensity~1 {lead}
Strictly speaking, this is incorrect. Negative values should be
clipped to 0 because they're fully occluded. However, rescaling
in this manner is consistent with the previous implementation and
visually appears better than a "hard" clip.

## LightSource.shade {doc}

        Combine colormapped data values with an illumination intensity map
        (a.k.a.  "hillshade") of the values.

        Parameters
        ----------
        data : array-like
            A 2d array (or equivalent) of the height values used to generate a
            shaded map.
        cmap : `~matplotlib.colors.Colormap` instance
            The colormap used to color the *data* array. Note that this must be
            a `~matplotlib.colors.Colormap` instance.  For example, rather than
            passing in `cmap='gist_earth'`, use
            `cmap=plt.get_cmap('gist_earth')` instead.
        norm : `~matplotlib.colors.Normalize` instance, optional
            The normalization used to scale values before colormapping. If
            None, the input will be linearly scaled between its min and max.
        blend_mode : {'hsv', 'overlay', 'soft'} or callable, optional
            The type of blending used to combine the colormapped data
            values with the illumination intensity.  Default is
            "overlay".  Note that for most topographic surfaces,
            "overlay" or "soft" appear more visually realistic. If a
            user-defined function is supplied, it is expected to
            combine an MxNx3 RGB array of floats (ranging 0 to 1) with
            an MxNx1 hillshade array (also 0 to 1).  (Call signature
            `func(rgb, illum, **kwargs)`) Additional kwargs supplied
            to this function will be passed on to the *blend_mode*
            function.
        vmin : scalar or None, optional
            The minimum value used in colormapping *data*. If *None* the
            minimum value in *data* is used. If *norm* is specified, then this
            argument will be ignored.
        vmax : scalar or None, optional
            The maximum value used in colormapping *data*. If *None* the
            maximum value in *data* is used. If *norm* is specified, then this
            argument will be ignored.
        vert_exag : number, optional
            The amount to exaggerate the elevation values by when calculating
            illumination. This can be used either to correct for differences in
            units between the x-y coordinate system and the elevation
            coordinate system (e.g. decimal degrees vs meters) or to exaggerate
            or de-emphasize topography.
        dx : number, optional
            The x-spacing (columns) of the input *elevation* grid.
        dy : number, optional
            The y-spacing (rows) of the input *elevation* grid.
        fraction : number, optional
            Increases or decreases the contrast of the hillshade.  Values
            greater than one will cause intermediate values to move closer to
            full illumination or shadow (and clipping any values that move
            beyond 0 or 1). Note that this is not visually or mathematically
            the same as vertical exaggeration.
        Additional kwargs are passed on to the *blend_mode* function.

        Returns
        -------
        rgba : ndarray
            An MxNx4 array of floats ranging between 0-1.
        

## LightSource.shade#assign:rgb0[..., :3] {lead}
Don't overwrite the alpha channel, if present.

## LightSource.shade_rgb {doc}

        Use this light source to adjust the colors of the *rgb* input array to
        give the impression of a shaded relief map with the given `elevation`.

        Parameters
        ----------
        rgb : array-like
            An (M, N, 3) RGB array, assumed to be in the range of 0 to 1.
        elevation : array-like
            An (M, N) array of the height values used to generate a shaded map.
        fraction : number
            Increases or decreases the contrast of the hillshade.  Values
            greater than one will cause intermediate values to move closer to
            full illumination or shadow (and clipping any values that move
            beyond 0 or 1). Note that this is not visually or mathematically
            the same as vertical exaggeration.
        blend_mode : {'hsv', 'overlay', 'soft'} or callable, optional
            The type of blending used to combine the colormapped data values
            with the illumination intensity.  For backwards compatibility, this
            defaults to "hsv". Note that for most topographic surfaces,
            "overlay" or "soft" appear more visually realistic. If a
            user-defined function is supplied, it is expected to combine an
            MxNx3 RGB array of floats (ranging 0 to 1) with an MxNx1 hillshade
            array (also 0 to 1).  (Call signature `func(rgb, illum, **kwargs)`)
            Additional kwargs supplied to this function will be passed on to
            the *blend_mode* function.
        vert_exag : number, optional
            The amount to exaggerate the elevation values by when calculating
            illumination. This can be used either to correct for differences in
            units between the x-y coordinate system and the elevation
            coordinate system (e.g. decimal degrees vs meters) or to exaggerate
            or de-emphasize topography.
        dx : number, optional
            The x-spacing (columns) of the input *elevation* grid.
        dy : number, optional
            The y-spacing (rows) of the input *elevation* grid.
        Additional kwargs are passed on to the *blend_mode* function.

        Returns
        -------
        shaded_rgb : ndarray
            An (m, n, 3) array of floats ranging between 0-1.
        

## LightSource.shade_rgb#assign:intensity~1 {lead}
Calculate the "hillshade" intensity.

## LightSource.shade_rgb#assign:lookup {lead}
Blend the hillshade and rgb data using the specified mode

## LightSource.shade_rgb#if:hasattr(intensity, 'mask') {lead}
Only apply result where hillshade intensity isn't masked

## LightSource.blend_hsv {doc}

        Take the input data array, convert to HSV values in the given colormap,
        then adjust those color values to give the impression of a shaded
        relief map with a specified light source.  RGBA values are returned,
        which can then be used to plot the shaded image with imshow.

        The color of the resulting image will be darkened by moving the (s,v)
        values (in hsv colorspace) toward (hsv_min_sat, hsv_min_val) in the
        shaded regions, or lightened by sliding (s,v) toward (hsv_max_sat
        hsv_max_val) in regions that are illuminated.  The default extremes are
        chose so that completely shaded points are nearly black (s = 1, v = 0)
        and completely illuminated points are nearly white (s = 0, v = 1).

        Parameters
        ----------
        rgb : ndarray
            An MxNx3 RGB array of floats ranging from 0 to 1 (color image).
        intensity : ndarray
            An MxNx1 array of floats ranging from 0 to 1 (grayscale image).
        hsv_max_sat : number, optional
            The maximum saturation value that the *intensity* map can shift the
            output image to. Defaults to 1.
        hsv_min_sat : number, optional
            The minimum saturation value that the *intensity* map can shift the
            output image to. Defaults to 0.
        hsv_max_val : number, optional
            The maximum value ("v" in "hsv") that the *intensity* map can shift
            the output image to. Defaults to 1.
        hsv_min_val : number, optional
            The minimum value ("v" in "hsv") that the *intensity* map can shift
            the output image to. Defaults to 0.

        Returns
        -------
        rgb : ndarray
            An MxNx3 RGB array representing the combined images.
        

## LightSource.blend_hsv#if:hsv_max_sat is None {lead}
Backward compatibility...

## LightSource.blend_hsv#assign:intensity~1 {lead}
Expects a 2D intensity array scaled between -1 to 1...

## LightSource.blend_hsv#assign:hsv {lead}
convert to rgb, then rgb to hsv

## LightSource.blend_hsv#call:np.putmask~1 {lead}
modify hsv values to simulate illumination.

## LightSource.blend_hsv#call:np.putmask~1/arg:hsv[:, :, 1]/item::~1 {trail}
i.e. A[mask] = B[mask].

## LightSource.blend_hsv#return {lead}
convert modified hsv back to rgb.

## LightSource.blend_soft_light {doc}

        Combines an rgb image with an intensity map using "soft light"
        blending.  Uses the "pegtop" formula.

        Parameters
        ----------
        rgb : ndarray
            An MxNx3 RGB array of floats ranging from 0 to 1 (color image).
        intensity : ndarray
            An MxNx1 array of floats ranging from 0 to 1 (grayscale image).

        Returns
        -------
        rgb : ndarray
            An MxNx3 RGB array representing the combined images.
        

## LightSource.blend_overlay {doc}

        Combines an rgb image with an intensity map using "overlay" blending.

        Parameters
        ----------
        rgb : ndarray
            An MxNx3 RGB array of floats ranging from 0 to 1 (color image).
        intensity : ndarray
            An MxNx1 array of floats ranging from 0 to 1 (grayscale image).

        Returns
        -------
        rgb : ndarray
            An MxNx3 RGB array representing the combined images.
        

## from_levels_and_colors {doc}

    A helper routine to generate a cmap and a norm instance which
    behave similar to contourf's levels and colors arguments.

    Parameters
    ----------
    levels : sequence of numbers
        The quantization levels used to construct the :class:`BoundaryNorm`.
        Value ``v`` is quantized to level ``i`` if ``lev[i] <= v < lev[i+1]``.
    colors : sequence of colors
        The fill color to use for each level. If `extend` is "neither" there
        must be ``n_level - 1`` colors. For an `extend` of "min" or "max" add
        one extra color, and for an `extend` of "both" add two colors.
    extend : {'neither', 'min', 'max', 'both'}, optional
        The behaviour when a value falls out of range of the given levels.
        See :func:`~matplotlib.pyplot.contourf` for details.

    Returns
    -------
    (cmap, norm) : tuple containing a :class:`Colormap` and a \
                   :class:`Normalize` instance
    
