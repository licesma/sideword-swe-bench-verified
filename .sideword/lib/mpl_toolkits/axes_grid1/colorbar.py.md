---
style: plain
---

## <module> {doc}

Colorbar toolkit with two classes and a function:

    :class:`ColorbarBase`
        the base class with full colorbar drawing functionality.
        It can be used as-is to make a colorbar for a given colormap;
        a mappable object (e.g., image) is not needed.

    :class:`Colorbar`
        the derived class for use with images or contour plots.

    :func:`make_axes`
        a function for resizing an axes and adding a second axes
        suitable for a colorbar

The :meth:`~matplotlib.figure.Figure.colorbar` method uses :func:`make_axes`
and :class:`Colorbar`; the :func:`~matplotlib.pyplot.colorbar` function
is a thin wrapper over :meth:`~matplotlib.figure.Figure.colorbar`.


## CbarAxesLocator {lead}
docstring.interpd.update(colorbar_doc=colorbar_doc)

## CbarAxesLocator {doc}

    CbarAxesLocator is a axes_locator for colorbar axes. It adjust the
    position of the axes to make a room for extended ends, i.e., the
    extended ends are located outside the axes area.
    

## CbarAxesLocator.__init__ {doc}

        *locator* : the bbox returned from the locator is used as a
            initial axes location. If None, axes.bbox is used.

        *extend* : same as in ColorbarBase
        *orientation* : same as in ColorbarBase

        

## CbarAxesLocator.get_original_position {doc}

        get the original position of the axes.
        

## CbarAxesLocator.get_end_vertices {doc}

        return a tuple of two vertices for the colorbar extended ends.
        The first vertices is for the minimum end, and the second is for
        the maximum end.
        

## CbarAxesLocator.get_end_vertices#assign:extesion_fraction {lead}
Note that concatenating two vertices needs to make a
vertices for the frame.

## CbarAxesLocator.get_path_patch {doc}

        get the path for axes patch
        

## CbarAxesLocator.get_path_ends {doc}

        get the paths for extended ends
        

## CbarAxesLocator.__call__ {doc}

        Return the adjusted position of the axes
        

## ColorbarBase {doc}

    Draw a colorbar in an existing axes.

    This is a base class for the :class:`Colorbar` class, which is the
    basis for the :func:`~matplotlib.pyplot.colorbar` method and pyplot
    function.

    It is also useful by itself for showing a colormap.  If the *cmap*
    kwarg is given but *boundaries* and *values* are left as None,
    then the colormap will be displayed on a 0-1 scale. To show the
    under- and over-value colors, specify the *norm* as::

        colors.Normalize(clip=False)

    To show the colors versus index instead of on the 0-1 scale,
    use::

        norm=colors.NoNorm.

    Useful attributes:

        :attr:`ax`
            the Axes instance in which the colorbar is drawn

        :attr:`lines`
            a LineCollection if lines were drawn, otherwise None

        :attr:`dividers`
            a LineCollection if *drawedges* is True, otherwise None

    Useful public methods are :meth:`set_label` and :meth:`add_lines`.
    

## ColorbarBase.__init__#param:spacing {trail}
uniform or proportional

## ColorbarBase.solids {lead}
artists

## ColorbarBase.__init__#if:format is None/if:isinstance(self.norm, colors.LogNorm)/call:self.ax.set_xscale {lead}
change both axis for proper aspect

## ColorbarBase.__init__#if:format is None/else/assign:formatter {trail}
Assume it is a Formatter

## ColorbarBase._get_colorbar_limits {doc}

        initial limits for colorbar range. The returned min, max values
        will be used to create colorbar solid(?) and etc.
        

## ColorbarBase._config_axes {doc}

        Adjust the properties of the axes to be adequate for colorbar display.
        

## ColorbarBase._config_axes._f {lead}
override the get_data_ratio for the aspect works.

## ColorbarBase.update_artists {doc}

        Update the colorbar associated artists, *filled* and
        *ends*. Note that *lines* are not updated.  This needs to be
        called whenever clim of associated image changes.
        

## ColorbarBase._add_ends {doc}

        Create patches from extended ends and add them to the axes.
        

## ColorbarBase._set_label_text {doc}

        set label.
        

## ColorbarBase.set_label_text {doc}

        Label the long axis of the colorbar
        

## ColorbarBase._edges {doc}

        Return the separator line segments; helper for _add_solids.
        

## ColorbarBase._edges#if:self.orientation == 'vertical' {lead}
Using the non-array form of these line segments is much
simpler than making them into arrays.

## ColorbarBase._add_solids {doc}

        Draw the colors using :meth:`~matplotlib.axes.Axes.pcolormesh`;
        optionally add separators.
        

## ColorbarBase._add_solids#param:self {post}
\# Change to pcolorfast after fixing bugs in some backends...

## ColorbarBase.add_lines {doc}

        Draw lines on the colorbar. It deletes preexisting lines.
        

## ColorbarBase._select_locator {doc}

        select a suitable locator
        

## ColorbarBase._process_values {doc}

        Set the :attr:`_boundaries` and :attr:`_values` attributes
        based on the input boundaries and values.  Input boundaries
        can be *self.boundaries* or the argument *b*.
        

## ColorbarBase._process_values#if:isinstance(self.norm, colors.NoNorm) {lead}
Neither boundaries nor values are specified;
make reasonable ones based on cmap and norm.

## ColorbarBase._uniform_y {doc}

        Return colorbar data coordinates for *N* uniformly
        spaced boundaries.
        

## ColorbarBase._mesh {doc}

        Return X,Y, the coordinate arrays for the colorbar pcolormesh.
        These are suitable for a vertical colorbar; swapping and
        transposition for a horizontal colorbar are done outside
        this function.
        

## ColorbarBase.set_alpha {doc}

        set alpha value.
        

## Colorbar.__init__#call:mappable.autoscale_None {lead}
Ensure mappable.norm.vmin, vmax are set when colorbar is called, even
if mappable.draw has not yet been called. This will not change vmin,
vmax if they are already set.

## Colorbar.__init__#if:isinstance(mappable, contour.ContourSet)/call:kw.setdefault {lead}
kw['ticks'] = CS._levels

## Colorbar.add_lines {doc}

        Add the lines from a non-filled
        :class:`~matplotlib.contour.ContourSet` to the colorbar.
        

## Colorbar.add_lines#call:ColorbarBase.add_lines {lead}
The following was an attempt to get the colorbar lines
to follow subsequent changes in the contour lines,
but more work is needed: specifically, a careful
look at event sequences, and at how
to make one object track another automatically.
tcolors = [col.get_colors()[0] for col in CS.collections]
tlinewidths = [col.get_linewidth()[0] for lw in CS.collections]

## Colorbar.update_bruteforce {doc}

        Update the colorbar artists to reflect the change of the
        associated mappable.
        

## make_axes {doc}

    Resize and reposition a parent axes, and return a child
    axes suitable for a colorbar

    ::

        cax, kw = make_axes(parent, **kw)

    Keyword arguments may include the following (with defaults):

        *orientation*
            'vertical'  or 'horizontal'

    %s

    All but the first of these are stripped from the input kw set.

    Returns (cax, kw), the child axes and the reduced kw dictionary.
    

## make_axes#assign:pb {lead}
pb = transforms.PBox(parent.get_position())

## colorbar {doc}

    Create a colorbar for a ScalarMappable instance.

    Documentation for the pyplot thin wrapper:

    %s
    
