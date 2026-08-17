---
style: numpy
---

## <module> {doc}

A module for converting numbers or color arguments to *RGB* or *RGBA*.

*RGB* and *RGBA* are sequences of, respectively, 3 or 4 floats in the
range 0-1.

This module includes functions and classes for color specification conversions,
and for mapping numbers to colors in a 1-D array of colors called a colormap.

Mapping data onto colors using a colormap typically involves two steps: a data
array is first mapped onto the range 0-1 using a subclass of `Normalize`,
then this number is mapped to a color using a subclass of `Colormap`.  Two
subclasses of `Colormap` provided here:  `LinearSegmentedColormap`, which uses
piecewise-linear interpolation to define colormaps, and `ListedColormap`, which
makes a colormap from a list of colors.

.. seealso::

  :doc:`/tutorials/colors/colormap-manipulation` for examples of how to
  make colormaps and

  :doc:`/tutorials/colors/colormaps` for a list of built-in colormaps.

  :doc:`/tutorials/colors/colormapnorms` for more details about data
  normalization

  More colormaps are available at palettable_.

The module also provides functions for checking whether an object can be
interpreted as a color (`is_color_like`), for converting such an object
to an RGBA tuple (`to_rgba`) or to an HTML-like hex string in the
"#rrggbb" format (`to_hex`), and a sequence of colors to an (n, 4)
RGBA array (`to_rgba_array`).  Caching is used for efficiency.

Colors that Matplotlib recognizes are listed at
:doc:`/tutorials/colors/colors`.

.. _palettable: https://jiffyclub.github.io/palettable/
.. _xkcd color survey: https://xkcd.com/color/rgb/


## <module>#call:_colors_full_map.update~1 {lead}
Set by reverse priority order.

## get_named_colors_mapping {doc}
Return the global mapping of names to named colors.

## ColorSequenceRegistry {doc}

    Container for sequences of colors that are known to Matplotlib by name.

    The universal registry instance is `matplotlib.color_sequences`. There
    should be no need for users to instantiate `.ColorSequenceRegistry`
    themselves.

    Read access uses a dict-like interface mapping names to lists of colors::

        import matplotlib as mpl
        cmap = mpl.color_sequences['tab10']

    The returned lists are copies, so that their modification does not change
    the global definition of the color sequence.

    Additional color sequences can be added via
    `.ColorSequenceRegistry.register`::

        mpl.color_sequences.register('rgb', ['r', 'g', 'b'])
    

## ColorSequenceRegistry.register {doc}

        Register a new color sequence.

        The color sequence registry stores a copy of the given *color_list*, so
        that future changes to the original list do not affect the registered
        color sequence. Think of this as the registry taking a snapshot
        of *color_list* at registration.

        Parameters
        ----------
        name : str
            The name for the color sequence.

        color_list : list of colors
            An iterable returning valid Matplotlib colors when iterating over.
            Note however that the returned color sequence will always be a
            list regardless of the input type.

        

## ColorSequenceRegistry.register#assign:color_list/arg:color_list {trail}
force copy and coerce type to list

## ColorSequenceRegistry.unregister {doc}

        Remove a sequence from the registry.

        You cannot remove built-in color sequences.

        If the name is not registered, returns with no error.
        

## _is_nth_color {doc}
Return whether *c* can be interpreted as an item in the color cycle.

## is_color_like {doc}
Return whether *c* can be interpreted as an RGB(A) color.

## is_color_like#if:_is_nth_color(c) {lead}
Special-case nth color syntax because it cannot be parsed during setup.

## _has_alpha_channel {doc}
Return whether *c* is a color with an alpha channel.

## _has_alpha_channel#return {lead}
4-element sequences are interpreted as r, g, b, a

## _check_color_like {doc}

    For each *key, value* pair in *kwargs*, check that *value* is color-like.
    

## same_color {doc}

    Return whether the colors *c1* and *c2* are the same.

    *c1*, *c2* can be single colors or lists/arrays of colors.
    

## same_color#assign:n1/arg:c1.shape[0] {trail}
'none' results in shape (0, 4), but is 1-elem

## same_color#assign:n2/arg:c2.shape[0] {trail}
'none' results in shape (0, 4), but is 1-elem

## same_color#return {lead}
The following shape test is needed to correctly handle comparisons with
'none', which results in a shape (0, 4) array and thus cannot be tested
via value comparison.

## to_rgba {doc}

    Convert *c* to an RGBA color.

    Parameters
    ----------
    c : Matplotlib color or ``np.ma.masked``

    alpha : float, optional
        If *alpha* is given, force the alpha value of the returned RGBA tuple
        to *alpha*.

        If None, the alpha value from *c* is used. If *c* does not have an
        alpha channel, then alpha defaults to 1.

        *alpha* is ignored for the color value ``"none"`` (case-insensitive),
        which always maps to ``(0, 0, 0, 0)``.

    Returns
    -------
    tuple
        Tuple of floats ``(r, g, b, a)``, where each channel (red, green, blue,
        alpha) can assume values between 0 and 1.
    

## to_rgba#if:_is_nth_color(c) {lead}
Special-case nth color syntax because it should not be cached.

## to_rgba#try/except:(KeyError, TypeError) {trail}
Not in cache, or unhashable.

