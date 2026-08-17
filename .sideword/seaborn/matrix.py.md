---
style: numpy
---

## <module> {doc}
Functions to visualize matrices of data.

## _index_to_label {doc}
Convert a pandas index or multiindex to an axis label.

## _index_to_ticklabels {doc}
Convert a pandas index or multiindex into ticklabels.

## _convert_colors {doc}
Convert either a list of colors or nested lists of colors to RGB.

## _convert_colors#try/return {lead}
If this works, there is only one level of colors

## _convert_colors#try/except:ValueError/return {lead}
If we get here, we have nested lists

## _matrix_mask {doc}
Ensure that data and mask are compatible and add missing values.

    Values will be plotted for cells where ``mask`` is ``False``.

    ``data`` is expected to be a DataFrame; ``mask`` can be an array or
    a DataFrame.

    

## _matrix_mask#if:isinstance(mask, np.ndarray)/if:mask.shape != data.shape {lead}
For array masks, ensure that shape matches data then convert

## _matrix_mask#if:isinstance(mask, np.ndarray)/elif:isinstance(mask, pd.DataFrame)/if:not mask.index.equals(data.index) and mask.columns.equals(data.columns) {lead}
For DataFrame masks, ensure that semantic labels match data

## _matrix_mask#assign:mask {lead}
Add any cells with missing data to the mask
This works around an issue where `plt.pcolormesh` doesn't represent
missing data properly

## _HeatMapper {doc}
Draw a heatmap plot of a matrix with nice labels and colormaps.

## _HeatMapper.__init__ {doc}
Initialize the plotting object.

## _HeatMapper.__init__#if:isinstance(data, pd.DataFrame) {lead}
We always want to have a DataFrame with semantic information
and an ndarray to pass to matplotlib

## _HeatMapper.__init__#assign:mask {lead}
Validate the mask and convert to DataFrame

## _HeatMapper.__init__#assign:xtickevery {lead}
Get good names for the rows and columns

## _HeatMapper.__init__#assign:xlabel {lead}
Get good names for the axis labels

## _HeatMapper.__init__#call:self._determine_cmap_params {lead}
Determine good default values for the colormapping

## _HeatMapper.__init__#if:annot is None or annot is False {lead}
Sort out the annotations

## _HeatMapper.data {lead}
Save other attributes to the object

## _HeatMapper._determine_cmap_params {doc}
Use some heuristics to set good defaults for colorbar and range.

## _HeatMapper._determine_cmap_params#assign:calc_data {lead}
plot_data is a np.ma.array instance

## _HeatMapper._determine_cmap_params#if:cmap is None {lead}
Choose default colormaps if not provided

## _HeatMapper._determine_cmap_params#if:center is not None {lead}
Recenter a divergent colormap

