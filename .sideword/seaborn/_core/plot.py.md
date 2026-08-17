---
style: numpy
---

## <module> {doc}
The classes for specifying and compiling a declarative visualization.

## Layer {lead}
---- Definitions for internal specs --------------------------------- #

## Layer.mark {trail}
TODO allow list?

## Layer.stat {trail}
TODO allow list?

## theme_context#decorator:contextmanager {lead}
--- Local helpers ----------------------------------------------------------------

## theme_context {doc}
Temporarily modify specifc matplotlib rcParams.

## theme_context#try {lead}
TODO how to allow this to reflect the color cycle when relevant?

## build_plot_signature {doc}

    Decorator function for giving Plot a useful signature.

    Currently this mostly saves us some duplicated typing, but we would
    like eventually to have a way of registering new semantic properties,
    at which point dynamic signature generation would become more important.

    

## build_plot_signature#if:cls.__doc__ is not None {trail}
support python -OO mode

## Plot#decorator:build_plot_signature {lead}
---- The main interface for declarative plotting -------------------- #

## Plot {doc}

    An interface for declaratively specifying statistical graphics.

    Plots are constructed by initializing this class and adding one or more
    layers, comprising a `Mark` and optional `Stat` or `Move`.  Additionally,
    faceting variables or variable pairings may be defined to divide the space
    into multiple subplots. The mappings from data values to visual properties
    can be parametrized using scales, although the plot will try to infer good
    defaults when scales are not explicitly defined.

    The constructor accepts a data source (a :class:`pandas.DataFrame` or
    dictionary with columnar values) and variable assignments. Variables can be
    passed as keys to the data source or directly as data vectors.  If multiple
    data-containing objects are provided, they will be index-aligned.

    The data source and variables defined in the constructor will be used for
    all layers in the plot, unless overridden or disabled when adding a layer.

    The following variables can be defined in the constructor:
        {known_properties}

    The `data`, `x`, and `y` variables can be passed as positional arguments or
    using keywords. Whether the first positional argument is interpreted as a
    data source or `x` variable depends on its type.

    The methods of this class return a copy of the instance; use chaining to
    build up a plot through multiple calls. Methods can be called in any order.

    Most methods only add information to the plot spec; no actual processing
    happens until the plot is shown or saved. It is also possible to compile
    the plot without rendering it to access the lower-level representation.

    

## Plot._resolve_positionals {doc}
Handle positional arguments, which may contain data / x / y.

## Plot._resolve_positionals#if:isinstance(args[0], (abc.Mapping, pd.DataFrame)) {lead}
TODO need some clearer way to differentiate data / vector here
(There might be an abstract DataFrame class to use here?)

## Plot._resolve_positionals#for:name, var in zip("yx", (y, x))/if:var is not None/assign:variables {lead}
Keep coordinates at the front of the variables dict
Cast type because we know this isn't a DataSource at this point

## Plot._clone {lead}
TODO _repr_svg_?

## Plot._clone {doc}
Generate a new object with the same information as the current spec.

## Plot._clone#assign:new._data {lead}
TODO any way to enforce that data does not get mutated?

## Plot._variables#return {lead}
Coerce to str in return to appease mypy; we know these will only
ever be strings but I don't think we can type a DataFrame that way yet

## Plot.on {doc}

        Provide existing Matplotlib figure or axes for drawing the plot.

        When using this method, you will also need to explicitly call a method that
        triggers compilation, such as :meth:`Plot.show` or :meth:`Plot.save`. If you
        want to postprocess using matplotlib, you'd need to call :meth:`Plot.plot`
        first to compile the plot without rendering it.

        Parameters
        ----------
        target : Axes, SubFigure, or Figure
            Matplotlib object to use. Passing :class:`matplotlib.axes.Axes` will add
            artists without otherwise modifying the figure. Otherwise, subplots will be
            created within the space of the given :class:`matplotlib.figure.Figure` or
            :class:`matplotlib.figure.SubFigure`.

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.on.rst

        

## Plot.on#assign:accepted_types {trail}
Allow tuple of various length

## Plot.on#if:hasattr(mpl.figure, "SubFigure") {trail}
Added in mpl 3.4