## to_rgba#if:rgba is None {trail}
Suppress exception chaining of cache lookup failure.

## _to_rgba_no_colorcycle {doc}

    Convert *c* to an RGBA color, with no support for color-cycle syntax.

    If *alpha* is given, force the alpha value of the returned RGBA tuple
    to *alpha*. Otherwise, the alpha value from *c* is used, if it has alpha
    information, or defaults to 1.

    *alpha* is ignored for the color value ``"none"`` (case-insensitive),
    which always maps to ``(0, 0, 0, 0)``.
    

## _to_rgba_no_colorcycle#if:isinstance(c, str)~1/try {lead}
Named color.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~1/try/assign:c {lead}
This may turn c into a non-string, so we check again below.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~2/assign:match~1 {lead}
hex color in #rrggbb format.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~2/assign:match~2 {lead}
hex color in #rgb format, shorthand for #rrggbb.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~2/assign:match~3 {lead}
hex color with alpha in #rrggbbaa format.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~2/assign:match~4 {lead}
hex color with alpha in #rgba format, shorthand for #rrggbbaa.

## _to_rgba_no_colorcycle#if:isinstance(c, str)~2/try {lead}
string gray.

## _to_rgba_no_colorcycle#if:isinstance(c, np.ndarray) {lead}
turn 2-D array into 1-D array

## _to_rgba_no_colorcycle#if:not np.iterable(c) {lead}
tuple color.

## _to_rgba_no_colorcycle#if:not all(isinstance(x, Real) for x in c)/raise:ValueError {lead}
Checks that don't work: `map(float, ...)`, `np.array(..., float)` and
`np.array(...).astype(float)` would all convert "0.5" to 0.5.

## _to_rgba_no_colorcycle#assign:c {lead}
Return a tuple to prevent the cached value from being modified.

## to_rgba_array {doc}

    Convert *c* to a (n, 4) array of RGBA colors.

    Parameters
    ----------
    c : Matplotlib color or array of colors
        If *c* is a masked array, an `~numpy.ndarray` is returned with a
        (0, 0, 0, 0) row for each masked value or row in *c*.

    alpha : float or sequence of floats, optional
        If *alpha* is given, force the alpha value of the returned RGBA tuple
        to *alpha*.

        If None, the alpha value from *c* is used. If *c* does not have an
        alpha channel, then alpha defaults to 1.

        *alpha* is ignored for the color value ``"none"`` (case-insensitive),
        which always maps to ``(0, 0, 0, 0)``.

        If *alpha* is a sequence and *c* is a single color, *c* will be
        repeated to match the length of *alpha*.

    Returns
    -------
    array
        (n, 4) array of RGBA colors,  where each channel (red, green, blue,
        alpha) can assume values between 0 and 1.
    

## to_rgba_array#if:np.iterable(alpha) {lead}
Special-case inputs that are already arrays, for performance.  (If the
array has the wrong kind or shape, raise the error during one-at-a-time
conversion.)

## to_rgba_array#if:cbook._str_lower_equal(c, "none") {lead}
Handle single values.
Note that this occurs *after* handling inputs that are already arrays, as
`to_rgba(c, alpha)` (below) is expensive for such inputs, due to the need
to format the array in the ValueError message(!).

## to_rgba_array#if:isinstance(c, Sequence) {lead}
Quick path if the whole sequence can be directly converted to a numpy
array in one shot.

## to_rgb {doc}
Convert *c* to an RGB color, silently dropping the alpha channel.

## to_hex {doc}

    Convert *c* to a hex color.

    Parameters
    ----------
    c : :doc:`color </tutorials/colors/colors>` or `numpy.ma.masked`

    keep_alpha : bool, default: False
      If False, use the ``#rrggbb`` format, otherwise use ``#rrggbbaa``.

    Returns
    -------
    str
      ``#rrggbb`` or ``#rrggbbaa`` hex color string
    

## cnames {lead}
\## Backwards-compatible color-conversion API

## ColorConverter {doc}

    A class only kept for backwards compatibility.

    Its functionality is entirely provided by module-level functions.
    

## _create_lookup_table {lead}
\## End of backwards-compatible color-conversion API

## _create_lookup_table {doc}

    Create an *N* -element 1D lookup table.

    This assumes a mapping :math:`f : [0, 1] \rightarrow [0, 1]`. The returned
    data is an array of N values :math:`y = f(x)` where x is sampled from
    [0, 1].

    By default (*gamma* = 1) x is equidistantly sampled from [0, 1]. The
    *gamma* correction factor :math:`\gamma` distorts this equidistant
    sampling by :math:`x \rightarrow x^\gamma`.

    Parameters
    ----------
    N : int
        The number of elements of the created lookup table; at least 1.

    data : (M, 3) array-like or callable
        Defines the mapping :math:`f`.

        If a (M, 3) array-like, the rows define values (x, y0, y1).  The x
        values must start with x=0, end with x=1, and all x values be in
        increasing order.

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
    array
        The lookup table where ``lut[x * (N-1)]`` gives the closest value
        for values of x between 0 and 1.

    Notes
    -----
    This function is internally used for `.LinearSegmentedColormap`.
    

## _create_lookup_table#if:N == 1 {lead}
begin generation of lookup table

## _create_lookup_table#if:N == 1/assign:lut {lead}
convention: use the y = f(x=1) value for a 1-element lookup table

