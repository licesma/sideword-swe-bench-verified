---
style: numpy
---

## _BaseGrid {doc}
Base class for grids of subplots.

## _BaseGrid.set {doc}
Set attributes on each subplot Axes.

## _BaseGrid.set#for:ax in self.axes.flat/if:ax is not None {trail}
Handle removed axes

## _BaseGrid.fig {doc}
DEPRECATED: prefer the `figure` property.

## _BaseGrid.fig#return {lead}
Grid.figure is preferred because it matches the Axes attribute name.
But as the maintanace burden on having this property is minimal,
let's be slow about formally deprecating it. For now just note its deprecation
in the docstring; add a warning in version 0.13, and eventually remove it.

## _BaseGrid.figure {doc}
Access the :class:`matplotlib.figure.Figure` object underlying the grid.

## _BaseGrid.apply {doc}

        Pass the grid to a user-supplied function and return self.

        The `func` must accept an object of this type for its first
        positional argument. Additional arguments are passed through.
        The return value of `func` is ignored; this method returns self.
        See the `pipe` method if you want the return value.

        Added in v0.12.0.

        

## _BaseGrid.pipe {doc}

        Pass the grid to a user-supplied function and return its value.

        The `func` must accept an object of this type for its first
        positional argument. Additional arguments are passed through.
        The return value of `func` becomes the return value of this method.
        See the `apply` method if you want to return self instead.

        Added in v0.12.0.

        

## _BaseGrid.savefig {doc}

        Save an image of the plot.

        This wraps :meth:`matplotlib.figure.Figure.savefig`, using bbox_inches="tight"
        by default. Parameters are passed through to the matplotlib function.

        

## Grid {doc}
A grid that can have multiple subplots and an external legend.

## Grid._extract_legend_handles {lead}
This attribute is set externally and is a hack to handle newer functions that
don't add proxy artists onto the Axes. We need an overall cleaner approach.

## Grid.tight_layout {doc}
Call fig.tight_layout within rect that exclude the legend.

## Grid.add_legend {doc}
Draw a legend, maybe placing it outside axes and resizing the figure.

        Parameters
        ----------
        legend_data : dict
            Dictionary mapping label names (or two-element tuples where the
            second element is a label name) to matplotlib artist handles. The
            default reads from ``self._legend_data``.
        title : string
            Title for the legend. The default reads from ``self._hue_var``.
        label_order : list of labels
            The order that the legend entries should appear in. The default
            reads from ``self.hue_names``.
        adjust_subtitles : bool
            If True, modify entries with invisible artists to left-align
            the labels and set the font size to that of a title.
        kwargs : key, value pairings
            Other keyword arguments are passed to the underlying legend methods
            on the Figure or Axes object.

        Returns
        -------
        self : Grid instance
            Returns self for easy chaining.

        

## Grid.add_legend#if:legend_data is None {lead}
Find the data for the legend

## Grid.add_legend#assign:labels {lead}
Unpack nested labels from a hierarchical legend

## Grid.add_legend#call:kwargs.setdefault {lead}
Set default legend kwargs

## Grid.add_legend#if:self._legend_out/assign:figlegend {lead}
Draw a full-figure legend outside the grid

## Grid.add_legend#if:self._legend_out/call:_draw_figure~1 {lead}
Draw the plot to set the bounding boxes correctly

## Grid.add_legend#if:self._legend_out/assign:legend_width~1 {lead}
Calculate and set the new width of the figure so the legend fits

## Grid.add_legend#if:self._legend_out/call:_draw_figure~2 {lead}
Draw the plot again to get the new transformations

## Grid.add_legend#if:self._legend_out/assign:legend_width~2 {lead}
Now calculate how much space we need on the right side

## Grid.add_legend#if:self._legend_out/call:self._figure.subplots_adjust {lead}
Place the subplot axes to give space for the legend

## Grid.add_legend#if:self._legend_out/else/assign:ax {lead}
Draw a legend in the first axis

## Grid._update_legend_data {doc}
Extract the legend data from an axes object and save it.

## Grid._update_legend_data#if:ax.legend_ is not None and self._extract_legend_handles {lead}
Get data directly from the legend, which is necessary
for newer functions that don't add labeled proxy artists

## Grid._update_legend_data#assign:ax.legend_ {lead}
Now clear the legend

