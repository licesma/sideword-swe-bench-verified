---
style: numpy
---

## _FONTSIZE {lead}
Overrides axes.labelsize, xtick.major.size, ytick.major.size
from mpl.rcParams

## _NTICKS {lead}
For major ticks on x, y axes

## _nicetitle {doc}

    Put coord, value in template and truncate at maxchar
    

## FacetGrid {doc}

    Initialize the Matplotlib figure and FacetGrid object.

    The :class:`FacetGrid` is an object that links a xarray DataArray to
    a Matplotlib figure with a particular structure.

    In particular, :class:`FacetGrid` is used to draw plots with multiple
    axes, where each axes shows the same relationship conditioned on
    different levels of some dimension. It's possible to condition on up to
    two variables by assigning variables to the rows and columns of the
    grid.

    The general approach to plotting here is called "small multiples",
    where the same kind of plot is repeated multiple times, and the
    specific use of small multiples to display the same relationship
    conditioned on one ore more other variables is often called a "trellis
    plot".

    The basic workflow is to initialize the :class:`FacetGrid` object with
    the DataArray and the variable names that are used to structure the grid.
    Then plotting functions can be applied to each subset by calling
    :meth:`FacetGrid.map_dataarray` or :meth:`FacetGrid.map`.

    Attributes
    ----------
    axs : ndarray of matplotlib.axes.Axes
        Array containing axes in corresponding position, as returned from
        :py:func:`matplotlib.pyplot.subplots`.
    col_labels : list of matplotlib.text.Annotation
        Column titles.
    row_labels : list of matplotlib.text.Annotation
        Row titles.
    fig : matplotlib.figure.Figure
        The figure containing all the axes.
    name_dicts : ndarray of dict
        Array containing dictionaries mapping coordinate names to values. ``None`` is
        used as a sentinel value for axes that should remain empty, i.e.,
        sometimes the rightmost grid positions in the bottom row.
    

## FacetGrid.__init__ {doc}

        Parameters
        ----------
        data : DataArray or Dataset
            DataArray or Dataset to be plotted.
        row, col : str
            Dimension names that define subsets of the data, which will be drawn
            on separate facets in the grid.
        col_wrap : int, optional
            "Wrap" the grid the for the column variable after this number of columns,
            adding rows if ``col_wrap`` is less than the number of facets.
        sharex : bool, optional
            If true, the facets will share *x* axes.
        sharey : bool, optional
            If true, the facets will share *y* axes.
        figsize : Iterable of float or None, optional
            A tuple (width, height) of the figure in inches.
            If set, overrides ``size`` and ``aspect``.
        aspect : scalar, default: 1
            Aspect ratio of each facet, so that ``aspect * size`` gives the
            width of each facet in inches.
        size : scalar, default: 3
            Height (in inches) of each facet. See also: ``aspect``.
        subplot_kws : dict, optional
            Dictionary of keyword arguments for Matplotlib subplots
            (:py:func:`matplotlib.pyplot.subplots`).

        

## FacetGrid.__init__#assign:rep_col {lead}
Handle corner case of nonunique coordinates

## FacetGrid.__init__#assign:single_group {lead}
single_group is the grouping variable, if there is exactly one

## FacetGrid.__init__#if:single_group~1 {lead}
Compute grid shape

## FacetGrid.__init__#if:single_group~1/if:col/assign:ncol {lead}
idea - could add heuristic for nice shapes like 3x4

## FacetGrid.__init__#if:single_group~1/if:col_wrap is not None/assign:ncol {lead}
Overrides previous settings

## FacetGrid.__init__#assign:subplot_kws {lead}
Set the subplot kwargs

## FacetGrid.__init__#if:figsize is None/assign:cbar_space {lead}
Calculate the base figure size with extra horizontal space for a
colorbar

## FacetGrid.__init__#assign:col_names {lead}
Set up the lists of names for the row and column facet variables

## FacetGrid.__init__#assign:self.data {lead~1}
Set up the class attributes
---------------------------

## FacetGrid.__init__#assign:self.data {lead~2}
First the public API

## FacetGrid.__init__#assign:self.figlegend {lead}
guides

## FacetGrid.__init__#assign:self._single_group {lead}
Next the private variables

## FacetGrid.map_dataarray {doc}

        Apply a plotting function to a 2d facet's subset of the data.

        This is more convenient and less general than ``FacetGrid.map``

        Parameters
        ----------
        func : callable
            A plotting function with the same signature as a 2d xarray
            plotting method such as `xarray.plot.imshow`
        x, y : string
            Names of the coordinates to plot on x, y axes
        **kwargs
            additional keyword arguments to func

        Returns
        -------
        self : FacetGrid object

        

