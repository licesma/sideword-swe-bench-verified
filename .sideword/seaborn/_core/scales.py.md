---
style: numpy
---

## Pipeline {lead}
TODO Reverting typing to Any as it was proving too complicated to
work out the right way to communicate the types to mypy. Revisit!

## Scale {doc}
Base class for objects that map data values to visual properties.

## Scale.__call__#assign:scalar_data {lead}
TODO sometimes we need to handle scalars (e.g. for Line)
but what is the best way to do that?

## Nominal {doc}

    A categorical scale without relative importance / magnitude.
    

## Nominal#decorator:dataclass {post}
Categorical (convert to strings), un-sortable

## Nominal._setup#assign:stringify {lead}
TODO flexibility over format() which isn't great for numbers / dates

## Nominal._setup.CatScale {lead}
TODO move to Nominal._get_scale?
TODO this needs some more complicated rethinking about how to pass
a unit dictionary down to these methods, along with how much we want
to invest in their API. What is it useful for tick() to do here?
(Ordinal may be different if we draw that contrast).
Any customization we do to allow, e.g., label wrapping will probably
require defining our own Formatter subclass.
We could also potentially implement auto-wrapping in an Axis subclass
(see Axis.draw ... it already is computing the bboxes).
major_locator, minor_locator = new._get_locators(**new._tick_params)
major_formatter = new._get_formatter(major_locator, **new._label_params)

## Nominal._setup.CatScale.name {trail}
To work around mpl<3.4 compat issues

## Nominal._setup.CatScale.set_default_locators_and_formatters#expr:... {post}
axis.set_major_locator(major_locator)
if minor_locator is not None:
    axis.set_minor_locator(minor_locator)
axis.set_major_formatter(major_formatter)

## Nominal._setup#if:axis is None/call:axis.set_view_interval {lead}
TODO Currently just used in non-Coordinate contexts, but should
we use this to (A) set the padding we want for categorial plots
and (B) allow the values parameter for a Coordinate to set xlim/ylim

## Nominal._setup#call:axis.update_units {lead}
TODO array cast necessary to handle float/int mixture, which we need
to solve in a more systematic way probably
(i.e. if we have [1, 2.5], do we want [1.0, 2.5]? Unclear)

## Nominal._setup.convert_units {lead}
TODO define this more centrally

## Nominal._setup.convert_units#assign:keep {lead}
TODO only do this with explicit order?
(But also category dtype?)
TODO isin fails when units_seed mixes numbers and strings (numpy error?)
but np.isin also does not seem any faster? (Maybe not broadcasting in C)
keep = x.isin(units_seed)

## Nominal._setup#assign:new._pipeline {lead}
TODO how to handle color representation consistency?

## Nominal.tick {doc}

        Configure the selection of ticks for the scale's axis or legend.

        .. note::
            This API is under construction and will be enhanced over time.
            At the moment, it is probably not very useful.

        Parameters
        ----------
        locator : :class:`matplotlib.ticker.Locator` subclass
            Pre-configured matplotlib locator; other parameters will not be used.

        Returns
        -------
        Copy of self with new tick configuration.

        

## Nominal.label {doc}

        Configure the selection of labels for the scale's axis or legend.

        .. note::
            This API is under construction and will be enhanced over time.
            At the moment, it is probably not very useful.

        Parameters
        ----------
        formatter : :class:`matplotlib.ticker.Formatter` subclass
            Pre-configured matplotlib formatter; other parameters will not be used.

        Returns
        -------
        scale
            Copy of self with new tick configuration.

        

## Ordinal#expr:... {lead}
Categorical (convert to strings), sortable, can skip ticklabels

## Discrete#expr:... {lead}
Numeric, integral, can skip ticks/ticklabels

## ContinuousBase._setup#if:prop.legend {lead}
TODO How to allow disabling of legend for all uses of property?
Could add a Scale parameter, or perhaps Scale.suppress()?
Are there other useful parameters that would be in Scale.legend()
besides allowing Scale.legend(False)?

## Continuous {doc}

    A numeric scale supporting norms and functional transforms.
    

## Continuous._priority {lead}
TODO Add this to deal with outliers?
outside: Literal["keep", "drop", "clip"] = "keep"

## Continuous.tick {doc}

        Configure the selection of ticks for the scale's axis or legend.

        Parameters
        ----------
        locator : :class:`matplotlib.ticker.Locator` subclass
            Pre-configured matplotlib locator; other parameters will not be used.
        at : sequence of floats
            Place ticks at these specific locations (in data units).
        upto : int
            Choose "nice" locations for ticks, but do not exceed this number.
        count : int
            Choose exactly this number of ticks, bounded by `between` or axis limits.
        every : float
            Choose locations at this interval of separation (in data units).
        between : pair of floats
            Bound upper / lower ticks when using `every` or `count`.
        minor : int
            Number of unlabeled ticks to draw between labeled "major" ticks.

        Returns
        -------
        scale
            Copy of self with new tick configuration.

        

## Continuous.tick#if:locator is not None and not isinstance(locator, Locator) {lead}
Input checks

