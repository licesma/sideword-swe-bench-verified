---
style: numpy
---

## <module> {doc}

Builtin colormaps, colormap handling utilities, and the `ScalarMappable` mixin.

.. seealso::

  :doc:`/gallery/color/colormap_reference` for a list of builtin colormaps.

  :doc:`/tutorials/colors/colormap-manipulation` for examples of how to
  make colormaps.

  :doc:`/tutorials/colors/colormaps` an in-depth discussion of
  choosing colormaps.

  :doc:`/tutorials/colors/colormapnorms` for more details about data
  normalization.


## _gen_cmap_registry {doc}

    Generate a dict mapping standard colormap names to standard colormaps, as
    well as the reversed colormaps.
    

## _gen_cmap_registry#for:name, spec in datad.items()/assign:cmap_d[name] {lead}
Precache the cmaps at a fixed lutsize..

## _gen_cmap_registry#for:cmap in list(cmap_d.values()) {lead}
Generate reversed cmaps.

## ColormapRegistry {doc}

    Container for colormaps that are known to Matplotlib by name.

    The universal registry instance is `matplotlib.colormaps`. There should be
    no need for users to instantiate `.ColormapRegistry` themselves.

    Read access uses a dict-like interface mapping names to `.Colormap`\s::

        import matplotlib as mpl
        cmap = mpl.colormaps['viridis']

    Returned `.Colormap`\s are copies, so that their modification does not
    change the global definition of the colormap.

    Additional colormaps can be added via `.ColormapRegistry.register`::

        mpl.colormaps.register(my_colormap)
    

## ColormapRegistry._allow_override_builtin {lead}
A shim to allow register_cmap() to force an override

## ColormapRegistry.__call__ {doc}

        Return a list of the registered colormap names.

        This exists only for backward-compatibility in `.pyplot` which had a
        ``plt.colormaps()`` method. The recommended way to get this list is
        now ``list(colormaps)``.
        

## ColormapRegistry.register {doc}

        Register a new colormap.

        The colormap name can then be used as a string argument to any ``cmap``
        parameter in Matplotlib. It is also available in ``pyplot.get_cmap``.

        The colormap registry stores a copy of the given colormap, so that
        future changes to the original colormap instance do not affect the
        registered colormap. Think of this as the registry taking a snapshot
        of the colormap at registration.

        Parameters
        ----------
        cmap : matplotlib.colors.Colormap
            The colormap to register.

        name : str, optional
            The name for the colormap. If not given, ``cmap.name`` is used.

        force : bool, default: False
            If False, a ValueError is raised if trying to overwrite an already
            registered name. True supports overwriting registered colormaps
            other than the builtin colormaps.
        

## ColormapRegistry.register#if:name in self/if:not force/raise:ValueError {lead}
don't allow registering an already existing cmap
unless explicitly asked to

## ColormapRegistry.register#if:name in self/if:not force/elif:name in self._builtin_cmaps and not self._allow_override_builtin/raise:ValueError {lead}
We don't allow overriding a builtin unless privately
coming from register_cmap()

## ColormapRegistry.register#if:name in self/call:_api.warn_external {lead}
Warn that we are updating an already existing colormap

## ColormapRegistry.unregister {doc}

        Remove a colormap from the registry.

        You cannot remove built-in colormaps.

        If the named colormap is not registered, returns with no error, raises
        if you try to de-register a default colormap.

        .. warning::

            Colormap names are currently a shared namespace that may be used
            by multiple packages. Use `unregister` only if you know you
            have registered that name before. In particular, do not
            unregister just in case to clean the name before registering a
            new colormap.

        Parameters
        ----------
        name : str
            The name of the colormap to be removed.

        Raises
        ------
        ValueError
            If you try to remove a default built-in colormap.
        

## ColormapRegistry.get_cmap {doc}

        Return a color map specified through *cmap*.

        Parameters
        ----------
        cmap : str or `~matplotlib.colors.Colormap` or None

            - if a `.Colormap`, return it
            - if a string, look it up in ``mpl.colormaps``
            - if None, return the Colormap defined in :rc:`image.cmap`

        Returns
        -------
        Colormap
        

## ColormapRegistry.get_cmap#if:cmap is None {lead}
get the default color map

## ColormapRegistry.get_cmap#if:isinstance(cmap, colors.Colormap) {lead}
if the user passed in a Colormap, simply return it

## ColormapRegistry.get_cmap#if:isinstance(cmap, str)/return {lead}
otherwise, it must be a string so look it up

## _colormaps {lead}
public access to the colormaps should be via `matplotlib.colormaps`. For now,
we still create the registry here, but that should stay an implementation
detail.