## FacetGrid.map_dataarray#assign:func_kwargs {lead}
Order is important

## FacetGrid.map_dataarray#assign:x, y {lead}
Get x, y labels for the first subplot

## FacetGrid.map_dataarray#for:d, ax in zip(self.name_dicts.flat, self.axs.flat)/if:d is not None {lead}
None is the sentinel value

## FacetGrid.map_plot1d {doc}

        Apply a plotting function to a 1d facet's subset of the data.

        This is more convenient and less general than ``FacetGrid.map``

        Parameters
        ----------
        func :
            A plotting function with the same signature as a 1d xarray
            plotting method such as `xarray.plot.scatter`
        x, y :
            Names of the coordinates to plot on x, y axes
        **kwargs
            additional keyword arguments to func

        Returns
        -------
        self : FacetGrid object

        

## FacetGrid.map_plot1d#assign:self.data {lead}
Copy data to allow converting categoricals to integers and storing
them in self.data. It is not possible to copy in the init
unfortunately as there are tests that relies on self.data being
mutable (test_names_appear_somewhere()). Maybe something to deprecate
not sure how much that is used outside these tests.

## FacetGrid.map_plot1d#assign:hue {lead}
Handle hues:

## FacetGrid.map_plot1d#if:hueplt_norm.data is not None/if:not hueplt_norm.data_is_numeric/call:cbar_kwargs.update {lead}
TODO: Ticks seems a little too hardcoded, since it will always
show all the values. But maybe it's ok, since plotting hundreds
of categorical data isn't that meaningful anyway.

## FacetGrid.map_plot1d#assign:_size_r {lead}
Handle sizes:

## FacetGrid.map_plot1d#assign:func_kwargs {lead}
Add kwargs that are sent to the plotting function, # order is important ???

## FacetGrid.map_plot1d#assign:func_kwargs["add_colorbar"] {lead}
Annotations will be handled later, skip those parts in the plotfunc:

## FacetGrid.map_plot1d#if:kwargs.get("z") is not None/assign:add_labels_[:] {lead}
3d plots looks better with all labels. 3d plots can't sharex either so it
is easy to get lost while rotating the plots:

## FacetGrid.map_plot1d#if:kwargs.get("z") is not None/else/assign:add_labels_[-1, :, 0] {lead}
Subplots should have labels on the left and bottom edges only:

## FacetGrid.map_plot1d#if:kwargs.get("z") is not None/else/assign:add_labels_[-1, :, 0] {trail}
x

## FacetGrid.map_plot1d#if:kwargs.get("z") is not None/else/assign:add_labels_[:, 0, 1] {trail}
y

## FacetGrid.map_plot1d#if:kwargs.get("z") is not None/else/assign:add_labels_[:, 0, 1] {post}
add_labels_[:, :, 2] = True  # z

## FacetGrid.map_plot1d#if:self._single_group {lead}
Set up the lists of names for the row and column facet variables:

## FacetGrid.map_plot1d#for:add_lbls, d, ax in zip( add_labels_.reshape((self.axs.size, -1)), name_dicts.flat, self.axs.flat ) {lead}
Plot the data for each subplot:

## FacetGrid.map_plot1d#for:add_lbls, d, ax in zip( add_labels_.reshape((self.axs.size, -1)), name_dicts.flat, self.axs.flat )/if:d is not None {lead}
None is the sentinel value

## FacetGrid.map_plot1d#call:self._finalize_grid {lead}
Add titles and some touch ups:

## FacetGrid.map_plot1d#assign:add_colorbar, add_legend {lead}
kwargs.get("add_guide", None),
kwargs.get("hue_style", None),

## FacetGrid.map_plot1d#if:add_colorbar/if:"label" not in cbar_kwargs {lead}
Colorbar is after legend so it correctly fits the plot:

## FacetGrid.map_dataarray_line#for:d, ax in zip(self.name_dicts.flat, self.axs.flat)/if:d is not None {lead}
None is the sentinel value

## FacetGrid.map_dataset#if:func.__name__ == "quiver" and "scale" not in kwargs/raise:ValueError {post}
TODO: come up with an algorithm for reasonable scale choice

## FacetGrid.map_dataset#for:d, ax in zip(self.name_dicts.flat, self.axs.flat)/if:d is not None {lead}
None is the sentinel value

## FacetGrid.map_dataset#for:d, ax in zip(self.name_dicts.flat, self.axs.flat)/if:d is not None/call:self._mappables.append {lead}
TODO: this is needed to get legends to work.
but maybe_mappable is a list in that case :/

## FacetGrid._finalize_grid {doc}
Finalize the annotations and layout.