## Grid._get_palette {doc}
Get a list of colors for the hue variable.

## Grid._get_palette#if:hue is None/else/if:palette is None {lead}
By default use either the current color palette or HUSL

## Grid._get_palette#if:hue is None/else/if:palette is None/elif:isinstance(palette, dict) {lead}
Allow for palette to map from hue variable names

## Grid._get_palette#if:hue is None/else/if:palette is None/else {lead}
Otherwise act as if we just got a list of colors

## Grid.legend {doc}
The :class:`matplotlib.legend.Legend` object, if present.

## Grid.tick_params {doc}
Modify the ticks, tick labels, and gridlines.

        Parameters
        ----------
        axis : {'x', 'y', 'both'}
            The axis on which to apply the formatting.
        kwargs : keyword arguments
            Additional keyword arguments to pass to
            :meth:`matplotlib.axes.Axes.tick_params`.

        Returns
        -------
        self : Grid instance
            Returns self for easy chaining.

        

## FacetGrid {doc}
Multi-plot grid for plotting conditional relationships.

## FacetGrid.__init__#assign:hue_var {lead}
Determine the hue facet layer information

## FacetGrid.__init__#if:row is None {lead}
Set up the lists of names for the row and column facet variables

## FacetGrid.__init__#assign:hue_kws {lead}
Additional dict of kwarg -> list of values for mapping the hue var

## FacetGrid.__init__#assign:none_na {lead}
Make a boolean mask that is True anywhere there is an NA
value in one of the faceting variables, but only if dropna is True

## FacetGrid.__init__#assign:ncol {lead}
Compute the grid shape

## FacetGrid.__init__#assign:figsize {lead}
Calculate the base figure size
This can get stretched later by a legend
TODO this doesn't account for axis labels

## FacetGrid.__init__#if:col_wrap is not None~2 {lead}
Validate some inputs

## FacetGrid.__init__#assign:subplot_kws {lead}
Build the subplot keyword dictionary

## FacetGrid.__init__#with:_disable_autolayout() {lead}
--- Initialize the subplot grid

## FacetGrid.__init__#if:col_wrap is None/else/if:gridspec_kws {lead}
If wrapping the col variable we need to make the grid ourselves

## FacetGrid._figure {lead~1}
--- Set up the class attributes

## FacetGrid._figure {lead~2}
Attributes that are part of the public API but accessed through
a  property so that Sphinx adds them to the auto class doc