## Plot.add {doc}

        Specify a layer of the visualization in terms of mark and data transform(s).

        This is the main method for specifying how the data should be visualized.
        It can be called multiple times with different arguments to define
        a plot with multiple layers.

        Parameters
        ----------
        mark : :class:`Mark`
            The visual representation of the data to use in this layer.
        transforms : :class:`Stat` or :class:`Move`
            Objects representing transforms to be applied before plotting the data.
            Currently, at most one :class:`Stat` can be used, and it
            must be passed first. This constraint will be relaxed in the future.
        orient : "x", "y", "v", or "h"
            The orientation of the mark, which also affects how transforms are computed.
            Typically corresponds to the axis that defines groups for aggregation.
            The "v" (vertical) and "h" (horizontal) options are synonyms for "x" / "y",
            but may be more intuitive with some marks. When not provided, an
            orientation will be inferred from characteristics of the data and scales.
        legend : bool
            Option to suppress the mark/mappings for this layer from the legend.
        data : DataFrame or dict
            Data source to override the global source provided in the constructor.
        variables : data vectors or identifiers
            Additional layer-specific variables, including variables that will be
            passed directly to the transforms without scaling.

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.add.rst

        

## Plot.add#assign:stat {lead}
TODO This API for transforms was a late decision, and previously Plot.add
accepted 0 or 1 Stat instances and 0, 1, or a list of Move instances.
It will take some work to refactor the internals so that Stat and Move are
treated identically, and until then well need to "unpack" the transforms
here and enforce limitations on the order / types.

## Plot.add#call:new._layers.append/arg:{ "mark": mark, "stat": stat, "move": move, "vars": variables, "source": data, "legend": legend, "orient": {"v": "x", "h": "y"}.get(orient, orient), }/key:vars {lead}
TODO it doesn't work to supply scalars to variables, but it should

## Plot.pair {doc}

        Produce subplots by pairing multiple `x` and/or `y` variables.

        Parameters
        ----------
        x, y : sequence(s) of data vectors or identifiers
            Variables that will define the grid of subplots.
        wrap : int
            When using only `x` or `y`, "wrap" subplots across a two-dimensional grid
            with this many columns (when using `x`) or rows (when using `y`).
        cross : bool
            When False, zip the `x` and `y` lists such that the first subplot gets the
            first pair, the second gets the second pair, etc. Otherwise, create a
            two-dimensional grid from the cartesian product of the lists.

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.pair.rst

        

## Plot.pair#returns {post}
TODO Add transpose= arg, which would then draw pair(y=[...]) across rows
This may also be possible by setting `wrap=1`, but is that too unobvious?
TODO PairGrid features not currently implemented: diagonals, corner

## Plot.facet {doc}

        Produce subplots with conditional subsets of the data.

        Parameters
        ----------
        col, row : data vectors or identifiers
            Variables used to define subsets along the columns and/or rows of the grid.
            Can be references to the global data source passed in the constructor.
        order : list of strings, or dict with dimensional keys
            Define the order of the faceting variables.
        wrap : int
            When using only `col` or `row`, wrap subplots across a two-dimensional
            grid with this many subplots on the faceting dimension.

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.facet.rst

        

## Plot.scale {lead}
TODO def twin()?

## Plot.scale {doc}

        Specify mappings from data units to visual properties.

        Keywords correspond to variables defined in the plot, including coordinate
        variables (`x`, `y`) and semantic variables (`color`, `pointsize`, etc.).

        A number of "magic" arguments are accepted, including:
            - The name of a transform (e.g., `"log"`, `"sqrt"`)
            - The name of a palette (e.g., `"viridis"`, `"muted"`)
            - A tuple of values, defining the output range (e.g. `(1, 5)`)
            - A dict, implying a :class:`Nominal` scale (e.g. `{"a": .2, "b": .5}`)
            - A list of values, implying a :class:`Nominal` scale (e.g. `["b", "r"]`)

        For more explicit control, pass a scale spec object such as :class:`Continuous`
        or :class:`Nominal`. Or use `None` to use an "identity" scale, which treats data
        values as literally encoding visual properties.

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.scale.rst

        

## Plot.share {doc}

        Control sharing of axis limits and ticks across subplots.

        Keywords correspond to variables defined in the plot, and values can be
        boolean (to share across all subplots), or one of "row" or "col" (to share
        more selectively across one dimension of a grid).

        Behavior for non-coordinate variables is currently undefined.

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.share.rst

        

