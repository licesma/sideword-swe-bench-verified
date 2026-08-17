---
style: numpy
---

## <module> {doc}

This module defines default legend handlers.

It is strongly encouraged to have read the :doc:`legend guide
</tutorials/intermediate/legend_guide>` before this documentation.

Legend handlers are expected to be a callable object with a following
signature. ::

    legend_handler(legend, orig_handle, fontsize, handlebox)

Where *legend* is the legend itself, *orig_handle* is the original
plot, *fontsize* is the fontsize in pixels, and *handlebox* is a
OffsetBox instance. Within the call, you should create relevant
artists (using relevant properties from the *legend* and/or
*orig_handle*) and add them into the handlebox. The artists needs to
be scaled according to the fontsize (note that the size is in pixel,
i.e., this is dpi-scaled value).

This module includes definition of several legend handler classes
derived from the base class (HandlerBase) with the following method::

    def legend_artist(self, legend, orig_handle, fontsize, handlebox)



## HandlerBase {doc}

    A Base class for default legend handlers.

    The derived classes are meant to override *create_artists* method, which
    has a following signature.::

      def create_artists(self, legend, orig_handle,
                         xdescent, ydescent, width, height, fontsize,
                         trans):

    The overridden method needs to create artists of the given
    transform that fits in the given dimension (xdescent, ydescent,
    width, height) that are scaled by fontsize if necessary.

    

## HandlerBase.legend_artist {doc}

        Return the artist that this HandlerBase generates for the given
        original artist/handle.

        Parameters
        ----------
        legend : :class:`matplotlib.legend.Legend` instance
            The legend for which these legend artists are being created.
        orig_handle : :class:`matplotlib.artist.Artist` or similar
            The object for which these legend artists are being created.
        fontsize : float or int
            The fontsize in pixels. The artists being created should
            be scaled according to the given fontsize.
        handlebox : :class:`matplotlib.offsetbox.OffsetBox` instance
            The box which has been created to hold this legend entry's
            artists. Artists created in the `legend_artist` method must
            be added to this handlebox inside this method.

        

## HandlerBase.legend_artist#for:a in artists {lead}
create_artists will return a list of artists.

## HandlerBase.legend_artist#return {lead}
we only return the first artist

## HandlerNpoints {doc}

    A legend handler that shows *numpoints* points in the legend entry.
    

## HandlerNpoints.__init__ {doc}

        Parameters
        ----------
        marker_pad : float
            Padding between points in legend entry.

        numpoints : int
            Number of points to show in legend entry.

        Notes
        -----
        Any other keyword arguments are given to `HandlerBase`.
        

## HandlerNpoints.get_xdata#if:numpoints > 1/assign:pad {lead}
we put some pad here to compensate the size of the marker

## HandlerNpointsYoffsets {doc}

    A legend handler that shows *numpoints* in the legend, and allows them to
    be individually offest in the y-direction.
    

## HandlerNpointsYoffsets.__init__ {doc}

        Parameters
        ----------
        numpoints : int
            Number of points to show in legend entry.

        yoffsets : array of floats
            Length *numpoints* list of y offsets for each point in
            legend entry.

        Notes
        -----
        Any other keyword arguments are given to `HandlerNpoints`.
        

## HandlerLine2D {doc}

    Handler for `.Line2D` instances.
    

## HandlerLine2D.__init__ {doc}

        Parameters
        ----------
        marker_pad : float
            Padding between points in legend entry.

        numpoints : int
            Number of points to show in legend entry.

        Notes
        -----
        Any other keyword arguments are given to `HandlerNpoints`.
        

## HandlerLine2D.create_artists#assign:legline._legmarker {lead}
we don't want to add this to the return list because
the texts and handles are assumed to be in one-to-one
correspondence.

## HandlerPatch {doc}

    Handler for `.Patch` instances.
    

## HandlerPatch.__init__ {doc}

        Parameters
        ----------
        patch_func : callable, optional
            The function that creates the legend key artist.
            *patch_func* should have the signature::

                def patch_func(legend=legend, orig_handle=orig_handle,
                               xdescent=xdescent, ydescent=ydescent,
                               width=width, height=height, fontsize=fontsize)

            Subsequently the created artist will have its ``update_prop``
            method called and the appropriate transform will be applied.

        Notes
        -----
        Any other keyword arguments are given to `HandlerBase`.
        

## HandlerLineCollection {doc}

    Handler for `.LineCollection` instances.
    

## HandlerRegularPolyCollection {doc}

    Handler for `.RegularPolyCollections`.
    

## HandlerRegularPolyCollection.update_prop#call:legend_handle.set_clip_box {lead}
legend._set_artist_props(legend_handle)

## HandlerPathCollection {doc}

    Handler for `.PathCollections`, which are used by `~.Axes.scatter`.
    

## HandlerCircleCollection {doc}

    Handler for `.CircleCollections`.
    

## HandlerErrorbar {doc}

    Handler for Errorbars.
    

## HandlerErrorbar.create_artists#if:plotlines is None {lead}
when plotlines are None (only errorbars are drawn), we just
make legline invisible.

## HandlerStem {doc}

    Handler for plots produced by `~.Axes.stem`.
    

## HandlerStem.__init__ {doc}

        Parameters
        ----------
        marker_pad : float
            Padding between points in legend entry. Default is 0.3.

        numpoints : int, optional
            Number of points to show in legend entry.

        bottom : float, optional

        yoffsets : array of floats, optional
            Length *numpoints* list of y offsets for each point in
            legend entry.

        Notes
        -----
        Any other keyword arguments are given to `HandlerNpointsYoffsets`.
        

## HandlerStem.create_artists#assign:using_linecoll {lead}
Check to see if the stemcontainer is storing lines as a list or a
LineCollection. Eventually using a list will be removed, and this
logic can also be removed.

## HandlerStem.create_artists#if:using_linecoll~1/assign:orig_update_func {lead}
change the function used by update_prop() from the default
to one that handles LineCollection

## HandlerStem._copy_collection_props {doc}

        Method to copy properties from a LineCollection (orig_handle) to a
        Line2D (legend_handle).
        

## HandlerTuple {doc}

    Handler for Tuple.

    Additional kwargs are passed through to `HandlerBase`.

    Parameters
    ----------
    ndivide : int, optional
        The number of sections to divide the legend area into. If None,
        use the length of the input tuple. Default is 1.


    pad : float, optional
        If None, fall back to ``legend.borderpad`` as the default.
        In units of fraction of font size. Default is None.
    

## HandlerPolyCollection {doc}

    Handler for `.PolyCollection` used in `~.Axes.fill_between` and
    `~.Axes.stackplot`.
    
