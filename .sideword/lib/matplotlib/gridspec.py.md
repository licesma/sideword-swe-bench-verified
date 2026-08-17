---
style: numpy
---

## <module> {doc}

:mod:`~matplotlib.gridspec` contains classes that help to layout multiple
`~axes.Axes` in a grid-like pattern within a figure.

The `GridSpec` specifies the overall grid structure. Individual cells within
the grid are referenced by `SubplotSpec`\s.

See the tutorial :ref:`sphx_glr_tutorials_intermediate_gridspec.py` for a
comprehensive usage guide.


## GridSpecBase {doc}

    A base class of GridSpec that specifies the geometry of the grid
    that a subplot will be placed.
    

## GridSpecBase.__init__ {doc}

        The number of rows and number of columns of the grid need to
        be set. Optionally, the ratio of heights and widths of rows and
        columns can be specified.
        

## GridSpecBase.get_geometry {doc}

        Return a tuple containing the number of rows and columns in the grid.
        

## GridSpecBase.new_subplotspec {doc}
Create and return a `.SubplotSpec` instance.

## GridSpecBase.get_grid_positions {doc}

        Return lists of bottom and top position of rows, left and
        right positions of columns.

        If raw=True, then these are all in units relative to the container
        with no margins.  (used for constrained_layout).
        

## GridSpecBase.get_grid_positions#assign:cell_h {lead}
calculate accumulated heights of columns

## GridSpecBase.get_grid_positions#assign:cell_w {lead}
calculate accumulated widths of rows

## GridSpecBase.__getitem__ {doc}
Create and return a `.SubplotSpec` instance.

## GridSpecBase.__getitem__._normalize {trail}
Includes last index.

## GridSpecBase.__getitem__._normalize#if:isinstance(key, slice)/else/if:0 <= key < size/else {trail}
flat index

## GridSpecBase.__getitem__#if:isinstance(key, tuple)/else {trail}
Single key

## GridSpec {doc}

    Specifies the geometry of the grid that a subplot can be placed in.

    The location of grid is determined by similar way as the SubplotParams.
    

## GridSpec.__init__ {doc}

        The number of rows and number of columns of the grid need to be set.
        Optionally, the subplot layout parameters (e.g., left, right, etc.)
        can be tuned.

        Parameters
        ----------
        nrows : int
            Number of rows in grid.

        ncols : int
            Number or columns in grid.

        figure : `~.figure.Figure`, optional

        left, right, top, bottom : float, optional
            Extent of the subplots as a fraction of figure width or height.
            Left cannot be larger than right, and bottom cannot be larger than
            top.

        wspace : float, optional
            The amount of width reserved for space between subplots,
            expressed as a fraction of the average axis width.

        hspace : float, optional
            The amount of height reserved for space between subplots,
            expressed as a fraction of the average axis height.

        width_ratios : length *ncols* iterable, optional
            Width ratios of the columns.

        height_ratios : length *nrows* iterable, optional
            Height ratios of the rows.

        Notes
        -----
        See `~.figure.SubplotParams` for descriptions of the layout parameters.
        

## GridSpec.__init__#if:self.figure is None or not self.figure.get_constrained_layout()/else {post}
by default the layoutbox for a gridspec will fill a figure.
but this can change below if the gridspec is created from a
subplotspec. (GridSpecFromSubplotSpec)

## GridSpec.__setstate__#assign:self._layoutbox {lead}
layoutboxes don't survive pickling...

## GridSpec.update {doc}

        Update the current values.

        Values set to None use the rcParams value.
        

## GridSpec.update#for:figmanager in _pylab_helpers.Gcf.figs.values()/for:ax in figmanager.canvas.figure.axes/if:not isinstance(ax, mpl.axes.SubplotBase) {lead}
copied from Figure.subplots_adjust

## GridSpec.update#for:figmanager in _pylab_helpers.Gcf.figs.values()/for:ax in figmanager.canvas.figure.axes/if:not isinstance(ax, mpl.axes.SubplotBase)/if:isinstance(ax._sharex, mpl.axes.SubplotBase) {lead}
Check if sharing a subplots axis

## GridSpec.get_subplot_params {doc}

        Return a dictionary of subplot layout parameters. The default
        parameters are from rcParams unless a figure attribute is set.
        

## GridSpec.tight_layout {doc}

        Adjust subplot parameters to give specified padding.

        Parameters
        ----------

        pad : float
            Padding between the figure edge and the edges of subplots, as a
            fraction of the font-size.
        h_pad, w_pad : float, optional
            Padding (height/width) between edges of adjacent subplots.
            Defaults to *pad*.
        rect : tuple of 4 floats, optional
            (left, bottom, right, top) rectangle in normalized figure
            coordinates that the whole subplots area (including labels) will
            fit into.  Default is (0, 0, 1, 1).
        

## GridSpecFromSubplotSpec {doc}

    GridSpec whose subplot layout parameters are inherited from the
    location specified by a given SubplotSpec.
    

## GridSpecFromSubplotSpec.__init__ {doc}

        The number of rows and number of columns of the grid need to
        be set. An instance of SubplotSpec is also needed to be set
        from which the layout parameters will be inherited. The wspace
        and hspace of the layout can be optionally specified or the
        default values (from the figure or rcParams) will be used.
        

## GridSpecFromSubplotSpec.__init__#assign:subspeclb {lead}
do the layoutboxes

## GridSpecFromSubplotSpec.__init__#if:subspeclb is None/else/assign:self._layoutbox {lead}
OK, this is needed to divide the figure.

## GridSpecFromSubplotSpec.get_subplot_params {doc}
Return a dictionary of subplot layout parameters.
        

## GridSpecFromSubplotSpec.get_topmost_subplotspec {doc}

        Return the topmost `.SubplotSpec` instance associated with the subplot.
        

## SubplotSpec {doc}

    Specifies the location of a subplot in a `GridSpec`.

    .. note::

        Likely, you'll never instantiate a `SubplotSpec` yourself. Instead you
        will typically obtain one from a `GridSpec` using item-access.

    Parameters
    ----------
    gridspec : `~matplotlib.gridspec.GridSpec`
        The GridSpec, which the subplot is referencing.
    num1, num2 : int
        The subplot will occupy the num1-th cell of the given
        gridspec.  If num2 is provided, the subplot will span between
        num1-th cell and num2-th cell.

        The index starts from 0.
    

## SubplotSpec._layoutbox {lead}
So note that here we don't assign any layout yet,
just make the layoutbox that will contain all items
associated w/ this axis.  This can include other axes like
a colorbar or a legend.

## SubplotSpec.__setstate__#assign:self._layoutbox {lead}
layoutboxes don't survive pickling...

## SubplotSpec.get_geometry {doc}

        Return the subplot geometry as tuple ``(n_rows, n_cols, start, stop)``.

        The indices *start* and *stop* define the range of the subplot within
        the `GridSpec`. *stop* is inclusive (i.e. for a single cell
        ``start == stop``).
        

## SubplotSpec.get_rows_columns {doc}

        Return the subplot row and column numbers as a tuple
        ``(n_rows, n_cols, row_start, row_stop, col_start, col_stop)``.
        

## SubplotSpec.get_position {doc}

        Update the subplot position from ``figure.subplotpars``.
        

## SubplotSpec.get_topmost_subplotspec {doc}

        Return the topmost `SubplotSpec` instance associated with the subplot.
        

## SubplotSpec.__eq__ {doc}

        Two SubplotSpecs are considered equal if they refer to the same
        position(s) in the same `GridSpec`.
        

## SubplotSpec.__eq__#return {lead}
other may not even have the attributes we are checking.

## SubplotSpec.subgridspec {doc}

        Create a GridSpec within this subplot.

        The created `.GridSpecFromSubplotSpec` will have this `SubplotSpec` as
        a parent.

        Parameters
        ----------
        nrows : int
            Number of rows in grid.

        ncols : int
            Number or columns in grid.

        Returns
        -------
        gridspec : `.GridSpecFromSubplotSpec`

        Other Parameters
        ----------------
        **kwargs
            All other parameters are passed to `.GridSpecFromSubplotSpec`.

        See Also
        --------
        matplotlib.pyplot.subplots

        Examples
        --------
        Adding three subplots in the space occupied by a single subplot::

            fig = plt.figure()
            gs0 = fig.add_gridspec(3, 1)
            ax1 = fig.add_subplot(gs0[0])
            ax2 = fig.add_subplot(gs0[1])
            gssub = gs0[2].subgridspec(1, 3)
            for i in range(3):
                fig.add_subplot(gssub[0, i])
        
