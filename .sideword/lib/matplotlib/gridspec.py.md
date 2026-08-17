---
style: numpy
---

## <module> {doc}

:mod:`~matplotlib.gridspec` contains classes that help to layout multiple
`~.axes.Axes` in a grid-like pattern within a figure.

The `GridSpec` specifies the overall grid structure. Individual cells within
the grid are referenced by `SubplotSpec`\s.

Often, users need not access this module directly, and can use higher-level
methods like `~.pyplot.subplots`, `~.pyplot.subplot_mosaic` and
`~.Figure.subfigures`. See the tutorial
:doc:`/tutorials/intermediate/arranging_axes` for a guide.


## GridSpecBase {doc}

    A base class of GridSpec that specifies the geometry of the grid
    that a subplot will be placed.
    

## GridSpecBase.__init__ {doc}

        Parameters
        ----------
        nrows, ncols : int
            The number of rows and columns of the grid.
        width_ratios : array-like of length *ncols*, optional
            Defines the relative widths of the columns. Each column gets a
            relative width of ``width_ratios[i] / sum(width_ratios)``.
            If not given, all columns will have the same width.
        height_ratios : array-like of length *nrows*, optional
            Defines the relative heights of the rows. Each row gets a
            relative height of ``height_ratios[i] / sum(height_ratios)``.
            If not given, all rows will have the same height.
        

## GridSpecBase.get_geometry {doc}

        Return a tuple containing the number of rows and columns in the grid.
        

## GridSpecBase.get_subplot_params#pass {lead}
Must be implemented in subclasses

## GridSpecBase.new_subplotspec {doc}

        Create and return a `.SubplotSpec` instance.

        Parameters
        ----------
        loc : (int, int)
            The position of the subplot in the grid as
            ``(row_index, column_index)``.
        rowspan, colspan : int, default: 1
            The number of rows and columns the subplot should span in the grid.
        

## GridSpecBase.set_width_ratios {doc}

        Set the relative widths of the columns.

        *width_ratios* must be of length *ncols*. Each column gets a relative
        width of ``width_ratios[i] / sum(width_ratios)``.
        

## GridSpecBase.get_width_ratios {doc}

        Return the width ratios.

        This is *None* if no width ratios have been set explicitly.
        

## GridSpecBase.set_height_ratios {doc}

        Set the relative heights of the rows.

        *height_ratios* must be of length *nrows*. Each row gets a relative
        height of ``height_ratios[i] / sum(height_ratios)``.
        

## GridSpecBase.get_height_ratios {doc}

        Return the height ratios.

        This is *None* if no height ratios have been set explicitly.
        

## GridSpecBase.get_grid_positions {doc}

        Return the positions of the grid cells in figure coordinates.

        Parameters
        ----------
        fig : `~matplotlib.figure.Figure`
            The figure the grid should be applied to. The subplot parameters
            (margins and spacing between subplots) are taken from *fig*.
        raw : bool, default: False
            If *True*, the subplot parameters of the figure are not taken
            into account. The grid spans the range [0, 1] in both directions
            without margins and there is no space between grid cells. This is
            used for constrained_layout.

        Returns
        -------
        bottoms, tops, lefts, rights : array
            The bottom, top, left, right positions of the grid cells in
            figure coordinates.
        

## GridSpecBase.get_grid_positions#assign:cell_h {lead}
calculate accumulated heights of columns

## GridSpecBase.get_grid_positions#assign:cell_w {lead}
calculate accumulated widths of rows

## GridSpecBase._check_gridspec_exists {doc}

        Check if the figure already has a gridspec with these dimensions,
        or create a new one
        

## GridSpecBase._check_gridspec_exists#for:ax in figure.get_axes()/if:hasattr(ax, 'get_subplotspec')/if:hasattr(gs, 'get_topmost_subplotspec')/assign:gs {lead}
This is needed for colorbar gridspec layouts.
This is probably OK because this whole logic tree
is for when the user is doing simple things with the
add_subplot command.  For complicated layouts
like subgridspecs the proper gridspec is passed in...

## GridSpecBase._check_gridspec_exists#return {lead}
else gridspec not found:

## GridSpecBase.__getitem__ {doc}
Create and return a `.SubplotSpec` instance.

## GridSpecBase.__getitem__._normalize {trail}
Includes last index.

## GridSpecBase.__getitem__._normalize#if:isinstance(key, slice)/else/if:0 <= key < size/else {trail}
flat index

## GridSpecBase.__getitem__#if:isinstance(key, tuple)/else {trail}
Single key

## GridSpecBase.subplots {doc}

        Add all subplots specified by this `GridSpec` to its parent figure.

        See `.Figure.subplots` for detailed documentation.
        

## GridSpecBase.subplots#if:isinstance(sharex, Integral) {lead}
This check was added because it is very easy to type
`subplots(1, 2, 1)` when `subplot(1, 2, 1)` was intended.
In most cases, no error will ever occur, but mysterious behavior
will result because what was intended to be the subplot index is
instead treated as a bool for sharex.  This check should go away
once sharex becomes kwonly.

## GridSpecBase.subplots#assign:subplot_kw {lead}
don't mutate kwargs passed by user...

## GridSpecBase.subplots#assign:axarr {lead}
Create array to hold all axes.

## GridSpecBase.subplots#if:sharex in ["col", "all"] {lead}
turn off redundant tick labeling