## Continuous.label {doc}

        Configure the appearance of tick labels for the scale's axis or legend.

        Parameters
        ----------
        formatter : :class:`matplotlib.ticker.Formatter` subclass
            Pre-configured formatter to use; other parameters will be ignored.
        like : str or callable
            Either a format pattern (e.g., `".2f"`), a format string with fields named
            `x` and/or `pos` (e.g., `"${x:.2f}"`), or a callable that consumes a number
            and returns a string.
        base : number
            Use log formatter (with scientific notation) having this value as the base.
        unit : str or (str, str) tuple
            Use  SI prefixes with these units (e.g., with `unit="g"`, a tick value
            of 5000 will appear as `5 kg`). When a tuple, the first element gives the
            separator between the number and unit.

        Returns
        -------
        scale
            Copy of self with new label configuration.

        

## Continuous.label#if:formatter is not None and not isinstance(formatter, Formatter) {lead}
Input checks

## Continuous._get_locators#if:locator is not None/elif:count is not None/if:between is None/assign:major_locator {lead}
This is rarely useful (unless you are setting limits)

## Continuous._get_formatter#if:like is not None/elif:base is not None/assign:formatter {lead}
We could add other log options if necessary

## Temporal {doc}

    A scale for date/time data.
    

## Temporal#decorator:dataclass {post}
TODO date: bool?
For when we only care about the time component, would affect
default formatter and norm conversion. Should also happen in
Property.default_scale. The alternative was having distinct
Calendric / Temporal scales, but that feels a bit fussy, and it
would get in the way of using first-letter shorthands because
Calendric and Continuous would collide. Still, we haven't implemented
those yet, and having a clear distinction betewen date(time) / time
may be more useful.

## Temporal.tick {doc}

        Configure the selection of ticks for the scale's axis or legend.

        .. note::
            This API is under construction and will be enhanced over time.

        Parameters
        ----------
        locator : :class:`matplotlib.ticker.Locator` subclass
            Pre-configured matplotlib locator; other parameters will not be used.
        upto : int
            Choose "nice" locations for ticks, but do not exceed this number.

        Returns
        -------
        scale
            Copy of self with new tick configuration.

        

## Temporal.label {doc}

        Configure the appearance of tick labels for the scale's axis or legend.

        .. note::
            This API is under construction and will be enhanced over time.

        Parameters
        ----------
        formatter : :class:`matplotlib.ticker.Formatter` subclass
            Pre-configured formatter to use; other parameters will be ignored.
        concise : bool
            If True, use :class:`matplotlib.dates.ConciseDateFormatter` to make
            the tick labels as compact as possible.

        Returns
        -------
        scale
            Copy of self with new label configuration.

        

## Temporal._get_formatter#if:concise/assign:formatter {lead}
TODO ideally we would have concise coordinate ticks,
but full semantic ticks. Is that possible?

## PseudoAxis {lead~1}
----------------------------------------------------------------------------------- #

## PseudoAxis {lead~2}
TODO Have this separate from Temporal or have Temporal(date=True) or similar?
class Calendric(Scale):

## PseudoAxis {lead~3}
TODO Needed? Or handle this at layer (in stat or as param, eg binning=)
class Binned(Scale):

## PseudoAxis {lead~4}
TODO any need for color-specific scales?
class Sequential(Continuous):
class Diverging(Continuous):
class Qualitative(Nominal):

## PseudoAxis {lead~5}
----------------------------------------------------------------------------------- #

## PseudoAxis {doc}

    Internal class implementing minimal interface equivalent to matplotlib Axis.

    Coordinate variables are typically scaled by attaching the Axis object from
    the figure where the plot will end up. Matplotlib has no similar concept of
    and axis for the other mappable variables (color, etc.), but to simplify the
    code, this object acts like an Axis and can be used to scale other variables.

    

## PseudoAxis.axis_name {trail}
Matplotlib requirement but not actually used

## PseudoAxis._data_interval {lead}
It appears that this needs to be initialized this way on matplotlib 3.1,
but not later versions. It is unclear whether there are any issues with it.

## PseudoAxis.__init__#call:scale.set_default_locators_and_formatters/arg:self {post}
self.set_default_intervals()  Is this ever needed?

## PseudoAxis.set_data_interval {lead}
TODO do we want to distinguish view/data intervals? e.g. for a legend
we probably want to represent the full range of the data values, but
still norm the colormap. If so, we'll need to track data range separately
from the norm, which we currently don't do.

## PseudoAxis.get_tick_space#return {lead}
TODO how to do this in a configurable / auto way?
Would be cool to have legend density adapt to figure size, etc.

## PseudoAxis.update_units {doc}
Pass units to the internal converter, potentially updating its mapping.

## PseudoAxis.update_units#if:self.converter is not None/if:info.majfmt is not None {post}
This is in matplotlib method; do we need this?
self.set_default_intervals()

## PseudoAxis.convert_units {doc}
Return a numeric representation of the input data.

## PseudoAxis.get_scale#return {lead}
Note that matplotlib actually returns a string here!
(e.g., with a log scale, axis.get_scale() returns "log")
Currently we just hit it with minor ticks where it checks for
scale == "log". I'm not sure how you'd actually use log-scale
minor "ticks" in a legend context, so this is fine....

## _make_identity_transforms {lead}
------------------------------------------------------------------------------------ #
Transform function creation

## _make_symlog_transforms#assign:log, exp {lead~1}
From https://iopscience.iop.org/article/10.1088/0957-0233/24/2/027001

## _make_symlog_transforms#assign:log, exp {lead~2}
Note: currently not using base because we only get
one parameter from the string, and are using c (this is consistent with d3)