## register_cmap {doc}

    Add a colormap to the set recognized by :func:`get_cmap`.

    Register a new colormap to be accessed by name ::

        LinearSegmentedColormap('swirly', data, lut)
        register_cmap(cmap=swirly_cmap)

    Parameters
    ----------
    name : str, optional
       The name that can be used in :func:`get_cmap` or :rc:`image.cmap`

       If absent, the name will be the :attr:`~matplotlib.colors.Colormap.name`
       attribute of the *cmap*.

    cmap : matplotlib.colors.Colormap
       Despite being the second argument and having a default value, this
       is a required argument.

    override_builtin : bool

        Allow built-in colormaps to be overridden by a user-supplied
        colormap.

        Please do not use this unless you are sure you need it.
    

## register_cmap#assign:_colormaps._allow_override_builtin~1 {lead}
override_builtin is allowed here for backward compatibility
this is just a shim to enable that to work privately in
the global ColormapRegistry

## _get_cmap {doc}

    Get a colormap instance, defaulting to rc values if *name* is None.

    Parameters
    ----------
    name : `matplotlib.colors.Colormap` or str or None, default: None
        If a `.Colormap` instance, it will be returned. Otherwise, the name of
        a colormap known to Matplotlib, which will be resampled by *lut*. The
        default, None, means :rc:`image.cmap`.
    lut : int or None, default: None
        If *name* is not already a Colormap instance and *lut* is not None, the
        colormap will be resampled to have *lut* entries in the lookup table.

    Returns
    -------
    Colormap
    

## get_cmap {lead}
do it in two steps like this so we can have an un-deprecated version in
pyplot.

## unregister_cmap {doc}

    Remove a colormap recognized by :func:`get_cmap`.

    You may not remove built-in colormaps.

    If the named colormap is not registered, returns with no error, raises
    if you try to de-register a default colormap.

    .. warning::

      Colormap names are currently a shared namespace that may be used
      by multiple packages. Use `unregister_cmap` only if you know you
      have registered that name before. In particular, do not
      unregister just in case to clean the name before registering a
      new colormap.

    Parameters
    ----------
    name : str
        The name of the colormap to be un-registered

    Returns
    -------
    ColorMap or None
        If the colormap was registered, return it if not return `None`

    Raises
    ------
    ValueError
       If you try to de-register a default built-in colormap.
    

## _auto_norm_from_scale {doc}

    Automatically generate a norm class from *scale_cls*.

    This differs from `.colors.make_norm_from_scale` in the following points:

    - This function is not a class decorator, but directly returns a norm class
      (as if decorating `.Normalize`).
    - The scale is automatically constructed with ``nonpositive="mask"``, if it
      supports such a parameter, to work around the difference in defaults
      between standard scales (which use "clip") and norms (which use "mask").

    Note that ``make_norm_from_scale`` caches the generated norm classes
    (not the instances) and reuses them for later calls.  For example,
    ``type(_auto_norm_from_scale("log")) == LogNorm``.
    

## _auto_norm_from_scale#try {lead}
Actually try to construct an instance, to verify whether
``nonpositive="mask"`` is supported.

## ScalarMappable {doc}

    A mixin class to map scalar data to RGBA.

    The ScalarMappable applies data normalization before returning RGBA colors
    from the given colormap.
    

## ScalarMappable.__init__ {doc}

        Parameters
        ----------
        norm : `.Normalize` (or subclass thereof) or str or None
            The normalizing object which scales data, typically into the
            interval ``[0, 1]``.
            If a `str`, a `.Normalize` subclass is dynamically generated based
            on the scale with the corresponding name.
            If *None*, *norm* defaults to a *colors.Normalize* object which
            initializes its scaling based on the first data processed.
        cmap : str or `~matplotlib.colors.Colormap`
            The colormap used to map normalized data values to RGBA colors.
        

## ScalarMappable._norm {trail}
So that the setter knows we're initializing.

## ScalarMappable.__init__#call:self.set_norm/arg:norm {trail}
The Normalize instance of this ScalarMappable.

## ScalarMappable.cmap {trail}
So that the setter knows we're initializing.

## ScalarMappable.__init__#call:self.set_cmap/arg:cmap {trail}
The Colormap instance of this ScalarMappable.

## ScalarMappable.colorbar {lead}
: The last colorbar associated with this ScalarMappable. May be None.

## ScalarMappable._scale_norm {doc}

        Helper for initial scaling.

        Used by public functions that create a ScalarMappable and support
        parameters *vmin*, *vmax* and *norm*. This makes sure that a *norm*
        will take precedence over *vmin*, *vmax*.

        Note that this method does not set the norm.
        

## ScalarMappable._scale_norm#call:self.autoscale_None {lead}
always resolve the autoscaling so we have concrete limits
rather than deferring to draw time.

