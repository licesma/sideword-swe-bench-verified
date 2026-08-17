---
style: numpy
---

## <module> {doc}

Default legend handlers.

.. important::

    This is a low-level legend API, which most end users do not need.

    We recommend that you are familiar with the :doc:`legend guide
    </tutorials/intermediate/legend_guide>` before reading this documentation.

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
        legend : `~matplotlib.legend.Legend`
            The legend for which these legend artists are being created.
        orig_handle : :class:`matplotlib.artist.Artist` or similar
            The object for which these legend artists are being created.
        fontsize : int
            The fontsize in pixels. The artists being created should
            be scaled according to the given fontsize.
        handlebox : `matplotlib.offsetbox.OffsetBox`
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
        **kwargs
            Keyword arguments forwarded to `.HandlerBase`.
        

## HandlerNpoints.get_xdata#if:numpoints > 1/assign:pad {lead}
we put some pad here to compensate the size of the marker

## HandlerNpointsYoffsets {doc}

    A legend handler that shows *numpoints* in the legend, and allows them to
    be individually offset in the y-direction.
    

## HandlerNpointsYoffsets.__init__ {doc}

        Parameters
        ----------
        numpoints : int
            Number of points to show in legend entry.
        yoffsets : array of floats
            Length *numpoints* list of y offsets for each point in
            legend entry.
        **kwargs
            Keyword arguments forwarded to `.HandlerNpoints`.
        

## HandlerLine2DCompound {doc}

    Original handler for `.Line2D` instances, that relies on combining
    a line-only with a marker-only artist.  May be deprecated in the future.
    

## HandlerLine2DCompound.create_artists#assign:legline._legmarker {lead}
we don't want to add this to the return list because
the texts and handles are assumed to be in one-to-one
correspondence.

## _Line2DHandleList.__getitem__#if:index != 0/call:_api.warn_deprecated {lead}
Make HandlerLine2D return [self._legline] directly after
deprecation elapses.

## HandlerLine2D {doc}

    Handler for `.Line2D` instances.

    See Also
    --------
    HandlerLine2DCompound : An earlier handler implementation, which used one
                            artist for the line and another for the marker(s).
    

## HandlerLine2D.create_artists#if:self.get_numpoints(legend) == 1/assign:xdata {lead}
Special case: one wants a single marker in the center
and a line that extends on both sides. One will use a
3 points line, but only mark the #1 (i.e. middle) point.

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

        **kwargs
            Keyword arguments forwarded to `.HandlerBase`.
        

## HandlerStepPatch {doc}

    Handler for `~.matplotlib.patches.StepPatch` instances.
    

## HandlerStepPatch._create_line {lead}
Unfilled StepPatch should show as a line

## HandlerStepPatch._create_line#assign:legline {lead}
Overwrite manually because patch and line properties don't mix

## HandlerLineCollection {doc}

    Handler for `.LineCollection` instances.
    

## HandlerRegularPolyCollection {doc}
Handler for `.RegularPolyCollection`\s.

## HandlerRegularPolyCollection.update_prop#call:legend_handle.set_clip_box {lead}
legend._set_artist_props(legend_handle)

## HandlerPathCollection {doc}
Handler for `.PathCollection`\s, which are used by `~.Axes.scatter`.

## HandlerCircleCollection {doc}
Handler for `.CircleCollection`\s.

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
        marker_pad : float, default: 0.3
            Padding between points in legend entry.
        numpoints : int, optional
            Number of points to show in legend entry.
        bottom : float, optional

        yoffsets : array of floats, optional
            Length *numpoints* list of y offsets for each point in
            legend entry.
        **kwargs
            Keyword arguments forwarded to `.HandlerNpointsYoffsets`.
        

## HandlerStem.create_artists#assign:using_linecoll {lead}
Check to see if the stemcontainer is storing lines as a list or a
LineCollection. Eventually using a list will be removed, and this
logic can also be removed.

## HandlerStem.create_artists#if:using_linecoll/with:cbook._setattr_cm( self, _update_prop_func=self._copy_collection_props) {lead}
change the function used by update_prop() from the default
to one that handles LineCollection

## HandlerStem._copy_collection_props {doc}

        Copy properties from the `.LineCollection` *orig_handle* to the
        `.Line2D` *legend_handle*.
        

## HandlerTuple {doc}

    Handler for Tuple.
    

## HandlerTuple.__init__ {doc}

        Parameters
        ----------
        ndivide : int, default: 1
            The number of sections to divide the legend area into.  If None,
            use the length of the input tuple.
        pad : float, default: :rc:`legend.borderpad`
            Padding in units of fraction of font size.
        **kwargs
            Keyword arguments forwarded to `.HandlerBase`.
        

## HandlerPolyCollection {doc}

    Handler for `.PolyCollection` used in `~.Axes.fill_between` and
    `~.Axes.stackplot`.
    

## HandlerPolyCollection._update_prop#assign:legend_handle._facecolor {lead}
orig_handle is a PolyCollection and legend_handle is a Patch.
Directly set Patch color attributes (must be RGBA tuples).

## HandlerPolyCollection._update_prop#assign:legend_handle._hatch_color {lead}
Hatch color is anomalous in having no getters and setters.

## HandlerPolyCollection._update_prop#call:legend_handle.set_linewidth {lead}
Setters are fine for the remaining attributes.

## HandlerPolyCollection._update_prop#call:legend_handle.set_figure/arg:orig_handle.get_figure() {post}
Alpha is already taken into account by the color attributes.