## FacetGrid.data {lead}
Public attributes that aren't explicitly documented
(It's not obvious that having them be public was a good idea)

## FacetGrid.__init__#assign:self._nrow~2 {lead}
Next the private variables

## FacetGrid.__init__#call:self.set_titles {lead}
--- Make the axes look good

## FacetGrid.facet_data {doc}
Generator for name indices and data subsets for each facet.

        Yields
        ------
        (i, j, k), data_ijk : tuple of ints, DataFrame
            The ints provide an index into the {row, col, hue}_names attribute,
            and the dataframe contains a subset of the full data corresponding
            to each facet. The generator yields subsets that correspond with
            the self.axes.flat iterator, or self.axes[i, j] when `col_wrap`
            is None.

        

## FacetGrid.facet_data#if:self.row_names {lead}
Construct masks for the row variable

## FacetGrid.facet_data#if:self.col_names {lead}
Construct masks for the column variable

## FacetGrid.facet_data#if:self.hue_names {lead}
Construct masks for the hue variable

## FacetGrid.facet_data#for:(i, row), (j, col), (k, hue) in product(enumerate(row_masks), enumerate(col_masks), enumerate(hue_masks)) {lead}
Here is the main generator loop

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
        self : object
            Returns self.

        

## FacetGrid.map#assign:kw_color {lead}
If color was a keyword argument, grab it here

## FacetGrid.map#assign:func_module {lead}
How we use the function depends on where it comes from

## FacetGrid.map#if:func_module == "seaborn.categorical" {lead}
Check for categorical plots without order information

## FacetGrid.map#for:(row_i, col_j, hue_k), data_ijk in self.facet_data() {lead}
Iterate over the data subsets

## FacetGrid.map#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/if:not data_ijk.values.size {lead}
If this subset is null, move on

## FacetGrid.map#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/assign:modify_state {lead}
Get the current axis

## FacetGrid.map#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/assign:kwargs["color"] {lead}
Decide what color to plot with

## FacetGrid.map#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/for:kw, val_list in self.hue_kws.items() {lead}
Insert the other hue aesthetics if appropriate

## FacetGrid.map#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/if:self._hue_var is not None {lead}
Insert a label in the keyword arguments for the legend

## FacetGrid.map#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/assign:plot_data {lead}
Get the actual data we are going to plot with

## FacetGrid.map#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/if:func_module.startswith("matplotlib") {lead}
Some matplotlib functions don't handle pandas objects correctly

## FacetGrid.map#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/call:self._facet_plot {lead}
Draw the plot

## FacetGrid.map#call:self._finalize_grid {lead}
Finalize the annotations and layout

## FacetGrid.map_dataframe {doc}
Like ``.map`` but passes args as strings and inserts data in kwargs.

        This method is suitable for plotting with functions that accept a
        long-form DataFrame as a `data` keyword argument and access the
        data in that DataFrame using string variable names.

        Parameters
        ----------
        func : callable
            A plotting function that takes data and keyword arguments. Unlike
            the `map` method, a function used here must "understand" Pandas
            objects. It also must plot to the currently active matplotlib Axes
            and take a `color` keyword argument. If faceting on the `hue`
            dimension, it must also take a `label` keyword argument.
        args : strings
            Column names in self.data that identify variables with data to
            plot. The data for each variable is passed to `func` in the
            order the variables are specified in the call.
        kwargs : keyword arguments
            All keyword arguments are passed to the plotting function.

        Returns
        -------
        self : object
            Returns self.

        

## FacetGrid.map_dataframe#assign:kw_color {lead}
If color was a keyword argument, grab it here

## FacetGrid.map_dataframe#for:(row_i, col_j, hue_k), data_ijk in self.facet_data() {lead}
Iterate over the data subsets

## FacetGrid.map_dataframe#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/if:not data_ijk.values.size {lead}
If this subset is null, move on

## FacetGrid.map_dataframe#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/assign:modify_state {lead}
Get the current axis

## FacetGrid.map_dataframe#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/assign:kwargs["color"] {lead}
Decide what color to plot with

## FacetGrid.map_dataframe#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/for:kw, val_list in self.hue_kws.items() {lead}
Insert the other hue aesthetics if appropriate

## FacetGrid.map_dataframe#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/if:self._hue_var is not None {lead}
Insert a label in the keyword arguments for the legend

## FacetGrid.map_dataframe#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/if:self._dropna {lead}
Stick the facet dataframe into the kwargs

## FacetGrid.map_dataframe#for:(row_i, col_j, hue_k), data_ijk in self.facet_data()/call:self._facet_plot {lead}
Draw the plot

## FacetGrid.map_dataframe#assign:axis_labels {lead}
For axis labels, prefer to use positional args for backcompat
but also extract the x/y kwargs and use if no corresponding arg

## FacetGrid._facet_plot#if:str(func.__module__).startswith("seaborn") {lead}
Draw the plot

## FacetGrid._facet_plot#call:self._update_legend_data {lead}
Sort out the supporting information

## FacetGrid._finalize_grid {doc}
Finalize the annotations and layout.

## FacetGrid.facet_axis {doc}
Make the axis identified by these indices active and return it.

## FacetGrid.facet_axis#if:self._col_wrap is not None {lead}
Calculate the actual indices of the axes to plot on

## FacetGrid.facet_axis#if:modify_state {lead}
Get a reference to the axes object we want, and make it active

## FacetGrid.despine {doc}
Remove axis spines from the facets.

## FacetGrid.set_axis_labels {doc}
Set axis labels on the left column and bottom row of the grid.

## FacetGrid.set_xlabels {doc}
Label the x axis on the bottom row of the grid.

## FacetGrid.set_ylabels {doc}
Label the y axis on the left column of the grid.

## FacetGrid.set_xticklabels {doc}
Set x axis tick labels of the grid.

## FacetGrid.set_yticklabels {doc}
Set y axis tick labels on the left column of the grid.

## FacetGrid.set_titles {doc}
Draw titles either above each facet or on the grid margins.

        Parameters
        ----------
        template : string
            Template for all titles with the formatting keys {col_var} and
            {col_name} (if using a `col` faceting variable) and/or {row_var}
            and {row_name} (if using a `row` faceting variable).
        row_template:
            Template for the row variable when titles are drawn on the grid
            margins. Must have {row_var} and {row_name} formatting keys.
        col_template:
            Template for the row variable when titles are drawn on the grid
            margins. Must have {col_var} and {col_name} formatting keys.

        Returns
        -------
        self: object
            Returns self.

        

## FacetGrid.set_titles#if:row_template is None {lead}
Establish default templates

## FacetGrid.set_titles#if:self._margin_titles/for:text in self._margin_titles_texts {lead}
Remove any existing title texts

## FacetGrid.set_titles#if:self._margin_titles/if:self.row_names is not None/for:i, row_name in enumerate(self.row_names) {lead}
Draw the row titles on the right edge of the grid

## FacetGrid.set_titles#if:self._margin_titles/if:self.col_names is not None/for:j, col_name in enumerate(self.col_names) {lead}
Draw the column titles  as normal titles

## FacetGrid.set_titles#if:(self._row_var is not None) and (self._col_var is not None) {lead}
Otherwise title each facet with all the necessary information

## FacetGrid.set_titles#if:(self._row_var is not None) and (self._col_var is not None)/elif:self.col_names is not None and len(self.col_names)/for:i, col_name in enumerate(self.col_names)/call:self.axes.flat[i].set_title {lead}
Index the flat array so col_wrap works

## FacetGrid.refline {doc}
Add a reference line(s) to each facet.

        Parameters
        ----------
        x, y : numeric
            Value(s) to draw the line(s) at.
        color : :mod:`matplotlib color <matplotlib.colors>`
            Specifies the color of the reference line(s). Pass ``color=None`` to
            use ``hue`` mapping.
        linestyle : str
            Specifies the style of the reference line(s).
        line_kws : key, value mappings
            Other keyword arguments are passed to :meth:`matplotlib.axes.Axes.axvline`
            when ``x`` is not None and :meth:`matplotlib.axes.Axes.axhline` when ``y``
            is not None.

        Returns
        -------
        :class:`FacetGrid` instance
            Returns ``self`` for easy method chaining.

        

## FacetGrid.axes#decorator:property {lead}
------ Properties that are part of the public API and documented by Sphinx

## FacetGrid.axes {doc}
An array of the :class:`matplotlib.axes.Axes` objects in the grid.

## FacetGrid.ax {doc}
The :class:`matplotlib.axes.Axes` when no faceting variables are assigned.

## FacetGrid.axes_dict {doc}
A mapping of facet names to corresponding :class:`matplotlib.axes.Axes`.

        If only one of ``row`` or ``col`` is assigned, each key is a string
        representing a level of that variable. If both facet dimensions are
        assigned, each key is a ``({row_level}, {col_level})`` tuple.

        

## FacetGrid._inner_axes#decorator:property {lead}
------ Private properties, that require some computation to get

## FacetGrid._inner_axes {doc}
Return a flat array of the inner axes.

## FacetGrid._left_axes {doc}
Return a flat array of the left column of axes.

## FacetGrid._not_left_axes {doc}
Return a flat array of axes that aren't on the left column.

## FacetGrid._bottom_axes {doc}
Return a flat array of the bottom row of axes.

## FacetGrid._not_bottom_axes {doc}
Return a flat array of axes that aren't on the bottom row.

## PairGrid {doc}
Subplot grid for plotting pairwise relationships in a dataset.

    This object maps each variable in a dataset onto a column and row in a
    grid of multiple axes. Different axes-level plotting functions can be
    used to draw bivariate plots in the upper and lower triangles, and the
    marginal distribution of each variable can be shown on the diagonal.

    Several different common plots can be generated in a single line using
    :func:`pairplot`. Use :class:`PairGrid` when you need more flexibility.

    See the :ref:`tutorial <grid_tutorial>` for more information.

    

## PairGrid.__init__ {doc}
Initialize the plot figure and PairGrid object.

        Parameters
        ----------
        data : DataFrame
            Tidy (long-form) dataframe where each column is a variable and
            each row is an observation.
        hue : string (variable name)
            Variable in ``data`` to map plot aspects to different colors. This
            variable will be excluded from the default x and y variables.
        vars : list of variable names
            Variables within ``data`` to use, otherwise use every column with
            a numeric datatype.
        {x, y}_vars : lists of variable names
            Variables within ``data`` to use separately for the rows and
            columns of the figure; i.e. to make a non-square plot.
        hue_order : list of strings
            Order for the levels of the hue variable in the palette
        palette : dict or seaborn color palette
            Set of colors for mapping the ``hue`` variable. If a dict, keys
            should be values  in the ``hue`` variable.
        hue_kws : dictionary of param -> list of values mapping
            Other keyword arguments to insert into the plotting call to let
            other plot attributes vary across levels of the hue variable (e.g.
            the markers in a scatterplot).
        corner : bool
            If True, don't add axes to the upper (off-diagonal) triangle of the
            grid, making this a "corner" plot.
        height : scalar
            Height (in inches) of each facet.
        aspect : scalar
            Aspect * height gives the width (in inches) of each facet.
        layout_pad : scalar
            Padding between axes; passed to ``fig.tight_layout``.
        despine : boolean
            Remove the top and right spines from the plots.
        dropna : boolean
            Drop missing values from the data before plotting.

        See Also
        --------
        pairplot : Easily drawing common uses of :class:`PairGrid`.
        FacetGrid : Subplot grid for plotting conditional relationships.

        Examples
        --------

        .. include:: ../docstrings/PairGrid.rst

        

## PairGrid.__init__#assign:numeric_cols {lead}
Sort out the variables that define the grid

## PairGrid.__init__#assign:figsize {lead}
Create the figure and the array of subplots

## PairGrid._corner {lead}
Possibly remove upper axes to make a corner grid
Note: setting up the axes is usually the most time-intensive part
of using the PairGrid. We are foregoing the speed improvement that
we would get by just not setting up the hidden axes so that we can
avoid implementing fig.subplots ourselves. But worth thinking about.

## PairGrid.diag_sharey {lead}
Save what we are going to do with the diagonal

## PairGrid.__init__#call:self._add_axis_labels {lead}
Label the axes

## PairGrid._hue_var {lead}
Sort out the hue variable

## PairGrid.__init__#if:hue is None/else/assign:hue_names {lead}
We need hue_order and hue_names because the former is used to control
the order of drawing and the latter is used to control the order of
the legend. hue_names can become string-typed while hue_order must
retain the type of the input data. This is messy but results from
the fact that PairGrid can implement the hue-mapping logic itself
(and was originally written exclusively that way) but now can delegate
to the axes-level functions, while always handling legend creation.
See GH2307

## PairGrid.__init__#if:hue is None/else/if:dropna/assign:hue_names {lead}
Filter NA from the list of unique hue names

## PairGrid.hue_kws {lead}
Additional dict of kwarg -> list of values for mapping the hue var

## PairGrid.__init__#for:ax in axes[:-1, :].flat {lead}
Make the plot look nice

## PairGrid.map {doc}
Plot with the same function in every subplot.

        Parameters
        ----------
        func : callable plotting function
            Must take x, y arrays as positional arguments and draw onto the
            "currently active" matplotlib Axes. Also needs to accept kwargs
            called ``color`` and  ``label``.

        

## PairGrid.map_lower {doc}
Plot with a bivariate function on the lower diagonal subplots.

        Parameters
        ----------
        func : callable plotting function
            Must take x, y arrays as positional arguments and draw onto the
            "currently active" matplotlib Axes. Also needs to accept kwargs
            called ``color`` and  ``label``.

        

## PairGrid.map_upper {doc}
Plot with a bivariate function on the upper diagonal subplots.

        Parameters
        ----------
        func : callable plotting function
            Must take x, y arrays as positional arguments and draw onto the
            "currently active" matplotlib Axes. Also needs to accept kwargs
            called ``color`` and  ``label``.

        

## PairGrid.map_offdiag {doc}
Plot with a bivariate function on the off-diagonal subplots.

        Parameters
        ----------
        func : callable plotting function
            Must take x, y arrays as positional arguments and draw onto the
            "currently active" matplotlib Axes. Also needs to accept kwargs
            called ``color`` and  ``label``.

        

## PairGrid.map_diag {doc}
Plot with a univariate function on each diagonal subplot.

        Parameters
        ----------
        func : callable plotting function
            Must take an x array as a positional argument and draw onto the
            "currently active" matplotlib Axes. Also needs to accept kwargs
            called ``color`` and  ``label``.

        

## PairGrid.map_diag#if:self.diag_axes is None {lead}
Add special diagonal axes for the univariate plot

## PairGrid.map_diag#if:self.diag_axes is None/for:i, y_var in enumerate(self.y_vars)/for:j, x_var in enumerate(self.x_vars)/if:x_var == y_var/call:diag_vars.append {lead}
Make the density axes

## PairGrid.map_diag#if:self.diag_axes is None/for:i, y_var in enumerate(self.y_vars)/for:j, x_var in enumerate(self.x_vars)/if:x_var == y_var/if:not plt.rcParams.get("ytick.left", True) {lead}
Work around matplotlib bug
https://github.com/matplotlib/matplotlib/issues/15188

## PairGrid.map_diag#if:self.diag_axes is None/for:i, y_var in enumerate(self.y_vars)/for:j, x_var in enumerate(self.x_vars)/if:x_var == y_var/if:self._corner {lead}
Remove main y axis from density axes in a corner plot

## PairGrid.map_diag#if:self.diag_axes is None/for:i, y_var in enumerate(self.y_vars)/for:j, x_var in enumerate(self.x_vars)/if:x_var == y_var/if:self._corner/if:self._despine {post}
TODO add optional density ticks (on the right)
when drawing a corner plot?

## PairGrid.map_diag#for:var, ax in zip(self.diag_vars, self.diag_axes) {lead}
Loop over diagonal variables and axes, making one plot in each

## PairGrid._map_diag_iter_hue {doc}
Put marginal plot on each diagonal axes, iterating over hue.

## PairGrid._map_diag_iter_hue#assign:fixed_color {lead}
Plot on each of the diagonal axes

## PairGrid._map_diag_iter_hue#for:var, ax in zip(self.diag_vars, self.diag_axes)/for:k, label_k in enumerate(self._hue_order)/try {lead}
Attempt to get data for this level, allowing for empty

## PairGrid._map_bivariate {doc}
Draw a bivariate plot on the indicated axes.

## PairGrid._map_bivariate#import:.distributions {lead}
This is a hack to handle the fact that new distribution plots don't add
their artists onto the axes. This is probably superior in general, but
we'll need a better way to handle it in the axisgrid functions.

## PairGrid._map_bivariate#assign:kws {trail}
Use copy as we insert other kwargs

## PairGrid._map_bivariate#for:i, j in indices/if:ax is None {trail}
i.e. we are in corner mode

## PairGrid._plot_bivariate {doc}
Draw a bivariate plot on the specified axes.

## PairGrid._plot_bivariate_iter_hue {doc}
Draw a bivariate plot while iterating over hue subsets.

## PairGrid._plot_bivariate_iter_hue#for:k, label_k in enumerate(self._hue_order)/try {lead}
Attempt to get data for this level, allowing for empty

## PairGrid._add_axis_labels {doc}
Add labels to the left and bottom Axes.

## PairGrid._find_numeric_cols {doc}
Find which variables in a DataFrame are numeric.

## JointGrid {doc}
Grid for drawing a bivariate plot with marginal univariate plots.

    Many plots can be drawn by using the figure-level interface :func:`jointplot`.
    Use this class directly when you need more flexibility.

    

## JointGrid.__init__#assign:f {lead}
Set up the subplot grid

## JointGrid.__init__#call:plt.setp~1 {lead}
Turn off tick visibility for the measure axis on the marginal plots

## JointGrid.__init__#if:not marginal_ticks~1 {lead}
Turn off the ticks on the density axis for the marginal plots

## JointGrid.__init__#assign:p {lead}
Process the input variables

## JointGrid.__init__#if:dropna {lead}
Possibly drop NA

## JointGrid._hue_params {lead}
Store the semantic mapping parameters for axes-level functions

## JointGrid.__init__#call:utils.despine {lead}
Make the grid look nice

## JointGrid._inject_kwargs {doc}
Add params to kws if they are accepted by func.

## JointGrid.plot {doc}
Draw the plot by passing functions for joint and marginal axes.

        This method passes the ``kwargs`` dictionary to both functions. If you
        need more control, call :meth:`JointGrid.plot_joint` and
        :meth:`JointGrid.plot_marginals` directly with specific parameters.

        Parameters
        ----------
        joint_func, marginal_func : callables
            Functions to draw the bivariate and univariate plots. See methods
            referenced above for information about the required characteristics
            of these functions.
        kwargs
            Additional keyword arguments are passed to both functions.

        Returns
        -------
        :class:`JointGrid` instance
            Returns ``self`` for easy method chaining.

        

## JointGrid.plot_joint {doc}
Draw a bivariate plot on the joint axes of the grid.

        Parameters
        ----------
        func : plotting callable
            If a seaborn function, it should accept ``x`` and ``y``. Otherwise,
            it must accept ``x`` and ``y`` vectors of data as the first two
            positional arguments, and it must plot on the "current" axes.
            If ``hue`` was defined in the class constructor, the function must
            accept ``hue`` as a parameter.
        kwargs
            Keyword argument are passed to the plotting function.

        Returns
        -------
        :class:`JointGrid` instance
            Returns ``self`` for easy method chaining.

        

## JointGrid.plot_marginals {doc}
Draw univariate plots on each marginal axes.

        Parameters
        ----------
        func : plotting callable
            If a seaborn function, it should  accept ``x`` and ``y`` and plot
            when only one of them is defined. Otherwise, it must accept a vector
            of data as the first positional argument and determine its orientation
            using the ``vertical`` parameter, and it must plot on the "current" axes.
            If ``hue`` was defined in the class constructor, it must accept ``hue``
            as a parameter.
        kwargs
            Keyword argument are passed to the plotting function.

        Returns
        -------
        :class:`JointGrid` instance
            Returns ``self`` for easy method chaining.

        

## JointGrid.plot_marginals#assign:seaborn_func {lead}
deprecated distplot has a legacy API, special case it

## JointGrid.plot_marginals#if:"orientation" in func_params/assign:orient_kw_x {lead}
e.g. plt.hist

## JointGrid.plot_marginals#if:"orientation" in func_params/elif:"vertical" in func_params/assign:orient_kw_x {lead}
e.g. sns.distplot (also how did this get backwards?)

## JointGrid.refline {doc}
Add a reference line(s) to joint and/or marginal axes.

        Parameters
        ----------
        x, y : numeric
            Value(s) to draw the line(s) at.
        joint, marginal : bools
            Whether to add the reference line(s) to the joint/marginal axes.
        color : :mod:`matplotlib color <matplotlib.colors>`
            Specifies the color of the reference line(s).
        linestyle : str
            Specifies the style of the reference line(s).
        line_kws : key, value mappings
            Other keyword arguments are passed to :meth:`matplotlib.axes.Axes.axvline`
            when ``x`` is not None and :meth:`matplotlib.axes.Axes.axhline` when ``y``
            is not None.

        Returns
        -------
        :class:`JointGrid` instance
            Returns ``self`` for easy method chaining.

        

## JointGrid.set_axis_labels {doc}
Set axis labels on the bivariate axes.

        Parameters
        ----------
        xlabel, ylabel : strings
            Label names for the x and y variables.
        kwargs : key, value mappings
            Other keyword arguments are passed to the following functions:

            - :meth:`matplotlib.axes.Axes.set_xlabel`
            - :meth:`matplotlib.axes.Axes.set_ylabel`

        Returns
        -------
        :class:`JointGrid` instance
            Returns ``self`` for easy method chaining.

        

## pairplot {doc}
Plot pairwise relationships in a dataset.

    By default, this function will create a grid of Axes such that each numeric
    variable in ``data`` will by shared across the y-axes across a single row and
    the x-axes across a single column. The diagonal plots are treated
    differently: a univariate distribution plot is drawn to show the marginal
    distribution of the data in each column.

    It is also possible to show a subset of variables or plot different
    variables on the rows and columns.

    This is a high-level interface for :class:`PairGrid` that is intended to
    make it easy to draw a few common styles. You should use :class:`PairGrid`
    directly if you need more flexibility.

    Parameters
    ----------
    data : `pandas.DataFrame`
        Tidy (long-form) dataframe where each column is a variable and
        each row is an observation.
    hue : name of variable in ``data``
        Variable in ``data`` to map plot aspects to different colors.
    hue_order : list of strings
        Order for the levels of the hue variable in the palette
    palette : dict or seaborn color palette
        Set of colors for mapping the ``hue`` variable. If a dict, keys
        should be values  in the ``hue`` variable.
    vars : list of variable names
        Variables within ``data`` to use, otherwise use every column with
        a numeric datatype.
    {x, y}_vars : lists of variable names
        Variables within ``data`` to use separately for the rows and
        columns of the figure; i.e. to make a non-square plot.
    kind : {'scatter', 'kde', 'hist', 'reg'}
        Kind of plot to make.
    diag_kind : {'auto', 'hist', 'kde', None}
        Kind of plot for the diagonal subplots. If 'auto', choose based on
        whether or not ``hue`` is used.
    markers : single matplotlib marker code or list
        Either the marker to use for all scatterplot points or a list of markers
        with a length the same as the number of levels in the hue variable so that
        differently colored points will also have different scatterplot
        markers.
    height : scalar
        Height (in inches) of each facet.
    aspect : scalar
        Aspect * height gives the width (in inches) of each facet.
    corner : bool
        If True, don't add axes to the upper (off-diagonal) triangle of the
        grid, making this a "corner" plot.
    dropna : boolean
        Drop missing values from the data before plotting.
    {plot, diag, grid}_kws : dicts
        Dictionaries of keyword arguments. ``plot_kws`` are passed to the
        bivariate plotting function, ``diag_kws`` are passed to the univariate
        plotting function, and ``grid_kws`` are passed to the :class:`PairGrid`
        constructor.

    Returns
    -------
    grid : :class:`PairGrid`
        Returns the underlying :class:`PairGrid` instance for further tweaking.

    See Also
    --------
    PairGrid : Subplot grid for more flexible plotting of pairwise relationships.
    JointGrid : Grid for plotting joint and marginal distributions of two variables.

    Examples
    --------

    .. include:: ../docstrings/pairplot.rst

    

## pairplot#import:.distributions {lead}
Avoid circular import

## pairplot#if:size is not None {lead}
Handle deprecations

## pairplot#if:diag_kind == "auto" {lead}
Resolve "auto" diag kind

## pairplot#call:grid_kws.setdefault {lead}
Set up the PairGrid

## pairplot#if:markers is not None {lead}
Add the markers here as PairGrid has figured out how many levels of the
hue variable are needed and we don't want to duplicate that process

## pairplot#if:markers is not None/if:kind == "reg"/if:grid.hue_names is None {lead}
Needed until regplot supports style

## pairplot#assign:diag_kws~2 {lead}
Draw the marginal plots on the diagonal

## pairplot#if:diag_kind is not None {lead}
Maybe plot on the off-diagonals

## pairplot#if:kind == "scatter"/import:.relational/item:scatterplot {trail}
Avoid circular import

## pairplot#if:kind == "scatter"/elif:kind == "reg"/import:.regression/item:regplot {trail}
Avoid circular import

## pairplot#if:kind == "scatter"/elif:kind == "kde"/import:.distributions/item:kdeplot {trail}
Avoid circular import

## pairplot#if:kind == "scatter"/elif:kind == "hist"/import:.distributions/item:histplot {trail}
Avoid circular import

## pairplot#if:hue is not None {lead}
Add a legend

## jointplot#import:.relational {lead}
Avoid circular imports

## jointplot#assign:joint_kws {lead}
Set up empty default kwarg dicts

## jointplot#assign:distplot_keys {lead}
Handle deprecations of distplot-specific kwargs

## jointplot#assign:plot_kinds {lead}
Validate the plot kind

## jointplot#if:hue is not None and kind in ["hex", "reg", "resid"] {lead}
Raise early if using `hue` with a kind that does not support it

## jointplot#if:color is None {lead}
Make a colormap based off the plot color
(Currently used only for kind="hex")

## jointplot#if:kind == "hex" {lead}
Matplotlib's hexbin plot is not na-robust

## jointplot#assign:grid {lead}
Initialize the JointGrid object

## jointplot#if:kind.startswith("scatter") {lead}
Plot the data using the grid

## jointplot#if:kind.startswith("scatter")/elif:kind.startswith("hist")/call:joint_kws.setdefault {lead}
TODO process pair parameters for bins, etc. and pass
to both joint and marginal plots

## jointplot#call:plt.sca {lead}
Make the main axes active in the matplotlib state machine