## Plot.limit {doc}

        Control the range of visible data.

        Keywords correspond to variables defined in the plot, and values are a
        `(min, max)` tuple (where either can be `None` to leave unset).

        Limits apply only to the axis; data outside the visible range are
        still used for any stat transforms and added to the plot.

        Behavior for non-coordinate variables is currently undefined.

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.limit.rst

        

## Plot.label {doc}

        Control the labels and titles for axes, legends, and subplots.

        Additional keywords correspond to variables defined in the plot.
        Values can be one of the following types:

        - string (used literally; pass "" to clear the default label)
        - function (called on the default label)

        For coordinate variables, the value sets the axis label.
        For semantic variables, the value sets the legend title.
        For faceting variables, `title=` modifies the subplot-specific label,
        while `col=` and/or `row=` add a label for the faceting variable.
        When using a single subplot, `title=` sets its title.

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.label.rst


        

## Plot.layout {doc}

        Control the figure size and layout.

        .. note::

            Default figure sizes and the API for specifying the figure size are subject
            to change in future "experimental" releases of the objects API. The default
            layout engine may also change.

        Parameters
        ----------
        size : (width, height)
            Size of the resulting figure, in inches. Size is inclusive of legend when
            using pyplot, but not otherwise.
        engine : {{"tight", "constrained", None}}
            Name of method for automatically adjusting the layout to remove overlap.
            The default depends on whether :meth:`Plot.on` is used.

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.layout.rst

        

## Plot.layout#returns {post}
TODO add an "auto" mode for figsize that roughly scales with the rcParams
figsize (so that works), but expands to prevent subplots from being squished
Also should we have height=, aspect=, exclusive with figsize? Or working
with figsize when only one is defined?

## Plot.theme {lead}
TODO def legend (ugh)

## Plot.theme {doc}

        Control the default appearance of elements in the plot.

        .. note::

            The API for customizing plot appearance is not yet finalized.
            Currently, the only valid argument is a dict of matplotlib rc parameters.
            (This dict must be passed as a positional argument.)

            It is likely that this method will be enhanced in future releases.

        Matplotlib rc parameters are documented on the following page:
        https://matplotlib.org/stable/tutorials/introductory/customizing.html

        Examples
        --------
        .. include:: ../docstrings/objects.Plot.theme.rst

        

## Plot.theme#assign:nargs {lead}
We can skip this whole block on Python 3.8+ with positional-only syntax

## Plot.save {doc}

        Compile the plot and write it to a buffer or file on disk.

        Parameters
        ----------
        loc : str, path, or buffer
            Location on disk to save the figure, or a buffer to write into.
        kwargs
            Other keyword arguments are passed through to
            :meth:`matplotlib.figure.Figure.savefig`.

        

## Plot.save#with:theme_context(self._theme_with_defaults()) {lead}
TODO expose important keyword arguments in our signature?

## Plot.show {doc}

        Compile the plot and display it by hooking into pyplot.

        Calling this method is not necessary to render a plot in notebook context,
        but it may be in other environments (e.g., in a terminal). After compiling the
        plot, it calls :func:`matplotlib.pyplot.show` (passing any keyword parameters).

        Unlike other :class:`Plot` methods, there is no return value. This should be
        the last method you call when specifying a plot.

        

## Plot.show#param:self {post}
TODO make pyplot configurable at the class level, and when not using,
import IPython.display and call on self to populate cell output?

## Plot.show#call:self.plot(pyplot=True).show {lead}
Keep an eye on whether matplotlib implements "attaching" an existing
figure to pyplot: https://github.com/matplotlib/matplotlib/pull/14024

## Plot.plot {doc}

        Compile the plot spec and return the Plotter object.
        

## Plot._plot#assign:plotter {lead}
TODO if we have _target object, pyplot should be determined by whether it
is hooked into the pyplot state machine (how do we check?)

## Plot._plot#assign:common, layers {lead}
Process the variable assignments and initialize the figure

## Plot._plot#assign:coord_vars {lead}
Process the scale spec for coordinate variables and transform their data

## Plot._plot#call:plotter._compute_stats {lead}
Apply statistical transform(s)