## ScalarMappable.to_rgba {doc}

        Return a normalized rgba array corresponding to *x*.

        In the normal case, *x* is a 1D or 2D sequence of scalars, and
        the corresponding `~numpy.ndarray` of rgba values will be returned,
        based on the norm and colormap set for this ScalarMappable.

        There is one special case, for handling images that are already
        rgb or rgba, such as might have been read from an image file.
        If *x* is an `~numpy.ndarray` with 3 dimensions,
        and the last dimension is either 3 or 4, then it will be
        treated as an rgb or rgba array, and no mapping will be done.
        The array can be uint8, or it can be floating point with
        values in the 0-1 range; otherwise a ValueError will be raised.
        If it is a masked array, the mask will be ignored.
        If the last dimension is 3, the *alpha* kwarg (defaulting to 1)
        will be used to fill in the transparency.  If the last dimension
        is 4, the *alpha* kwarg is ignored; it does not
        replace the preexisting alpha.  A ValueError will be raised
        if the third dimension is other than 3 or 4.

        In either case, if *bytes* is *False* (default), the rgba
        array will be floats in the 0-1 range; if it is *True*,
        the returned rgba array will be uint8 in the 0 to 255 range.

        If norm is False, no normalization of the input data is
        performed, and it is assumed to be in the range (0-1).

        

## ScalarMappable.to_rgba#try {lead}
First check for special case, image input:

## ScalarMappable.to_rgba#try/except:AttributeError/pass {lead}
e.g., x is not an ndarray; so try mapping it

## ScalarMappable.to_rgba#assign:x {lead}
This is the normal case, mapping a scalar array:

## ScalarMappable.set_array {doc}

        Set the value array from array-like *A*.

        Parameters
        ----------
        A : array-like or None
            The values that are mapped to colors.

            The base class `.ScalarMappable` does not make any assumptions on
            the dimensionality and shape of the value array *A*.
        

## ScalarMappable.get_array {doc}

        Return the array of values, that are mapped to colors.

        The base class `.ScalarMappable` does not make any assumptions on
        the dimensionality and shape of the array.
        

## ScalarMappable.get_cmap {doc}
Return the `.Colormap` instance.

## ScalarMappable.get_clim {doc}

        Return the values (min, max) that are mapped to the colormap limits.
        

## ScalarMappable.set_clim {doc}

        Set the norm limits for image scaling.

        Parameters
        ----------
        vmin, vmax : float
             The limits.

             The limits may also be passed as a tuple (*vmin*, *vmax*) as a
             single positional argument.

             .. ACCEPTS: (vmin: float, vmax: float)
        

## ScalarMappable.set_clim#if:vmax is None {lead}
If the norm's limits are updated self.changed() will be called
through the callbacks attached to the norm

## ScalarMappable.get_alpha {doc}

        Returns
        -------
        float
            Always returns 1.
        

## ScalarMappable.get_alpha#return {lead}
This method is intended to be overridden by Artist sub-classes

## ScalarMappable.set_cmap {doc}

        Set the colormap for luminance data.

        Parameters
        ----------
        cmap : `.Colormap` or str or None
        

## ScalarMappable.set_cmap#if:not in_init/call:self.changed {trail}
Things are not set up properly yet.

## ScalarMappable.norm~2#if:norm is self.norm/return {lead}
We aren't updating anything

## ScalarMappable.norm~2#if:not in_init~1 {lead}
Remove the current callback and connect to the new one

## ScalarMappable.set_norm {doc}

        Set the normalization instance.

        Parameters
        ----------
        norm : `.Normalize` or str or None

        Notes
        -----
        If there are any colorbars using the mappable for this norm, setting
        the norm of the mappable will reset the norm, locator, and formatters
        on the colorbar to default.
        

## ScalarMappable.autoscale {doc}

        Autoscale the scalar limits on the norm instance using the
        current array
        

## ScalarMappable.autoscale#call:self.norm.autoscale {lead}
If the norm's limits are updated self.changed() will be called
through the callbacks attached to the norm

## ScalarMappable.autoscale_None {doc}

        Autoscale the scalar limits on the norm instance using the
        current array, changing only limits that are None
        

## ScalarMappable.autoscale_None#call:self.norm.autoscale_None {lead}
If the norm's limits are updated self.changed() will be called
through the callbacks attached to the norm

## ScalarMappable.changed {doc}

        Call this whenever the mappable is changed to notify all the
        callbackSM listeners to the 'changed' signal.
        

## <module>#call:mpl._docstring.interpd.update {lead}
The docstrings here must be generic enough to apply to all relevant methods.

## _ensure_cmap {doc}

    Ensure that we have a `.Colormap` object.

    For internal use to preserve type stability of errors.

    Parameters
    ----------
    cmap : None, str, Colormap

        - if a `Colormap`, return it
        - if a string, look it up in mpl.colormaps
        - if None, look up the default color map in mpl.colormaps

    Returns
    -------
    Colormap

    

## _ensure_cmap#call:_api.check_in_list {lead}
use check_in_list to ensure type stability of the exception raised by
the internal usage of this (ValueError vs KeyError)