## _create_lookup_table#return {lead}
ensure that the lut is confined to values between 0 and 1 by clipping it

## Colormap {doc}

    Baseclass for all scalar to RGBA mappings.

    Typically, Colormap instances are used to convert data values (floats)
    from the interval ``[0, 1]`` to the RGBA color that the respective
    Colormap represents. For scaling of data into the ``[0, 1]`` interval see
    `matplotlib.colors.Normalize`. Subclasses of `matplotlib.cm.ScalarMappable`
    make heavy use of this ``data -> normalize -> map-to-color`` processing
    chain.
    

## Colormap.__init__ {doc}

        Parameters
        ----------
        name : str
            The name of the colormap.
        N : int
            The number of RGB quantization levels.
        

## Colormap.N#arg:N {trail}
ensure that N is always int

## Colormap._rgba_bad#item:0.0~1 {trail}
If bad, don't paint anything.

## Colormap.colorbar_extend {lead}
: When this colormap exists on a scalar mappable and colorbar_extend
: is not False, colorbar creation will pick up ``colorbar_extend`` as
: the default value for the ``extend`` keyword in the
: `matplotlib.colorbar.Colorbar` constructor.

## Colormap.__call__ {doc}

        Parameters
        ----------
        X : float or int, `~numpy.ndarray` or scalar
            The data value(s) to convert to RGBA.
            For floats, *X* should be in the interval ``[0.0, 1.0]`` to
            return the RGBA values ``X*100`` percent along the Colormap line.
            For integers, *X* should be in the interval ``[0, Colormap.N)`` to
            return RGBA values *indexed* from the Colormap with index ``X``.
        alpha : float or array-like or None
            Alpha must be a scalar between 0 and 1, a sequence of such
            floats with shape matching X, or None.
        bytes : bool
            If False (default), the returned RGBA values will be floats in the
            interval ``[0, 1]`` otherwise they will be uint8s in the interval
            ``[0, 255]``.

        Returns
        -------
        Tuple of RGBA values if X is scalar, otherwise an array of
        RGBA values with a shape of ``X.shape + (4, )``.
        

## Colormap.__call__#if:not xa.dtype.isnative/assign:xa {trail}
Native byteorder is faster.

## Colormap.__call__#if:xa.dtype.kind == "f"/assign:xa[xa == self.N] {lead}
xa == 1 (== N after multiplication) is not out of range.

## Colormap.__call__#assign:mask_under {lead}
Pre-compute the masks before casting to int (which can truncate
negative values to zero or wrap large floats to negative ints).

## Colormap.__call__#assign:mask_bad {lead}
If input was masked, get the bad mask from it; else mask out nans.

## Colormap.__call__#with:np.errstate(invalid="ignore")/assign:xa {lead}
We need this cast for unsigned ints as well as floats

## Colormap.__call__#if:alpha is not None/if:bytes/assign:alpha {trail}
Will be cast to uint8 upon assignment.

## Colormap.__call__#if:alpha is not None/if:(lut[-1] == 0).all() {lead}
If the "bad" color is all zeros, then ignore alpha input.

## Colormap.__eq__#if:not self._isinit {lead}
To compare lookup tables the Colormaps have to be initialized

## Colormap.get_bad {doc}
Get the color for masked values.

## Colormap.set_bad {doc}
Set the color for masked values.

## Colormap.get_under {doc}
Get the color for low out-of-range values.

## Colormap.set_under {doc}
Set the color for low out-of-range values.

## Colormap.get_over {doc}
Get the color for high out-of-range values.

## Colormap.set_over {doc}
Set the color for high out-of-range values.

## Colormap.set_extremes {doc}

        Set the colors for masked (*bad*) values and, when ``norm.clip =
        False``, low (*under*) and high (*over*) out-of-range values.
        

## Colormap.with_extremes {doc}

        Return a copy of the colormap, for which the colors for masked (*bad*)
        values and, when ``norm.clip = False``, low (*under*) and high (*over*)
        out-of-range values, have been set accordingly.
        

## Colormap._init {doc}
Generate the lookup table, ``self._lut``.

## Colormap.is_gray {doc}
Return whether the colormap is grayscale.

## Colormap.resampled {doc}
Return a new colormap with *lutsize* entries.

## Colormap.reversed {doc}

        Return a reversed instance of the Colormap.

        .. note:: This function is not implemented for the base class.

        Parameters
        ----------
        name : str, optional
            The name for the reversed colormap. If None, the
            name is set to ``self.name + "_r"``.

        See Also
        --------
        LinearSegmentedColormap.reversed
        ListedColormap.reversed
        

## Colormap._repr_png_ {doc}
Generate a PNG representation of the Colormap.

## Colormap._repr_html_ {doc}
Generate an HTML representation of the Colormap.

## Colormap.copy {doc}
Return a copy of the colormap.

## LinearSegmentedColormap {doc}

    Colormap objects based on lookup tables using linear segments.

    The lookup table is generated using linear interpolation for each
    primary color, with the 0-1 domain divided into any number of
    segments.
    

## LinearSegmentedColormap.__init__ {doc}

        Create colormap from linear mapping segments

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
        

## LinearSegmentedColormap.monochrome {lead}
True only if all colors in map are identical; needed for contouring.