## Plot._plot#call:plotter._setup_scales~2 {lead}
Process scale spec for semantic variables and coordinates computed by stat

## Plot._plot#assign:plotter._data {lead}
TODO Remove these after updating other methods
---- Maybe have debug= param that attaches these when True?

## Plot._plot#for:layer in layers {lead}
Process the data for each layer and add matplotlib artists

## Plot._plot#call:plotter._make_legend {lead}
Add various figure decorations

## Plotter {lead}
---- The plot compilation engine ---------------------------------------------- #

## Plotter {doc}

    Engine for compiling a :class:`Plot` spec into a Matplotlib figure.

    This class is not intended to be instantiated directly by users.

    

## Plotter._data {lead}
TODO decide if we ever want these (Plot.plot(debug=True))?

## Plotter.save {trail}
TODO type args

## Plotter.save#try/except:TypeError/pass {lead}
loc may be a buffer in which case that would not work

## Plotter.show {doc}

        Display the plot by hooking into pyplot.

        This method calls :func:`matplotlib.pyplot.show` with any keyword parameters.

        

## Plotter.show#import:matplotlib.pyplot {lead}
TODO if we did not create the Plotter with pyplot, is it possible to do this?
If not we should clearly raise.

## Plotter._repr_png_ {lead}
TODO API for accessing the underlying matplotlib objects
TODO what else is useful in the public API for this class?

## Plotter._repr_png_#import:PIL {lead~1}
TODO better to do this through a Jupyter hook? e.g.
ipy = IPython.core.formatters.get_ipython()
fmt = ipy.display_formatter.formatters["text/html"]
fmt.for_type(Plot, ...)
Would like to have a svg option too, not sure how to make that flexible

## Plotter._repr_png_#import:PIL {lead~2}
TODO use matplotlib backend directly instead of going through savefig?

## Plotter._repr_png_#import:PIL {lead~3}
TODO perhaps have self.show() flip a switch to disable this, so that
user does not end up with two versions of the figure in the output

## Plotter._repr_png_#import:PIL {lead~4}
TODO use bbox_inches="tight" like the inline backend?
pro: better results,  con: (sometimes) confusing results
Better solution would be to default (with option to change)
to using constrained/tight layout.

## Plotter._repr_png_#import:PIL {lead~5}
TODO need to decide what the right default behavior here is:
- Use dpi=72 to match default InlineBackend figure size?
- Accept a generic "scaling" somewhere and scale DPI from that,
  either with 1x -> 72 or 1x -> 96 and the default scaling be .75?