## _HeatMapper._determine_cmap_params#if:center is not None/assign:bad {lead}
Copy bad values
in mpl<3.2 only masked values are honored with "bad" color spec
(see https://github.com/matplotlib/matplotlib/pull/14257)

## _HeatMapper._determine_cmap_params#if:center is not None/assign:under {lead}
under/over values are set for sure when cmap extremes
do not map to the same color as +-inf

## _HeatMapper._annotate_heatmap {doc}
Add textual labels with the value in each cell.

## _HeatMapper._skip_ticks {doc}
Return ticks and labels at evenly spaced intervals.

## _HeatMapper._auto_ticks {doc}
Determine ticks and ticklabels that minimize overlap.

## _HeatMapper.plot {doc}
Draw the heatmap on the provided Axes.

## _HeatMapper.plot#call:despine {lead}
Remove all the Axes spines

## _HeatMapper.plot#if:"norm" not in kws {lead}
setting vmin/vmax in addition to norm is deprecated
so avoid setting if norm is set

## _HeatMapper.plot#assign:mesh {lead}
Draw the heatmap

## _HeatMapper.plot#call:ax.set~1 {lead}
Set the axis limits

## _HeatMapper.plot#call:ax.invert_yaxis {lead}
Invert the y axis to show the plot in matrix form

## _HeatMapper.plot#if:self.cbar {lead}
Possibly add a colorbar

## _HeatMapper.plot#if:self.cbar/if:kws.get('rasterized', False) {lead}
If rasterized is passed to pcolormesh, also rasterize the
colorbar to avoid white lines on the PDF rendering

## _HeatMapper.plot#if:isinstance(self.xticks, str) and self.xticks == "auto" {lead}
Add row and column labels

## _HeatMapper.plot#call:plt.setp/arg:ytl {trail}
GH2484

## _HeatMapper.plot#call:_draw_figure {lead}
Possibly rotate them if they overlap

## _HeatMapper.plot#call:ax.set~3 {lead}
Add the axis labels

## _HeatMapper.plot#if:self.annot {lead}
Annotate the cells with the formatted values

## heatmap {doc}
Plot rectangular data as a color-encoded matrix.

    This is an Axes-level function and will draw the heatmap into the
    currently-active Axes if none is provided to the ``ax`` argument.  Part of
    this Axes space will be taken and used to plot a colormap, unless ``cbar``
    is False or a separate Axes is provided to ``cbar_ax``.

    Parameters
    ----------
    data : rectangular dataset
        2D dataset that can be coerced into an ndarray. If a Pandas DataFrame
        is provided, the index/column information will be used to label the
        columns and rows.
    vmin, vmax : floats, optional
        Values to anchor the colormap, otherwise they are inferred from the
        data and other keyword arguments.
    cmap : matplotlib colormap name or object, or list of colors, optional
        The mapping from data values to color space. If not provided, the
        default will depend on whether ``center`` is set.
    center : float, optional
        The value at which to center the colormap when plotting divergent data.
        Using this parameter will change the default ``cmap`` if none is
        specified.
    robust : bool, optional
        If True and ``vmin`` or ``vmax`` are absent, the colormap range is
        computed with robust quantiles instead of the extreme values.
    annot : bool or rectangular dataset, optional
        If True, write the data value in each cell. If an array-like with the
        same shape as ``data``, then use this to annotate the heatmap instead
        of the data. Note that DataFrames will match on position, not index.
    fmt : str, optional
        String formatting code to use when adding annotations.
    annot_kws : dict of key, value mappings, optional
        Keyword arguments for :meth:`matplotlib.axes.Axes.text` when ``annot``
        is True.
    linewidths : float, optional
        Width of the lines that will divide each cell.
    linecolor : color, optional
        Color of the lines that will divide each cell.
    cbar : bool, optional
        Whether to draw a colorbar.
    cbar_kws : dict of key, value mappings, optional
        Keyword arguments for :meth:`matplotlib.figure.Figure.colorbar`.
    cbar_ax : matplotlib Axes, optional
        Axes in which to draw the colorbar, otherwise take space from the
        main Axes.
    square : bool, optional
        If True, set the Axes aspect to "equal" so each cell will be
        square-shaped.
    xticklabels, yticklabels : "auto", bool, list-like, or int, optional
        If True, plot the column names of the dataframe. If False, don't plot
        the column names. If list-like, plot these alternate labels as the
        xticklabels. If an integer, use the column names but plot only every
        n label. If "auto", try to densely plot non-overlapping labels.
    mask : bool array or DataFrame, optional
        If passed, data will not be shown in cells where ``mask`` is True.
        Cells with missing values are automatically masked.
    ax : matplotlib Axes, optional
        Axes in which to draw the plot, otherwise use the currently-active
        Axes.
    kwargs : other keyword arguments
        All other keyword arguments are passed to
        :meth:`matplotlib.axes.Axes.pcolormesh`.

    Returns
    -------
    ax : matplotlib Axes
        Axes object with the heatmap.

    See Also
    --------
    clustermap : Plot a matrix using hierarchical clustering to arrange the
                 rows and columns.

    Examples
    --------

    .. include:: ../docstrings/heatmap.rst

    

## heatmap#assign:plotter {lead}
Initialize the plotter object

## heatmap#assign:kwargs["linewidths"] {lead}
Add the pcolormesh kwargs here

## heatmap#if:ax is None {lead}
Draw the plot and return the Axes

## _DendrogramPlotter {doc}
Object for drawing tree of similarities between data rows/columns

## _DendrogramPlotter.__init__ {doc}
Plot a dendrogram of the relationships between the columns of data

        Parameters
        ----------
        data : pandas.DataFrame
            Rectangular data
        

## _DendrogramPlotter.__init__#assign:ticks {lead}
Dendrogram ends are always at multiples of 5, who knows why

## _DendrogramPlotter._calculate_linkage_fastcluster#assign:euclidean_methods {lead}
Fastcluster has a memory-saving vectorized version, but only
with certain linkage methods, and mostly with euclidean metric
vector_methods = ('single', 'centroid', 'median', 'ward')

## _DendrogramPlotter.calculate_dendrogram {doc}
Calculates a dendrogram based on the linkage matrix

        Made a separate function, not a property because don't want to
        recalculate the dendrogram every time it is accessed.

        Returns
        -------
        dendrogram : dict
            Dendrogram dictionary as returned by scipy.cluster.hierarchy
            .dendrogram. The important key-value pairing is
            "reordered_ind" which indicates the re-ordering of the matrix
        

## _DendrogramPlotter.reordered_ind {doc}
Indices of the matrix, reordered by the dendrogram

## _DendrogramPlotter.plot {doc}
Plots a dendrogram of the similarities between data on the axes

        Parameters
        ----------
        ax : matplotlib.axes.Axes
            Axes object upon which the dendrogram is plotted

        

## _DendrogramPlotter.plot#if:self.rotate/call:ax.set_ylim {lead}
Constants 10 and 1.05 come from
`scipy.cluster.hierarchy._plot_dendrogram`

## _DendrogramPlotter.plot#if:self.rotate/else/call:ax.set_xlim {lead}
Constants 10 and 1.05 come from
`scipy.cluster.hierarchy._plot_dendrogram`

## _DendrogramPlotter.plot#call:_draw_figure {lead}
Force a draw of the plot to avoid matplotlib window error

## dendrogram {doc}
Draw a tree diagram of relationships within a matrix

    Parameters
    ----------
    data : pandas.DataFrame
        Rectangular data
    linkage : numpy.array, optional
        Linkage matrix
    axis : int, optional
        Which axis to use to calculate linkage. 0 is rows, 1 is columns.
    label : bool, optional
        If True, label the dendrogram at leaves with column or row names
    metric : str, optional
        Distance metric. Anything valid for scipy.spatial.distance.pdist
    method : str, optional
        Linkage method to use. Anything valid for
        scipy.cluster.hierarchy.linkage
    rotate : bool, optional
        When plotting the matrix, whether to rotate it 90 degrees
        counter-clockwise, so the leaves face right
    tree_kws : dict, optional
        Keyword arguments for the ``matplotlib.collections.LineCollection``
        that is used for plotting the lines of the dendrogram tree.
    ax : matplotlib axis, optional
        Axis to plot on, otherwise uses current axis

    Returns
    -------
    dendrogramplotter : _DendrogramPlotter
        A Dendrogram plotter object.

    Notes
    -----
    Access the reordered dendrogram indices with
    dendrogramplotter.reordered_ind

    

## ClusterGrid.__init__ {doc}
Grid object for organizing clustered heatmap input on to axes

## ClusterGrid.ax_cbar {lead}
Initialize the colorbar axes in the gridspec so that tight_layout
works. We will move it where it belongs later. This is a hack.

## ClusterGrid.cax {trail}
Backwards compatibility

## ClusterGrid._preprocess_colors {doc}
Preprocess {row/col}_colors to extract labels and convert colors.

## ClusterGrid._preprocess_colors#if:colors is not None/if:isinstance(colors, (pd.DataFrame, pd.Series))/if:(not hasattr(data, "index") and axis == 0) or ( not hasattr(data, "columns") and axis == 1 ) {lead}
If data is unindexed, raise

## ClusterGrid._preprocess_colors#if:colors is not None/if:isinstance(colors, (pd.DataFrame, pd.Series))/if:axis == 0 {lead}
Ensure colors match data indices

## ClusterGrid._preprocess_colors#if:colors is not None/if:isinstance(colors, (pd.DataFrame, pd.Series))/assign:colors {lead}
Replace na's with white color
TODO We should set these to transparent instead

## ClusterGrid._preprocess_colors#if:colors is not None/if:isinstance(colors, (pd.DataFrame, pd.Series))/if:isinstance(colors, pd.DataFrame) {lead}
Extract color values and labels from frame/series

## ClusterGrid.format_data {doc}
Extract variables from data or use directly.

## ClusterGrid.format_data#if:pivot_kws is not None {lead}
Either the data is already in 2d matrix format, or need to do a pivot

## ClusterGrid.z_score {doc}
Standarize the mean and variance of the data axis

        Parameters
        ----------
        data2d : pandas.DataFrame
            Data to normalize
        axis : int
            Which axis to normalize across. If 0, normalize across rows, if 1,
            normalize across columns.

        Returns
        -------
        normalized : pandas.DataFrame
            Noramlized data with a mean of 0 and variance of 1 across the
            specified axis.
        

## ClusterGrid.standard_scale {doc}
Divide the data by the difference between the max and min

        Parameters
        ----------
        data2d : pandas.DataFrame
            Data to normalize
        axis : int
            Which axis to normalize across. If 0, normalize across rows, if 1,
            normalize across columns.

        Returns
        -------
        standardized : pandas.DataFrame
            Noramlized data with a mean of 0 and variance of 1 across the
            specified axis.

        

## ClusterGrid.standard_scale#if:axis == 1~1 {lead}
Normalize these values to range from 0 to 1

## ClusterGrid.dim_ratios {doc}
Get the proportions of the figure taken up by each axes.

## ClusterGrid.dim_ratios#if:colors is not None/if:np.ndim(colors) > 2 {lead}
Colors are encoded as rgb, so there is an extra dimension

## ClusterGrid.dim_ratios#call:ratios.append {lead}
Add the ratio for the heatmap itself

## ClusterGrid.color_list_to_matrix_and_cmap {doc}
Turns a list of colors into a numpy matrix and matplotlib colormap

        These arguments can now be plotted using heatmap(matrix, cmap)
        and the provided colors will be plotted.

        Parameters
        ----------
        colors : list of matplotlib colors
            Colors to label the rows or columns of a dataframe.
        ind : list of ints
            Ordering of the rows or columns, to reorder the original colors
            by the clustered dendrogram order
        axis : int
            Which axis this is labeling

        Returns
        -------
        matrix : numpy.array
            A numpy array of integer values, where each indexes into the cmap
        cmap : matplotlib.colors.ListedColormap

        

## ClusterGrid.color_list_to_matrix_and_cmap#try/except:ValueError/assign:m, n {lead}
We have a 2D color structure

## ClusterGrid.color_list_to_matrix_and_cmap#try/else/assign:m, n {lead}
We have one vector of colors

## ClusterGrid.color_list_to_matrix_and_cmap#assign:unique_colors {lead}
Map from unique colors to colormap index value

## ClusterGrid.color_list_to_matrix_and_cmap#assign:matrix~2 {lead}
Reorder for clustering and transpose for axis

## ClusterGrid.plot_dendrograms#if:row_cluster {lead}
Plot the row dendrogram

## ClusterGrid.plot_dendrograms#if:col_cluster {lead}
PLot the column dendrogram

## ClusterGrid.plot_colors {doc}
Plots color labels between the dendrogram and the heatmap

        Parameters
        ----------
        heatmap_kws : dict
            Keyword arguments heatmap

        

## ClusterGrid.plot_colors#assign:kws {lead}
Remove any custom colormap and centering
TODO this code has consistently caused problems when we
have missed kwargs that need to be excluded that it might
be better to rewrite *in*clusively.

## ClusterGrid.plot_colors#if:self.row_colors is not None {lead}
Plot the row colors

## ClusterGrid.plot_colors#if:self.row_colors is not None/if:self.row_color_labels is not None {lead}
Get row_color labels

## ClusterGrid.plot_colors#if:self.row_colors is not None/if:row_color_labels is not False {lead}
Adjust rotation of labels

## ClusterGrid.plot_colors#if:self.col_colors is not None {lead}
Plot the column colors

## ClusterGrid.plot_colors#if:self.col_colors is not None/if:self.col_color_labels is not None {lead}
Get col_color labels

## ClusterGrid.plot_colors#if:self.col_colors is not None/if:col_color_labels is not False {lead}
Adjust rotation of labels, place on right side

## ClusterGrid.plot_matrix#assign:xtl {lead}
Try to reorganize specified tick labels, if provided

## ClusterGrid.plot_matrix#assign:annot {lead}
Reorganize the annotations to match the heatmap

## ClusterGrid.plot_matrix#call:kws.setdefault {lead}
Setting ax_cbar=None in clustermap call implies no colorbar

## ClusterGrid.plot_matrix#if:self.ax_cbar is None/else/call:self.ax_cbar.set_axis_off {lead}
Turn the colorbar axes off for tight layout so that its
ticks don't interfere with the rest of the plot layout.
Then move it.

## ClusterGrid.plot#if:kws.get("square", False) {lead}
heatmap square=True sets the aspect ratio on the axes, but that is
not compatible with the multi-axes layout of clustergrid

## clustermap {doc}

    Plot a matrix dataset as a hierarchically-clustered heatmap.

    This function requires scipy to be available.

    Parameters
    ----------
    data : 2D array-like
        Rectangular data for clustering. Cannot contain NAs.
    pivot_kws : dict, optional
        If `data` is a tidy dataframe, can provide keyword arguments for
        pivot to create a rectangular dataframe.
    method : str, optional
        Linkage method to use for calculating clusters. See
        :func:`scipy.cluster.hierarchy.linkage` documentation for more
        information.
    metric : str, optional
        Distance metric to use for the data. See
        :func:`scipy.spatial.distance.pdist` documentation for more options.
        To use different metrics (or methods) for rows and columns, you may
        construct each linkage matrix yourself and provide them as
        `{row,col}_linkage`.
    z_score : int or None, optional
        Either 0 (rows) or 1 (columns). Whether or not to calculate z-scores
        for the rows or the columns. Z scores are: z = (x - mean)/std, so
        values in each row (column) will get the mean of the row (column)
        subtracted, then divided by the standard deviation of the row (column).
        This ensures that each row (column) has mean of 0 and variance of 1.
    standard_scale : int or None, optional
        Either 0 (rows) or 1 (columns). Whether or not to standardize that
        dimension, meaning for each row or column, subtract the minimum and
        divide each by its maximum.
    figsize : tuple of (width, height), optional
        Overall size of the figure.
    cbar_kws : dict, optional
        Keyword arguments to pass to `cbar_kws` in :func:`heatmap`, e.g. to
        add a label to the colorbar.
    {row,col}_cluster : bool, optional
        If ``True``, cluster the {rows, columns}.
    {row,col}_linkage : :class:`numpy.ndarray`, optional
        Precomputed linkage matrix for the rows or columns. See
        :func:`scipy.cluster.hierarchy.linkage` for specific formats.
    {row,col}_colors : list-like or pandas DataFrame/Series, optional
        List of colors to label for either the rows or columns. Useful to evaluate
        whether samples within a group are clustered together. Can use nested lists or
        DataFrame for multiple color levels of labeling. If given as a
        :class:`pandas.DataFrame` or :class:`pandas.Series`, labels for the colors are
        extracted from the DataFrames column names or from the name of the Series.
        DataFrame/Series colors are also matched to the data by their index, ensuring
        colors are drawn in the correct order.
    mask : bool array or DataFrame, optional
        If passed, data will not be shown in cells where `mask` is True.
        Cells with missing values are automatically masked. Only used for
        visualizing, not for calculating.
    {dendrogram,colors}_ratio : float, or pair of floats, optional
        Proportion of the figure size devoted to the two marginal elements. If
        a pair is given, they correspond to (row, col) ratios.
    cbar_pos : tuple of (left, bottom, width, height), optional
        Position of the colorbar axes in the figure. Setting to ``None`` will
        disable the colorbar.
    tree_kws : dict, optional
        Parameters for the :class:`matplotlib.collections.LineCollection`
        that is used to plot the lines of the dendrogram tree.
    kwargs : other keyword arguments
        All other keyword arguments are passed to :func:`heatmap`.

    Returns
    -------
    :class:`ClusterGrid`
        A :class:`ClusterGrid` instance.

    See Also
    --------
    heatmap : Plot rectangular data as a color-encoded matrix.

    Notes
    -----
    The returned object has a ``savefig`` method that should be used if you
    want to save the figure object without clipping the dendrograms.

    To access the reordered row indices, use:
    ``clustergrid.dendrogram_row.reordered_ind``

    Column indices, use:
    ``clustergrid.dendrogram_col.reordered_ind``

    Examples
    --------

    .. include:: ../docstrings/clustermap.rst

    