## LinearSegmentedColormap.set_gamma {doc}
Set a new gamma value and regenerate colormap.

## LinearSegmentedColormap.from_list {doc}

        Create a `LinearSegmentedColormap` from a list of colors.

        Parameters
        ----------
        name : str
            The name of the colormap.
        colors : array-like of colors or array-like of (value, color)
            If only colors are given, they are equidistantly mapped from the
            range :math:`[0, 1]`; i.e. 0 maps to ``colors[0]`` and 1 maps to
            ``colors[-1]``.
            If (value, color) pairs are given, the mapping is from *value*
            to *color*. This can be used to divide the range unevenly.
        N : int
            The number of RGB quantization levels.
        gamma : float
        

## LinearSegmentedColormap.from_list#if:isinstance(colors[0], Sized) and len(colors[0]) == 2 and not isinstance(colors[0], str)/assign:vals, colors {lead}
List of value, color pairs

## LinearSegmentedColormap.resampled {doc}
Return a new colormap with *lutsize* entries.

## LinearSegmentedColormap._reverser#decorator:staticmethod {lead}
Helper ensuring picklability of the reversed cmap.

## LinearSegmentedColormap.reversed {doc}

        Return a reversed instance of the Colormap.

        Parameters
        ----------
        name : str, optional
            The name for the reversed colormap. If None, the
            name is set to ``self.name + "_r"``.

        Returns
        -------
        LinearSegmentedColormap
            The reversed colormap.
        

## LinearSegmentedColormap.reversed#assign:data_r {lead}
Using a partial object keeps the cmap picklable.

## LinearSegmentedColormap.reversed#assign:new_cmap._rgba_over {lead}
Reverse the over/under values too

## ListedColormap {doc}

    Colormap object generated from a list of colors.

    This may be most useful when indexing directly into a colormap,
    but it can also be used to generate special colormaps for ordinary
    mapping.

    Parameters
    ----------
    colors : list, array
        Sequence of Matplotlib color specifications (color names or RGB(A)
        values).
    name : str, optional
        String to identify the colormap.
    N : int, optional
        Number of entries in the map. The default is *None*, in which case
        there is one colormap entry for each element in the list of colors.
        If ::

            N < len(colors)

        the list will be truncated at *N*. If ::

            N > len(colors)

        the list will be extended by repetition.
    

## ListedColormap.monochrome {trail}
Are all colors identical? (for contour.py)

## ListedColormap.resampled {doc}
Return a new colormap with *lutsize* entries.

## ListedColormap.resampled#assign:new_cmap._rgba_over {lead}
Keep the over/under values too

## ListedColormap.reversed {doc}

        Return a reversed instance of the Colormap.

        Parameters
        ----------
        name : str, optional
            The name for the reversed colormap. If None, the
            name is set to ``self.name + "_r"``.

        Returns
        -------
        ListedColormap
            A reversed instance of the colormap.
        

## ListedColormap.reversed#assign:new_cmap._rgba_over {lead}
Reverse the over/under values too

## Normalize {doc}

    A class which, when called, linearly normalizes data into the
    ``[0.0, 1.0]`` interval.
    

## Normalize.__init__ {doc}

        Parameters
        ----------
        vmin, vmax : float or None
            If *vmin* and/or *vmax* is not given, they are initialized from the
            minimum and maximum value, respectively, of the first input
            processed; i.e., ``__call__(A)`` calls ``autoscale_None(A)``.

        clip : bool, default: False
            If ``True`` values falling outside the range ``[vmin, vmax]``,
            are mapped to 0 or 1, whichever is closer, and masked values are
            set to 1.  If ``False`` masked values remain masked.

            Clipping silently defeats the purpose of setting the over and
            under colors in a colormap, so it is likely to lead to
            surprises; therefore the default is ``clip=False``.

        Notes
        -----
        Returns 0 if ``vmin == vmax``.
        

## Normalize._changed {doc}

        Call this whenever the norm is changed to notify all the
        callback listeners to the 'changed' signal.
        

## Normalize.process_value {doc}

        Homogenize the input *value* for easy and efficient normalization.

        *value* can be a scalar or sequence.

        Returns
        -------
        result : masked array
            Masked array with the same shape as *value*.
        is_scalar : bool
            Whether *value* is a scalar.

        Notes
        -----
        Float dtypes are preserved; integer types with two bytes or smaller are
        converted to np.float32, and larger types are converted to np.float64.
        Preserving float32 when possible, and using in-place operations,
        greatly improves speed for large arrays.
        

## Normalize.process_value#if:np.issubdtype(dtype, np.integer) or dtype.type is np.bool_/assign:dtype {lead}
bool_/int8/int16 -> float32; int32/int64 -> float64

## Normalize.process_value#assign:mask {lead}
ensure data passed in as an ndarray subclass are interpreted as
an ndarray. See issue #6622.

## Normalize.__call__ {doc}

        Normalize *value* data in the ``[vmin, vmax]`` interval into the
        ``[0.0, 1.0]`` interval and return it.

        Parameters
        ----------
        value
            Data to normalize.
        clip : bool
            If ``None``, defaults to ``self.clip`` (which defaults to
            ``False``).

        Notes
        -----
        If not already initialized, ``self.vmin`` and ``self.vmax`` are
        initialized using ``self.autoscale_None(value)``.
        

## Normalize.__call__#assign:(vmin,), _ {lead}
Convert at least to float, without losing precision.

## Normalize.__call__#if:vmin == vmax/call:result.fill/arg:0 {trail}
Or should it be all masked?  Or 0.5?

## Normalize.__call__#if:vmin == vmax/else/assign:resdat~1 {lead}
ma division is very slow; we can take a shortcut

## Normalize.autoscale {doc}
Set *vmin*, *vmax* to min, max of *A*.

## Normalize.autoscale#with:self.callbacks.blocked()/assign:self.vmin {lead}
Pause callbacks while we are updating so we only get
a single update signal at the end

## Normalize.autoscale_None {doc}
If vmin or vmax are not set, use the min/max of *A* to set them.

## Normalize.scaled {doc}
Return whether vmin and vmax are set.

## TwoSlopeNorm.autoscale_None {doc}

        Get vmin and vmax.

        If vcenter isn't in the range [vmin, vmax], either vmin or vmax
        is expanded so that vcenter lies in the middle of the modified range
        [vmin, vmax].
        

## TwoSlopeNorm.__call__ {doc}

        Map value to the interval [0, 1]. The clip argument is unused.
        

## TwoSlopeNorm.__call__#call:self.autoscale_None/arg:result {trail}
sets self.vmin, self.vmax if None

## TwoSlopeNorm.__call__#assign:result {lead}
note that we must extrapolate for tick locators:

## CenteredNorm.__init__#assign:self.halfrange {lead}
calling the halfrange setter to set vmin and vmax

## CenteredNorm.autoscale {doc}

        Set *halfrange* to ``max(abs(A-vcenter))``, then set *vmin* and *vmax*.
        

## CenteredNorm.autoscale_None {doc}
Set *vmin* and *vmax*.

## CenteredNorm.vcenter~2#if:vcenter != self._vcenter/assign:self.halfrange {lead}
Trigger an update of the vmin/vmax values through the setter

## make_norm_from_scale {doc}

    Decorator for building a `.Normalize` subclass from a `~.scale.ScaleBase`
    subclass.

    After ::

        @make_norm_from_scale(scale_cls)
        class norm_cls(Normalize):
            ...

    *norm_cls* is filled with methods so that normalization computations are
    forwarded to *scale_cls* (i.e., *scale_cls* is the scale that would be used
    for the colorbar of a mappable normalized with *norm_cls*).

    If *init* is not passed, then the constructor signature of *norm_cls*
    will be ``norm_cls(vmin=None, vmax=None, clip=False)``; these three
    parameters will be forwarded to the base class (``Normalize.__init__``),
    and a *scale_cls* object will be initialized with no arguments (other than
    a dummy axis).

    If the *scale_cls* constructor takes additional parameters, then *init*
    should be passed to `make_norm_from_scale`.  It is a callable which is
    *only* used for its signature.  First, this signature will become the
    signature of *norm_cls*.  Second, the *norm_cls* constructor will bind the
    parameters passed to it using this signature, extract the bound *vmin*,
    *vmax*, and *clip* values, pass those to ``Normalize.__init__``, and
    forward the remaining bound values (including any defaults defined by the
    signature) to the *scale_cls* constructor.
    

## _make_norm_from_scale {doc}

    Helper for `make_norm_from_scale`.

    This function is split out to enable caching (in particular so that
    different unpickles reuse the same class).  In order to do so,

    - ``functools.partial`` *scale_cls* is expanded into ``func, args, kwargs``
      to allow memoizing returned norms (partial instances always compare
      unequal, but we can check identity based on ``func, args, kwargs``;
    - *init* is replaced by *init_signature*, as signatures are picklable,
      unlike to arbitrary lambdas.
    

## _make_norm_from_scale.Norm.__reduce__#try {lead}
If the class is toplevel-accessible, it is possible to directly
pickle it "by name".  This is required to support norm classes
defined at a module's toplevel, as the inner base_norm_cls is
otherwise unpicklable (as it gets shadowed by the generated norm
class).  If either import or attribute access fails, fall back to
the general path.

## _make_norm_from_scale.Norm.autoscale_None#assign:in_trf_domain {lead}
i.e. A[np.isfinite(...)], but also for non-array A's

## FuncNorm {doc}

    Arbitrary normalization using functions for the forward and inverse.

    Parameters
    ----------
    functions : (callable, callable)
        two-tuple of the forward and inverse functions for the normalization.
        The forward function must be monotonic.

        Both functions must have the signature ::

           def forward(values: array-like) -> array-like

    vmin, vmax : float or None
        If *vmin* and/or *vmax* is not given, they are initialized from the
        minimum and maximum value, respectively, of the first input
        processed; i.e., ``__call__(A)`` calls ``autoscale_None(A)``.

    clip : bool, default: False
        If ``True`` values falling outside the range ``[vmin, vmax]``,
        are mapped to 0 or 1, whichever is closer, and masked values are
        set to 1.  If ``False`` masked values remain masked.

        Clipping silently defeats the purpose of setting the over and
        under colors in a colormap, so it is likely to lead to
        surprises; therefore the default is ``clip=False``.
    

## SymLogNorm {doc}

    The symmetrical logarithmic scale is logarithmic in both the
    positive and negative directions from the origin.

    Since the values close to zero tend toward infinity, there is a
    need to have a range around zero that is linear.  The parameter
    *linthresh* allows the user to specify the size of this range
    (-*linthresh*, *linthresh*).

    Parameters
    ----------
    linthresh : float
        The range within which the plot is linear (to avoid having the plot
        go to infinity around zero).
    linscale : float, default: 1
        This allows the linear range (-*linthresh* to *linthresh*) to be
        stretched relative to the logarithmic range. Its value is the
        number of decades to use for each half of the linear range. For
        example, when *linscale* == 1.0 (the default), the space used for
        the positive and negative halves of the linear range will be equal
        to one decade in the logarithmic range.
    base : float, default: 10
    

## AsinhNorm {doc}

    The inverse hyperbolic sine scale is approximately linear near
    the origin, but becomes logarithmic for larger positive
    or negative values. Unlike the `SymLogNorm`, the transition between
    these linear and logarithmic regions is smooth, which may reduce
    the risk of visual artifacts.

    .. note::

       This API is provisional and may be revised in the future
       based on early user feedback.

    Parameters
    ----------
    linear_width : float, default: 1
        The effective width of the linear region, beyond which
        the transformation becomes asymptotically logarithmic
    

## PowerNorm {doc}

    Linearly map a given value to the 0-1 range and then apply
    a power-law normalization over that range.

    Parameters
    ----------
    gamma : float
        Power law exponent.
    vmin, vmax : float or None
        If *vmin* and/or *vmax* is not given, they are initialized from the
        minimum and maximum value, respectively, of the first input
        processed; i.e., ``__call__(A)`` calls ``autoscale_None(A)``.
    clip : bool, default: False
        If ``True`` values falling outside the range ``[vmin, vmax]``,
        are mapped to 0 or 1, whichever is closer, and masked values
        remain masked.

        Clipping silently defeats the purpose of setting the over and under
        colors, so it is likely to lead to surprises; therefore the default
        is ``clip=False``.

    Notes
    -----
    The normalization formula is

    .. math::

        \left ( \frac{x - v_{min}}{v_{max}  - v_{min}} \right )^{\gamma}
    

## BoundaryNorm {doc}

    Generate a colormap index based on discrete intervals.

    Unlike `Normalize` or `LogNorm`, `BoundaryNorm` maps values to integers
    instead of to the interval 0-1.
    

## BoundaryNorm.__init__ {lead}
Mapping to the 0-1 interval could have been done via piece-wise linear
interpolation, but using integers seems simpler, and reduces the number
of conversions back and forth between int and float.

## BoundaryNorm.__init__ {doc}

        Parameters
        ----------
        boundaries : array-like
            Monotonically increasing sequence of at least 2 bin edges:  data
            falling in the n-th bin will be mapped to the n-th color.

        ncolors : int
            Number of colors in the colormap to be used.

        clip : bool, optional
            If clip is ``True``, out of range values are mapped to 0 if they
            are below ``boundaries[0]`` or mapped to ``ncolors - 1`` if they
            are above ``boundaries[-1]``.

            If clip is ``False``, out of range values are mapped to -1 if
            they are below ``boundaries[0]`` or mapped to *ncolors* if they are
            above ``boundaries[-1]``. These are then converted to valid indices
            by `Colormap.__call__`.

        extend : {'neither', 'both', 'min', 'max'}, default: 'neither'
            Extend the number of bins to include one or both of the
            regions beyond the boundaries.  For example, if ``extend``
            is 'min', then the color to which the region between the first
            pair of boundaries is mapped will be distinct from the first
            color in the colormap, and by default a
            `~matplotlib.colorbar.Colorbar` will be drawn with
            the triangle extension on the left or lower end.

        Notes
        -----
        If there are fewer bins (including extensions) than colors, then the
        color index is chosen by linearly interpolating the ``[0, nbins - 1]``
        range onto the ``[0, ncolors - 1]`` range, effectively skipping some
        colors in the middle of the colormap.
        

## BoundaryNorm._scale {trail}
don't use the default scale.

## BoundaryNorm._n_regions {trail}
number of colors needed

## BoundaryNorm.__call__ {doc}

        This method behaves similarly to `.Normalize.__call__`, except that it
        returns integers or arrays of int16.
        

## BoundaryNorm.__call__#assign:xx {lead}
Fill masked values a value above the upper boundary

## BoundaryNorm.__call__#assign:iret~1 {lead}
this gives us the bins in the lookup table in the range
[0, _n_regions - 1]  (the offset is set in the init)

## BoundaryNorm.__call__#if:self.Ncmap > self._n_regions {lead}
if we have more colors than regions, stretch the region
index computed above to full range of the color bins.  This
will make use of the full range (but skip some of the colors
in the middle) such that the first region is mapped to the
first color and the last region is mapped to the last color.

## BoundaryNorm.__call__#if:self.Ncmap > self._n_regions/if:self._n_regions == 1/assign:iret[iret == 0] {lead}
special case the 1 region case, pick the middle color

## BoundaryNorm.__call__#if:self.Ncmap > self._n_regions/if:self._n_regions == 1/else/assign:iret {lead}
otherwise linearly remap the values from the region index
to the color index spaces

## BoundaryNorm.__call__#assign:iret~2 {lead}
cast to 16bit integers in all cases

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

    Convert an array of float RGB values (in the range [0, 1]) to HSV values.

    Parameters
    ----------
    arr : (..., 3) array-like
       All values must be in the range [0, 1]

    Returns
    -------
    (..., 3) `~numpy.ndarray`
       Colors converted to HSV values in range [0, 1]
    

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

    Convert HSV values to RGB.

    Parameters
    ----------
    hsv : (..., 3) array-like
       All values assumed to be in range [0, 1]

    Returns
    -------
    (..., 3) `~numpy.ndarray`
       Colors converted to RGB values in range [0, 1]
    

## hsv_to_rgb#if:hsv.shape[-1] != 3 {lead}
check length of the last dimension, should be _some_ sort of rgb

## hsv_to_rgb#assign:hsv~2/arg:dtype/arg:hsv.dtype {trail}
Don't work on ints.

## hsv_to_rgb#assign:hsv~2/arg:ndmin {trail}
In case input was 1D.

## _vector_magnitude#assign:sum_sq {lead}
things that don't work here:
 * np.linalg.norm: drops mask from ma.array
 * np.sum: drops mask from ma.array unless entire vector is masked

## LightSource {doc}

    Create a light source coming from the specified azimuth and elevation.
    Angles are in degrees, with the azimuth measured
    clockwise from north and elevation up from the zero plane of the surface.

    `shade` is used to produce "shaded" RGB values for a data array.
    `shade_rgb` can be used to combine an RGB image with an elevation map.
    `hillshade` produces an illumination map of a surface.
    

## LightSource.__init__ {doc}

        Specify the azimuth (measured clockwise from south) and altitude
        (measured up from the plane of the surface) of the light source
        in degrees.

        Parameters
        ----------
        azdeg : float, default: 315 degrees (from the northwest)
            The azimuth (0-360, degrees clockwise from North) of the light
            source.
        altdeg : float, default: 45 degrees
            The altitude (0-90, degrees up from horizontal) of the light
            source.

        Notes
        -----
        For backwards compatibility, the parameters *hsv_min_val*,
        *hsv_max_val*, *hsv_min_sat*, and *hsv_max_sat* may be supplied at
        initialization as well.  However, these parameters will only be used if
        "blend_mode='hsv'" is passed into `shade` or `shade_rgb`.
        See the documentation for `blend_hsv` for more details.
        

## LightSource.direction {doc}
The unit vector direction towards the light source.

## LightSource.direction#assign:az {lead}
Azimuth is in degrees clockwise from North. Convert to radians
counterclockwise from East (mathematical notation).

## LightSource.hillshade {doc}

        Calculate the illumination intensity for a surface using the defined
        azimuth and elevation for the light source.

        This computes the normal vectors for the surface, and then passes them
        on to `shade_normals`

        Parameters
        ----------
        elevation : 2D array-like
            The height values used to generate an illumination map
        vert_exag : number, optional
            The amount to exaggerate the elevation values by when calculating
            illumination. This can be used either to correct for differences in
            units between the x-y coordinate system and the elevation
            coordinate system (e.g. decimal degrees vs. meters) or to
            exaggerate or de-emphasize topographic effects.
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
        `~numpy.ndarray`
            A 2D array of illumination values between 0-1, where 0 is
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

        Calculate the illumination intensity for the normal vectors of a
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
        `~numpy.ndarray`
            A 2D array of illumination values between 0-1, where 0 is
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
        data : 2D array-like
            The height values used to generate a shaded map.
        cmap : `~matplotlib.colors.Colormap`
            The colormap used to color the *data* array. Note that this must be
            a `~matplotlib.colors.Colormap` instance.  For example, rather than
            passing in ``cmap='gist_earth'``, use
            ``cmap=plt.get_cmap('gist_earth')`` instead.
        norm : `~matplotlib.colors.Normalize` instance, optional
            The normalization used to scale values before colormapping. If
            None, the input will be linearly scaled between its min and max.
        blend_mode : {'hsv', 'overlay', 'soft'} or callable, optional
            The type of blending used to combine the colormapped data
            values with the illumination intensity.  Default is
            "overlay".  Note that for most topographic surfaces,
            "overlay" or "soft" appear more visually realistic. If a
            user-defined function is supplied, it is expected to
            combine an (M, N, 3) RGB array of floats (ranging 0 to 1) with
            an (M, N, 1) hillshade array (also 0 to 1).  (Call signature
            ``func(rgb, illum, **kwargs)``) Additional kwargs supplied
            to this function will be passed on to the *blend_mode*
            function.
        vmin : float or None, optional
            The minimum value used in colormapping *data*. If *None* the
            minimum value in *data* is used. If *norm* is specified, then this
            argument will be ignored.
        vmax : float or None, optional
            The maximum value used in colormapping *data*. If *None* the
            maximum value in *data* is used. If *norm* is specified, then this
            argument will be ignored.
        vert_exag : number, optional
            The amount to exaggerate the elevation values by when calculating
            illumination. This can be used either to correct for differences in
            units between the x-y coordinate system and the elevation
            coordinate system (e.g. decimal degrees vs. meters) or to
            exaggerate or de-emphasize topography.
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
        `~numpy.ndarray`
            An (M, N, 4) array of floats ranging between 0-1.
        

## LightSource.shade#assign:rgb0[..., :3] {lead}
Don't overwrite the alpha channel, if present.

## LightSource.shade_rgb {doc}

        Use this light source to adjust the colors of the *rgb* input array to
        give the impression of a shaded relief map with the given *elevation*.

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
            (M, N, 3) RGB array of floats (ranging 0 to 1) with an (M, N, 1)
            hillshade array (also 0 to 1).  (Call signature
            ``func(rgb, illum, **kwargs)``)
            Additional kwargs supplied to this function will be passed on to
            the *blend_mode* function.
        vert_exag : number, optional
            The amount to exaggerate the elevation values by when calculating
            illumination. This can be used either to correct for differences in
            units between the x-y coordinate system and the elevation
            coordinate system (e.g. decimal degrees vs. meters) or to
            exaggerate or de-emphasize topography.
        dx : number, optional
            The x-spacing (columns) of the input *elevation* grid.
        dy : number, optional
            The y-spacing (rows) of the input *elevation* grid.
        Additional kwargs are passed on to the *blend_mode* function.

        Returns
        -------
        `~numpy.ndarray`
            An (m, n, 3) array of floats ranging between 0-1.
        

## LightSource.shade_rgb#assign:intensity~1 {lead}
Calculate the "hillshade" intensity.

## LightSource.shade_rgb#assign:lookup {lead}
Blend the hillshade and rgb data using the specified mode

## LightSource.shade_rgb#if:np.ma.is_masked(intensity) {lead}
Only apply result where hillshade intensity isn't masked

## LightSource.blend_hsv {doc}

        Take the input data array, convert to HSV values in the given colormap,
        then adjust those color values to give the impression of a shaded
        relief map with a specified light source.  RGBA values are returned,
        which can then be used to plot the shaded image with imshow.

        The color of the resulting image will be darkened by moving the (s, v)
        values (in HSV colorspace) toward (hsv_min_sat, hsv_min_val) in the
        shaded regions, or lightened by sliding (s, v) toward (hsv_max_sat,
        hsv_max_val) in regions that are illuminated.  The default extremes are
        chose so that completely shaded points are nearly black (s = 1, v = 0)
        and completely illuminated points are nearly white (s = 0, v = 1).

        Parameters
        ----------
        rgb : `~numpy.ndarray`
            An (M, N, 3) RGB array of floats ranging from 0 to 1 (color image).
        intensity : `~numpy.ndarray`
            An (M, N, 1) array of floats ranging from 0 to 1 (grayscale image).
        hsv_max_sat : number, default: 1
            The maximum saturation value that the *intensity* map can shift the
            output image to.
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
        `~numpy.ndarray`
            An (M, N, 3) RGB array representing the combined images.
        

## LightSource.blend_hsv#if:hsv_max_sat is None {lead}
Backward compatibility...

## LightSource.blend_hsv#assign:intensity~1 {lead}
Expects a 2D intensity array scaled between -1 to 1...

## LightSource.blend_hsv#assign:hsv {lead}
Convert to rgb, then rgb to hsv

## LightSource.blend_hsv#call:np.putmask~1 {lead}
Modify hsv values (in place) to simulate illumination.
putmask(A, mask, B) <=> A[mask] = B[mask]

## LightSource.blend_hsv#return {lead}
Convert modified hsv back to rgb.

## LightSource.blend_soft_light {doc}

        Combine an RGB image with an intensity map using "soft light" blending,
        using the "pegtop" formula.

        Parameters
        ----------
        rgb : `~numpy.ndarray`
            An (M, N, 3) RGB array of floats ranging from 0 to 1 (color image).
        intensity : `~numpy.ndarray`
            An (M, N, 1) array of floats ranging from 0 to 1 (grayscale image).

        Returns
        -------
        `~numpy.ndarray`
            An (M, N, 3) RGB array representing the combined images.
        

## LightSource.blend_overlay {doc}

        Combine an RGB image with an intensity map using "overlay" blending.

        Parameters
        ----------
        rgb : `~numpy.ndarray`
            An (M, N, 3) RGB array of floats ranging from 0 to 1 (color image).
        intensity : `~numpy.ndarray`
            An (M, N, 1) array of floats ranging from 0 to 1 (grayscale image).

        Returns
        -------
        ndarray
            An (M, N, 3) RGB array representing the combined images.
        

## from_levels_and_colors {doc}

    A helper routine to generate a cmap and a norm instance which
    behave similar to contourf's levels and colors arguments.

    Parameters
    ----------
    levels : sequence of numbers
        The quantization levels used to construct the `BoundaryNorm`.
        Value ``v`` is quantized to level ``i`` if ``lev[i] <= v < lev[i+1]``.
    colors : sequence of colors
        The fill color to use for each level. If *extend* is "neither" there
        must be ``n_level - 1`` colors. For an *extend* of "min" or "max" add
        one extra color, and for an *extend* of "both" add two colors.
    extend : {'neither', 'min', 'max', 'both'}, optional
        The behaviour when a value falls out of range of the given levels.
        See `~.Axes.contourf` for details.

    Returns
    -------
    cmap : `~matplotlib.colors.Normalize`
    norm : `~matplotlib.colors.Colormap`
    