## FacetGrid._adjust_fig_for_guide#assign:renderer {lead}
Draw the plot to set the bounding boxes correctly

## FacetGrid._adjust_fig_for_guide#assign:guide_width~1 {lead}
Calculate and set the new width of the figure so the legend fits

## FacetGrid._adjust_fig_for_guide#call:self.fig.draw~2 {lead}
Draw the plot again to get the new transformations

## FacetGrid._adjust_fig_for_guide#assign:guide_width~2 {lead}
Now calculate how much space we need on the right side

## FacetGrid._adjust_fig_for_guide#assign:right {lead}
margin = .01
_space_needed = margin + space_needed

## FacetGrid._adjust_fig_for_guide#call:self.fig.subplots_adjust {lead}
Place the subplot axes to give space for the legend

## FacetGrid.add_colorbar {doc}
Draw a colorbar.

## FacetGrid.add_colorbar#if:hasattr(self._mappables[-1], "extend") {lead}
dont pass extend as kwarg if it is in the mappable

## FacetGrid.add_quiverkey#assign:self.quiverkey {post}
TODO: does not work because self.quiverkey.get_window_extent(renderer) = 0
https://github.com/matplotlib/matplotlib/issues/18530
self._adjust_fig_for_guide(self.quiverkey.text)

## FacetGrid._get_largest_lims#for:axis in ("x", "y", "z")/assign:lower, upper {lead}
Find the plot with the largest xlim values:

## FacetGrid._set_lims#for:ax in self.axs.flat {lead}
Set limits:

## FacetGrid.set_axis_labels {doc}
Set axis labels on the left column and bottom row of the grid.

## FacetGrid.set_xlabels {doc}
Label the x axis on the bottom row of the grid.

## FacetGrid.set_ylabels {doc}
Label the y axis on the left column of the grid.

## FacetGrid.set_zlabels {doc}
Label the z axis.

## FacetGrid.set_titles {doc}

        Draw titles either above each facet or on the grid margins.

        Parameters
        ----------
        template : str, default: "{coord} = {value}"
            Template for plot titles containing {coord} and {value}
        maxchar : int, default: 30
            Truncate titles at maxchar
        **kwargs : keyword args
            additional arguments to matplotlib.text

        Returns
        -------
        self: FacetGrid object

        

## FacetGrid.set_titles#if:self._single_group/for:d, ax in zip(self.name_dicts.flat, self.axs.flat)/if:d is not None {lead}
Only label the ones with data

## FacetGrid.set_titles#if:self._single_group/else/for:index, (ax, row_name, handle) in enumerate( zip(self.axs[:, -1], self.row_names, self.row_labels) ) {lead}
The row titles on the right edge of the grid

## FacetGrid.set_titles#if:self._single_group/else/for:index, (ax, col_name, handle) in enumerate( zip(self.axs[0, :], self.col_names, self.col_labels) ) {lead}
The column titles on the top row

## FacetGrid.set_ticks {doc}

        Set and control tick behavior.

        Parameters
        ----------
        max_xticks, max_yticks : int, optional
            Maximum number of labeled ticks to plot on x, y axes
        fontsize : string or int
            Font size as used by matplotlib text

        Returns
        -------
        self : FacetGrid object

        

## FacetGrid.set_ticks#assign:x_major_locator {lead}
Both are necessary

## FacetGrid.map {doc}

        Apply a plotting function to each facet's subset of the data.

        Parameters
        ----------
        func : callable
            A plotting function that takes data and keyword arguments. It
            must plot to the currently active matplotlib Axes and take a
            `color` keyword argument. If faceting on the `hue` dimension,
            it must also take a `label` keyword argument.
        *args : Hashable
            Column names in self.data that identify variables with data to
            plot. The data for each variable is passed to `func` in the
            order the variables are specified in the call.
        **kwargs : keyword arguments
            All keyword arguments are passed to the plotting function.

        Returns
        -------
        self : FacetGrid object

        

## FacetGrid.map#for:ax, namedict in zip(self.axs.flat, self.name_dicts.flat)/if:namedict is not None/if:maybe_mappable and hasattr(maybe_mappable, "autoscale_None") {lead}
TODO: better way to verify that an artist is mappable?
https://stackoverflow.com/questions/33023036/is-it-possible-to-detect-if-a-matplotlib-artist-is-a-mappable-suitable-for-use-w#33023522

## _easy_facetgrid {doc}

    Convenience method to call xarray.plot.FacetGrid from 2d plotting methods

    kwargs are the arguments to 2d plotting method
    

## _easy_facetgrid#if:kwargs.get("z") is not None/assign:sharex {lead}
3d plots doesn't support sharex, sharey, reset to mpl defaults:
