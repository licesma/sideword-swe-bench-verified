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

    Initialize the matplotlib figure and FacetGrid object.

    The :class:`FacetGrid` is an object that links a xarray DataArray to
    a matplotlib figure with a particular structure.

    In particular, :class:`FacetGrid` is used to draw plots with multiple
    Axes where each Axes shows the same relationship conditioned on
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
    axes : numpy object array
        Contains axes in corresponding position, as returned from
        plt.subplots
    col_labels : list
        list of :class:`matplotlib.text.Text` instances corresponding to column titles.
    row_labels : list
        list of :class:`matplotlib.text.Text` instances corresponding to row titles.
    fig : matplotlib.Figure
        The figure containing all the axes
    name_dicts : numpy object array
        Contains dictionaries mapping coordinate names to values. None is
        used as a sentinel value for axes which should remain empty, ie.
        sometimes the bottom right grid
    

## FacetGrid.__init__ {doc}

        Parameters
        ----------
        data : DataArray
            xarray DataArray to be plotted
        row, col : strings
            Dimesion names that define subsets of the data, which will be drawn
            on separate facets in the grid.
        col_wrap : int, optional
            "Wrap" the column variable at this width, so that the column facets
        sharex : bool, optional
            If true, the facets will share x axes
        sharey : bool, optional
            If true, the facets will share y axes
        figsize : tuple, optional
            A tuple (width, height) of the figure in inches.
            If set, overrides ``size`` and ``aspect``.
        aspect : scalar, optional
            Aspect ratio of each facet, so that ``aspect * size`` gives the
            width of each facet in inches
        size : scalar, optional
            Height (in inches) of each facet. See also: ``aspect``
        subplot_kws : dict, optional
            Dictionary of keyword arguments for matplotlib subplots

        

## FacetGrid.__init__#assign:rep_col {lead}
Handle corner case of nonunique coordinates

## FacetGrid.__init__#if:col and row {lead}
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

## FacetGrid.data {lead~1}
Set up the class attributes
---------------------------

## FacetGrid.data {lead~2}
First the public API

## FacetGrid._single_group {lead}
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
        kwargs :
            additional keyword arguments to func

        Returns
        -------
        self : FacetGrid object

        

## FacetGrid.map_dataarray#assign:func_kwargs {lead}
Order is important

## FacetGrid.map_dataarray#assign:x, y {lead}
Get x, y labels for the first subplot

## FacetGrid.map_dataarray#for:d, ax in zip(self.name_dicts.flat, self.axes.flat)/if:d is not None {lead}
None is the sentinel value

## FacetGrid.map_dataarray_line#for:d, ax in zip(self.name_dicts.flat, self.axes.flat)/if:d is not None {lead}
None is the sentinel value

## FacetGrid.map_dataset#for:d, ax in zip(self.name_dicts.flat, self.axes.flat)/if:d is not None {lead}
None is the sentinel value

## FacetGrid.map_dataset#for:d, ax in zip(self.name_dicts.flat, self.axes.flat)/if:d is not None/call:self._mappables.append {lead}
TODO: this is needed to get legends to work.
but maybe_mappable is a list in that case :/

## FacetGrid._finalize_grid {doc}
Finalize the annotations and layout.

## FacetGrid.add_legend#call:self.fig.draw~1 {lead}
Draw the plot to set the bounding boxes correctly

## FacetGrid.add_legend#assign:legend_width~1 {lead}
Calculate and set the new width of the figure so the legend fits

## FacetGrid.add_legend#call:self.fig.draw~2 {lead}
Draw the plot again to get the new transformations

## FacetGrid.add_legend#assign:legend_width~2 {lead}
Now calculate how much space we need on the right side

## FacetGrid.add_legend#assign:right {lead}
margin = .01
_space_needed = margin + space_needed

## FacetGrid.add_legend#call:self.fig.subplots_adjust {lead}
Place the subplot axes to give space for the legend

## FacetGrid.add_colorbar {doc}
Draw a colorbar
        

## FacetGrid.set_axis_labels {doc}
Set axis labels on the left column and bottom row of the grid.

## FacetGrid.set_axis_labels#if:x_var is not None/if:x_var in self.data.coords/else/call:self.set_xlabels {lead}
x_var is a string

## FacetGrid.set_xlabels {doc}
Label the x axis on the bottom row of the grid.

## FacetGrid.set_ylabels {doc}
Label the y axis on the left column of the grid.

## FacetGrid.set_titles {doc}

        Draw titles either above each facet or on the grid margins.

        Parameters
        ----------
        template : string
            Template for plot titles containing {coord} and {value}
        maxchar : int
            Truncate titles at maxchar
        kwargs : keyword args
            additional arguments to matplotlib.text

        Returns
        -------
        self: FacetGrid object

        

## FacetGrid.set_titles#if:self._single_group/for:d, ax in zip(self.name_dicts.flat, self.axes.flat)/if:d is not None {lead}
Only label the ones with data

## FacetGrid.set_titles#if:self._single_group/else/for:index, (ax, row_name, handle) in enumerate( zip(self.axes[:, -1], self.row_names, self.row_labels) ) {lead}
The row titles on the right edge of the grid

## FacetGrid.set_titles#if:self._single_group/else/for:index, (ax, col_name, handle) in enumerate( zip(self.axes[0, :], self.col_names, self.col_labels) ) {lead}
The column titles on the top row

## FacetGrid.set_ticks {doc}

        Set and control tick behavior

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
        args : strings
            Column names in self.data that identify variables with data to
            plot. The data for each variable is passed to `func` in the
            order the variables are specified in the call.
        kwargs : keyword arguments
            All keyword arguments are passed to the plotting function.

        Returns
        -------
        self : FacetGrid object

        

## FacetGrid.map#for:ax, namedict in zip(self.axes.flat, self.name_dicts.flat)/if:namedict is not None/if:maybe_mappable and hasattr(maybe_mappable, "autoscale_None") {lead}
TODO: better way to verify that an artist is mappable?
https://stackoverflow.com/questions/33023036/is-it-possible-to-detect-if-a-matplotlib-artist-is-a-mappable-suitable-for-use-w#33023522

## _easy_facetgrid {doc}

    Convenience method to call xarray.plot.FacetGrid from 2d plotting methods

    kwargs are the arguments to 2d plotting method
    
