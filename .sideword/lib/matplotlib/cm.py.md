---
style: numpy
---

## <module> {doc}

Builtin colormaps, colormap handling utilities, and the `ScalarMappable` mixin.

.. seealso::

  :doc:`/gallery/color/colormap_reference` for a list of builtin
  colormaps.

  :doc:`/tutorials/colors/colormap-manipulation` for examples of how to
  make colormaps and

  :doc:`/tutorials/colors/colormaps` an in-depth discussion of
  choosing colormaps.

  :doc:`/tutorials/colors/colormapnorms` for more details about data
  normalization




## _reverser {lead}
reverse all the colormaps.
reversed colormaps have '_r' appended to the name.

## _reverser {doc}
Helper such that ``_reverser(f)(x) == f(1 - x)``.

## _reverser#if:x is None/return {lead}
Returning a partial object keeps it picklable.

## revcmap {doc}
Can only handle specification *data* in dictionary format.

## revcmap#for:key, val in data.items()/if:callable(val)/assign:valnew/arg:val {post}
This doesn't work: lambda x: val(1-x)
The same "val" (the first one) is used
each time, so the colors are identical
and the result is shades of gray.

## revcmap#for:key, val in data.items()/if:callable(val)/else/assign:valnew {lead}
Flip x and exchange the y values facing x = 0 and x = 1.

## _reverse_cmap_spec {doc}
Reverses cmap specification *spec*, can handle both dict and tuple
    type specs.

## _reverse_cmap_spec#if:'red' in spec/else/if:len(revspec[0]) == 2 {trail}
e.g., (1, (1.0, 0.0, 1.0))

## _generate_cmap {doc}
Generates the requested cmap from its *name*.  The lut size is
    *lutsize*.

## _generate_cmap#if:'red' in spec {lead}
Generate the colormap object.

## <module>#call:datad.update {lead}
Generate the reversed specifications (all at once, to avoid
modify-when-iterating).

## <module>#for:cmapname in datad {lead}
Precache the cmaps with ``lutsize = LUTSIZE``.
Also add the reversed ones added in the section above:

## register_cmap {lead}
Continue with definitions ...

## register_cmap {doc}

    Add a colormap to the set recognized by :func:`get_cmap`.

    It can be used in two ways::

        register_cmap(name='swirly', cmap=swirly_cmap)

        register_cmap(name='choppy', data=choppydata, lut=128)

    In the first case, *cmap* must be a :class:`matplotlib.colors.Colormap`
    instance.  The *name* is optional; if absent, the name will
    be the :attr:`~matplotlib.colors.Colormap.name` attribute of the *cmap*.

    In the second case, the three arguments are passed to
    the :class:`~matplotlib.colors.LinearSegmentedColormap` initializer,
    and the resulting colormap is registered.

    

## register_cmap#if:lut is None {lead}
For the remainder, let exceptions propagate.

## get_cmap {doc}

    Get a colormap instance, defaulting to rc values if *name* is None.

    Colormaps added with :func:`register_cmap` take precedence over
    built-in colormaps.

    If *name* is a :class:`matplotlib.colors.Colormap` instance, it will be
    returned.

    If *lut* is not None it must be an integer giving the number of
    entries desired in the lookup table, and *name* must be a standard
    mpl colormap name.
    

## ScalarMappable {doc}

    This is a mixin class to support scalar data to RGBA mapping.
    The ScalarMappable makes use of data normalization before returning
    RGBA colors from the given colormap.

    

## ScalarMappable.__init__ {doc}


        Parameters
        ----------
        norm : :class:`matplotlib.colors.Normalize` instance
            The normalizing object which scales data, typically into the
            interval ``[0, 1]``.
            If *None*, *norm* defaults to a *colors.Normalize* object which
            initializes its scaling based on the first data processed.
        cmap : str or :class:`~matplotlib.colors.Colormap` instance
            The colormap used to map normalized data values to RGBA colors.
        

## ScalarMappable.norm {lead}
: The Normalization instance of this ScalarMappable.

## ScalarMappable.cmap {lead}
: The Colormap instance of this ScalarMappable.

## ScalarMappable.colorbar {lead}
: The last colorbar associated with this ScalarMappable. May be None.

## ScalarMappable.to_rgba {doc}

        Return a normalized rgba array corresponding to *x*.

        In the normal case, *x* is a 1-D or 2-D sequence of scalars, and
        the corresponding ndarray of rgba values will be returned,
        based on the norm and colormap set for this ScalarMappable.

        There is one special case, for handling images that are already
        rgb or rgba, such as might have been read from an image file.
        If *x* is an ndarray with 3 dimensions,
        and the last dimension is either 3 or 4, then it will be
        treated as an rgb or rgba array, and no mapping will be done.
        The array can be uint8, or it can be floating point with
        values in the 0-1 range; otherwise a ValueError will be raised.
        If it is a masked array, the mask will be ignored.
        If the last dimension is 3, the *alpha* kwarg (defaulting to 1)
        will be used to fill in the transparency.  If the last dimension
        is 4, the *alpha* kwarg is ignored; it does not
        replace the pre-existing alpha.  A ValueError will be raised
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
Set the image array from numpy array *A*.

        Parameters
        ----------
        A : ndarray
        

## ScalarMappable.get_array {doc}
Return the array

## ScalarMappable.get_cmap {doc}
return the colormap

## ScalarMappable.get_clim {doc}
return the min, max of the color limits for image scaling

## ScalarMappable.set_clim {doc}

        set the norm limits for image scaling; if *vmin* is a length2
        sequence, interpret it as ``(vmin, vmax)`` which is used to
        support setp

        ACCEPTS: a length 2 sequence of floats; may be overridden in methods
        that have ``vmin`` and ``vmax`` kwargs.
        

## ScalarMappable.get_alpha {doc}

        Returns
        -------
        alpha : float
            Always returns 1.
        

## ScalarMappable.get_alpha#return {lead}
This method is intended to be overridden by Artist sub-classes

## ScalarMappable.set_cmap {doc}

        set the colormap for luminance data

        Parameters
        ----------
        cmap : colormap or registered colormap name
        

## ScalarMappable.set_norm {doc}
Set the normalization instance.

        Parameters
        ----------
        norm : `.Normalize`

        Notes
        -----
        If there are any colorbars using the mappable for this norm, setting
        the norm of the mappable will reset the norm, locator, and formatters
        on the colorbar to default.

        

## ScalarMappable.autoscale {doc}

        Autoscale the scalar limits on the norm instance using the
        current array
        

## ScalarMappable.autoscale_None {doc}

        Autoscale the scalar limits on the norm instance using the
        current array, changing only limits that are None
        

## ScalarMappable.add_checker {doc}

        Add an entry to a dictionary of boolean flags
        that are set to True when the mappable is changed.
        

## ScalarMappable.check_update {doc}

        If mappable has changed since the last check,
        return True; else return False
        

## ScalarMappable.changed {doc}

        Call this whenever the mappable is changed to notify all the
        callbackSM listeners to the 'changed' signal
        