- Listen to rcParams? InlineBackend behavior makes that so complicated :(
- Do we ever want to *not* use retina mode at this point?

## Plotter._setup_figure#assign:subplot_spec {lead}
--- Parsing the faceting/pairing parameterization to specify figure grid

## Plotter._setup_figure#assign:self._figure {lead}
--- Figure initialization

## Plotter._setup_figure#for:sub in subplots {lead}
--- Figure annotation

## Plotter._setup_figure#for:sub in subplots/for:axis in "xy"/assign:names {lead~1}
~~ Axis labels

## Plotter._setup_figure#for:sub in subplots/for:axis in "xy"/assign:names {lead~2}
TODO Should we make it possible to use only one x/y label for
all rows/columns in a faceted plot? Maybe using sub{axis}label,
although the alignments of the labels from that method leaves
something to be desired (in terms of how it defines 'centered').

## Plotter._setup_figure#for:sub in subplots/for:axis in "xy"/assign:axis_obj {lead~1}
~~ Decoration visibility

## Plotter._setup_figure#for:sub in subplots/for:axis in "xy"/assign:axis_obj {lead~2}
TODO there should be some override (in Plot.layout?) so that
axis / tick labels can be shown on interior shared axes if desired

## Plotter._setup_figure#for:sub in subplots/assign:title_parts {lead}
TODO we want right-side titles for row facets in most cases?
Let's have what we currently call "margin titles" but properly using the
ax.set_title interface (see my gist)

## Plotter._setup_figure#for:sub in subplots/assign:show_title {lead~1}
TODO or has_row and sub["right"] and <right titles>

## Plotter._setup_figure#for:sub in subplots/assign:show_title {lead~2}
TODO and not <right titles>

## Plotter._compute_stats#for:layer in layers/if:pair_vars/assign:data.frame {trail}
TODO to simplify typing

## Plotter._get_subplot_data#if:share_state in [True, "all"]/assign:seed_values {lead}
The all-shared case is easiest, every subplot sees all the data

## Plotter._get_subplot_data#if:share_state in [True, "all"]/else/if:share_state in [False, "none"] {lead}
Otherwise, we need to setup separate scales for different subplots

## Plotter._get_subplot_data#if:share_state in [True, "all"]/else/if:share_state in [False, "none"]/assign:idx {lead}
Fully independent axes are also easy: use each subplot's data

## Plotter._get_subplot_data#if:share_state in [True, "all"]/else/if:share_state in [False, "none"]/elif:share_state in df/assign:use_rows {lead}
Sharing within row/col is more complicated

## Plotter._get_subplot_data#if:share_state in [True, "all"]/else/if:share_state in [False, "none"]/else/assign:idx {lead}
This configuration doesn't make much sense, but it's fine

## Plotter._setup_scales#if:variables is None/assign:variables~1 {lead}
Add variables that have data but not a scale, which happens
because this method can be called multiple time, to handle
variables added during the Stat transform.

## Plotter._setup_scales#for:var in variables/assign:m {lead}
Determine whether this is a coordinate variable
(i.e., x/y, paired x/y, or derivative such as xmax)

## Plotter._setup_scales#for:var in variables/assign:prop_key {lead}
Get keys that handle things like x0, xmax, properly where relevant

## Plotter._setup_scales#for:var in variables/assign:cols {lead}
Concatenate layers, using only the relevant coordinate and faceting vars,
This is unnecessarily wasteful, as layer data will often be redundant.
But figuring out the minimal amount we need is more complicated.

## Plotter._setup_scales#for:var in variables/if:scale_key not in p._variables/assign:scale._priority {lead}
TODO this implies that the variable was added by the stat
It allows downstream orientation inference to work properly.
But it feels rather hacky, so ideally revisit.

## Plotter._setup_scales#for:var in variables/if:axis is None/assign:share_state {lead}
We could think about having a broader concept of (un)shared properties
In general, not something you want to do (different scales in facets)
But could make sense e.g. with paired plots. Build later.

## Plotter._setup_scales#for:var in variables/if:axis is not None and Version(mpl.__version__) < Version("3.4.0") {lead}
Shared categorical axes are broken on matplotlib<3.4.0.
https://github.com/matplotlib/matplotlib/pull/18308
This only affects us when sharing *paired* axes. This is a novel/niche
behavior, so we will raise rather than hack together a workaround.

## Plotter._setup_scales#for:var in variables/if:axis is None or (var != coord and coord in p._variables) {lead}
Everything below here applies only to coordinate variables
We additionally skip it when we're working with a value
that is derived from a coordinate we've already processed.
e.g., the Stat consumed y and added ymin/ymax. In that case,
we've already setup the y scale and ymin/max are in scale space.

## Plotter._setup_scales#for:var in variables/assign:transformed_data {lead}
Set up an empty series to receive the transformed values.
We need this to handle piecemeal transforms of categories -> floats.

## Plotter._setup_scales#for:var in variables/for:layer, new_series in zip(layers, transformed_data) {lead}
Now the transformed data series are complete, set update the layer data

## Plotter._plot_layer#assign:default_grouping_vars/item:"col" {trail}
TODO where best to define?

## Plotter._plot_layer.get_order#if:var not in "xy" and var in scales {lead}
Ignore order for x/y: they have been scaled to numeric indices,
so any original order is no longer valid. Default ordering rules
sorted unique numbers will correctly reconstruct intended order
TODO This is tricky, make sure we add some tests for this

## Plotter._plot_layer#for:subplots, df, scales in self._generate_pairings(data, pair_variables)/if:"width" in mark._mappable_props/else/assign:width {trail}
TODO what default?

## Plotter._plot_layer#for:subplots, df, scales in self._generate_pairings(data, pair_variables)/if:"baseline" in mark._mappable_props/assign:baseline {lead}
TODO what marks should have this?
If we can set baseline with, e.g., Bar(), then the
"other" (e.g. y for x oriented bars) parameterization
is somewhat ambiguous.

## Plotter._plot_layer#for:subplots, df, scales in self._generate_pairings(data, pair_variables)/if:"baseline" in mark._mappable_props/else/assign:baseline {lead}
TODO unlike width, we might not want to add baseline to data
if the mark doesn't use it. Practically, there is a concern about
Mark abstraction like Area / Ribbon

## Plotter._plot_layer#for:view in self._subplots {lead}
TODO is this the right place for this?

## Plotter._unscale_coords#assign:coord_cols {lead}
TODO do we still have numbers in the variable name at this point?

## Plotter._unscale_coords#assign:out_df/arg:df.columns {trail}
So unscaled columns retain their place

## Plotter._unscale_coords#for:view in subplots/for:var, values in axes_df.items()/assign:transform {lead}
TODO see https://github.com/matplotlib/matplotlib/issues/22713

## Plotter._generate_pairings#returns {post}
TODO retype return with subplot_spec or similar

## Plotter._filter_subplot_data#assign:dims {lead}
TODO note redundancies with preceding function ... needs refactoring

## Plotter._setup_split_generator#assign:allow_empty {trail}
TODO will need to recreate previous categorical plots

## Plotter._setup_split_generator.split_generator#for:view in subplots/with:pd.option_context("mode.use_inf_as_null", True)/if:keep_na/assign:present {lead}
The simpler thing to do would be x.dropna().reindex(x.index).
But that doesn't work with the way that the subset iteration
is written below, which assumes data for grouping vars.
Matplotlib (usually?) masks nan data, so this should "work".
Downstream code can also drop these rows, at some speed cost.

## Plotter._setup_split_generator.split_generator#for:view in subplots/for:key in itertools.product(*grouping_keys)/assign:pd_key {lead}
Pandas fails with singleton tuple inputs

## Plotter._setup_split_generator.split_generator#for:view in subplots/for:key in itertools.product(*grouping_keys)/try/except:KeyError/assign:df_subset {lead}
TODO (from initial work on categorical plots refactor)
We are adding this to allow backwards compatability
with the empty artists that old categorical plots would
add (before 0.12), which we may decide to break, in which
case this option could be removed

## Plotter._setup_split_generator.split_generator#for:view in subplots/for:key in itertools.product(*grouping_keys)/yield {lead}
TODO need copy(deep=...) policy (here, above, anywhere else?)

## Plotter._update_legend_contents {doc}
Add legend artists / labels for one layer in the plot.

## Plotter._update_legend_contents#assign:schema~1 {lead}
First pass: Identify the values that will be shown for each variable

## Plotter._update_legend_contents#for:var in legend_vars/if:var_legend is not None/for:(_, part_id), part_vars, _ in schema/if:data.ids[var] == part_id/call:part_vars.append {lead}
Allow multiple plot semantics to represent same data variable

## Plotter._update_legend_contents#assign:contents {lead}
Second pass, generate an artist corresponding to each value

## Plotter._make_legend {doc}
Create the legend artist(s) and add onto the figure.

## Plotter._make_legend#assign:merged_contents {lead}
Combine artists representing same information across layers
Input list has an entry for each distinct variable in each layer
Output dict has an entry for each distinct variable

## Plotter._make_legend#for:key, new_artists, labels in self._legend_contents/if:key in merged_contents {lead}
Key is (name, id); we need the id to resolve variable uniqueness,
but will need the name in the next step to title the legend

## Plotter._make_legend#for:key, new_artists, labels in self._legend_contents/if:key in merged_contents/assign:existing_artists {lead}
Copy so inplace updates don't propagate back to legend_contents

## Plotter._make_legend#for:key, new_artists, labels in self._legend_contents/if:key in merged_contents/for:i, artist in enumerate(existing_artists)/if:isinstance(artist, tuple) {lead}
Matplotlib accepts a tuple of artists and will overlay them

## Plotter._make_legend#assign:loc {lead}
TODO explain

## Plotter._make_legend#for:(name, _), (handles, labels) in merged_contents.items()/if:base_legend/assign:base_legend_box {lead}
Matplotlib has no public API for this so it is a bit of a hack.
Ideally we'd define our own legend class with more flexibility,
but that is a lot of work!

## Plotter._finalize_figure#for:sub in self._subplots/for:axis in "xy"/if:axis_key in p._limits {lead}
Axis limits