## GridSpecBase.subplots#if:squeeze/return {lead}
Discarding unneeded dimensions that equal 1.  If we only have one
subplot, just return it instead of a 1-element array.

## GridSpecBase.subplots#if:squeeze/else/return {lead}
Returned axis array will be always 2-d, even if nrows=ncols=1.

## GridSpec {doc}

    A grid layout to place subplots within a figure.

    The location of the grid cells is determined in a similar way to
    `~.figure.SubplotParams` using *left*, *right*, *top*, *bottom*, *wspace*
    and *hspace*.

    Indexing a GridSpec instance returns a `.SubplotSpec`.
    

## GridSpec.__init__ {doc}

        Parameters
        ----------
        nrows, ncols : int
            The number of rows and columns of the grid.

        figure : `.Figure`, optional
            Only used for constrained layout to create a proper layoutgrid.

        left, right, top, bottom : float, optional
            Extent of the subplots as a fraction of figure width or height.
            Left cannot be larger than right, and bottom cannot be larger than
            top. If not given, the values will be inferred from a figure or
            rcParams at draw time. See also `GridSpec.get_subplot_params`.

        wspace : float, optional
            The amount of width reserved for space between subplots,
            expressed as a fraction of the average axis width.
            If not given, the values will be inferred from a figure or
            rcParams when necessary. See also `GridSpec.get_subplot_params`.

        hspace : float, optional
            The amount of height reserved for space between subplots,
            expressed as a fraction of the average axis height.
            If not given, the values will be inferred from a figure or
            rcParams when necessary. See also `GridSpec.get_subplot_params`.

        width_ratios : array-like of length *ncols*, optional
            Defines the relative widths of the columns. Each column gets a
            relative width of ``width_ratios[i] / sum(width_ratios)``.
            If not given, all columns will have the same width.

        height_ratios : array-like of length *nrows*, optional
            Defines the relative heights of the rows. Each row gets a
            relative height of ``height_ratios[i] / sum(height_ratios)``.
            If not given, all rows will have the same height.

        

## GridSpec.update {doc}

        Update the subplot parameters of the grid.

        Parameters that are not explicitly given are not changed. Setting a
        parameter to *None* resets it to :rc:`figure.subplot.*`.

        Parameters
        ----------
        left, right, top, bottom : float or None, optional
            Extent of the subplots as a fraction of figure width or height.
        wspace, hspace : float, optional
            Spacing between the subplots as a fraction of the average subplot
            width / height.
        

## GridSpec.get_subplot_params {doc}

        Return the `.SubplotParams` for the GridSpec.

        In order of precedence the values are taken from

        - non-*None* attributes of the GridSpec
        - the provided *figure*
        - :rc:`figure.subplot.*`
        

## GridSpec.locally_modified_subplot_params {doc}

        Return a list of the names of the subplot parameters explicitly set
        in the GridSpec.

        This is a subset of the attributes of `.SubplotParams`.
        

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
        rect : tuple of 4 floats, default: (0, 0, 1, 1), i.e. the whole figure
            (left, bottom, right, top) rectangle in normalized figure
            coordinates that the whole subplots area (including labels) will
            fit into.
        

## GridSpecFromSubplotSpec {doc}

    GridSpec whose subplot layout parameters are inherited from the
    location specified by a given SubplotSpec.
    

## GridSpecFromSubplotSpec.__init__ {doc}

        Parameters
        ----------
        nrows, ncols : int
            Number of rows and number of columns of the grid.
        subplot_spec : SubplotSpec
            Spec from which the layout parameters are inherited.
        wspace, hspace : float, optional
            See `GridSpec` for more details. If not specified default values
            (from the figure or rcParams) are used.
        height_ratios : array-like of length *nrows*, optional
            See `GridSpecBase` for details.
        width_ratios : array-like of length *ncols*, optional
            See `GridSpecBase` for details.
        

## GridSpecFromSubplotSpec.get_subplot_params {doc}
Return a dictionary of subplot layout parameters.

## GridSpecFromSubplotSpec.get_topmost_subplotspec {doc}

        Return the topmost `.SubplotSpec` instance associated with the subplot.
        

## SubplotSpec {doc}

    The location of a subplot in a `GridSpec`.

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
        num1-th cell and num2-th cell *inclusive*.

        The index starts from 0.
    

## SubplotSpec._from_subplot_args {doc}

        Construct a `.SubplotSpec` from a parent `.Figure` and either

        - a `.SubplotSpec` -- returned as is;
        - one or three numbers -- a MATLAB-style subplot specifier.
        

## SubplotSpec.num2~1#decorator:property {lead}
num2 is a property only to handle the case where it is None and someone
mutates num1.

## SubplotSpec.get_geometry {doc}

        Return the subplot geometry as tuple ``(n_rows, n_cols, start, stop)``.

        The indices *start* and *stop* define the range of the subplot within
        the `GridSpec`. *stop* is inclusive (i.e. for a single cell
        ``start == stop``).
        

## SubplotSpec.rowspan {doc}
The rows spanned by this subplot, as a `range` object.

## SubplotSpec.colspan {doc}
The columns spanned by this subplot, as a `range` object.

## SubplotSpec.colspan#assign:c1, c2 {lead}
We explicitly support num2 referring to a column on num1's *left*, so
we must sort the column indices here so that the range makes sense.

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
        `.GridSpecFromSubplotSpec`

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
        
