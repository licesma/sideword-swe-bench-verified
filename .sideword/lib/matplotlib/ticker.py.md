---
style: numpy
---

## <module> {doc}

Tick locating and formatting
============================

This module contains classes for configuring tick locating and formatting.
Generic tick locators and formatters are provided, as well as domain specific
custom ones.

Although the locators know nothing about major or minor ticks, they are used
by the Axis class to support major and minor tick locating and formatting.

Tick locating
-------------

The Locator class is the base class for all tick locators. The locators
handle autoscaling of the view limits based on the data limits, and the
choosing of tick locations. A useful semi-automatic tick locator is
`MultipleLocator`. It is initialized with a base, e.g., 10, and it picks
axis limits and ticks that are multiples of that base.

The Locator subclasses defined here are:

======================= =======================================================
`AutoLocator`           `MaxNLocator` with simple defaults. This is the default
                        tick locator for most plotting.
`MaxNLocator`           Finds up to a max number of intervals with ticks at
                        nice locations.
`LinearLocator`         Space ticks evenly from min to max.
`LogLocator`            Space ticks logarithmically from min to max.
`MultipleLocator`       Ticks and range are a multiple of base; either integer
                        or float.
`FixedLocator`          Tick locations are fixed.
`IndexLocator`          Locator for index plots (e.g., where
                        ``x = range(len(y))``).
`NullLocator`           No ticks.
`SymmetricalLogLocator` Locator for use with the symlog norm; works like
                        `LogLocator` for the part outside of the threshold and
                        adds 0 if inside the limits.
`AsinhLocator`          Locator for use with the asinh norm, attempting to
                        space ticks approximately uniformly.
`LogitLocator`          Locator for logit scaling.
`AutoMinorLocator`      Locator for minor ticks when the axis is linear and the
                        major ticks are uniformly spaced. Subdivides the major
                        tick interval into a specified number of minor
                        intervals, defaulting to 4 or 5 depending on the major
                        interval.
======================= =======================================================

There are a number of locators specialized for date locations - see
the :mod:`.dates` module.

You can define your own locator by deriving from Locator. You must
override the ``__call__`` method, which returns a sequence of locations,
and you will probably want to override the autoscale method to set the
view limits from the data limits.

If you want to override the default locator, use one of the above or a custom
locator and pass it to the x- or y-axis instance. The relevant methods are::

  ax.xaxis.set_major_locator(xmajor_locator)
  ax.xaxis.set_minor_locator(xminor_locator)
  ax.yaxis.set_major_locator(ymajor_locator)
  ax.yaxis.set_minor_locator(yminor_locator)

The default minor locator is `NullLocator`, i.e., no minor ticks on by default.

.. note::
    `Locator` instances should not be used with more than one
    `~matplotlib.axis.Axis` or `~matplotlib.axes.Axes`. So instead of::

        locator = MultipleLocator(5)
        ax.xaxis.set_major_locator(locator)
        ax2.xaxis.set_major_locator(locator)

    do the following instead::

        ax.xaxis.set_major_locator(MultipleLocator(5))
        ax2.xaxis.set_major_locator(MultipleLocator(5))

Tick formatting
---------------

Tick formatting is controlled by classes derived from Formatter. The formatter
operates on a single tick value and returns a string to the axis.

========================= =====================================================
`NullFormatter`           No labels on the ticks.
`FixedFormatter`          Set the strings manually for the labels.
`FuncFormatter`           User defined function sets the labels.
`StrMethodFormatter`      Use string `format` method.
`FormatStrFormatter`      Use an old-style sprintf format string.
`ScalarFormatter`         Default formatter for scalars: autopick the format
                          string.
`LogFormatter`            Formatter for log axes.
`LogFormatterExponent`    Format values for log axis using
                          ``exponent = log_base(value)``.
`LogFormatterMathtext`    Format values for log axis using
                          ``exponent = log_base(value)`` using Math text.
`LogFormatterSciNotation` Format values for log axis using scientific notation.
`LogitFormatter`          Probability formatter.
`EngFormatter`            Format labels in engineering notation.
`PercentFormatter`        Format labels as a percentage.
========================= =====================================================

You can derive your own formatter from the Formatter base class by
simply overriding the ``__call__`` method. The formatter class has
access to the axis view and data limits.

To control the major and minor tick label formats, use one of the
following methods::

  ax.xaxis.set_major_formatter(xmajor_formatter)
  ax.xaxis.set_minor_formatter(xminor_formatter)
  ax.yaxis.set_major_formatter(ymajor_formatter)
  ax.yaxis.set_minor_formatter(yminor_formatter)

In addition to a `.Formatter` instance, `~.Axis.set_major_formatter` and
`~.Axis.set_minor_formatter` also accept a ``str`` or function.  ``str`` input
will be internally replaced with an autogenerated `.StrMethodFormatter` with
the input ``str``. For function input, a `.FuncFormatter` with the input
function will be generated and used.

See :doc:`/gallery/ticks/major_minor_demo` for an example of setting major
and minor ticks. See the :mod:`matplotlib.dates` module for more information
and examples of using date locators and formatters.


## _DummyAxis.dataLim {lead}
Once the deprecation elapses, replace dataLim and viewLim by plain
_view_interval and _data_interval private tuples.

## _DummyAxis.get_tick_space#return {lead}
Just use the long-standing default of nbins==9

## Formatter {doc}

    Create a string based on a tick value and location.
    

## Formatter.locs {lead}
some classes want to see all the locs to help format
individual ones

## Formatter.__call__ {doc}

        Return the format for tick value *x* at position pos.
        ``pos=None`` indicates an unspecified location.
        

## Formatter.format_ticks {doc}
Return the tick labels for all the ticks at once.

## Formatter.format_data {doc}

        Return the full string representation of the value with the
        position unspecified.
        

## Formatter.format_data_short {doc}

        Return a short string version of the tick value.

        Defaults to the position-independent long value.
        

## Formatter.set_locs {doc}

        Set the locations of the ticks.

        This method is called before computing the tick labels because some
        formatters need to know all tick locations to do so.
        

## Formatter.fix_minus {doc}

        Some classes may want to replace a hyphen for minus with the proper
        Unicode symbol (U+2212) for typographical correctness.  This is a
        helper method to perform such a replacement when it is enabled via
        :rc:`axes.unicode_minus`.
        

## Formatter._set_locator {doc}
Subclasses may want to override this to set a locator.

## NullFormatter {doc}
Always return the empty string.

## NullFormatter.__call__#return {lead}
docstring inherited

## FixedFormatter {doc}

    Return fixed strings for tick labels based only on position, not value.

    .. note::
        `.FixedFormatter` should only be used together with `.FixedLocator`.
        Otherwise, the labels may end up in unexpected positions.
    

## FixedFormatter.__init__ {doc}
Set the sequence *seq* of strings that will be used for labels.

## FixedFormatter.__call__ {doc}

        Return the label that matches the position, regardless of the value.

        For positions ``pos < len(seq)``, return ``seq[i]`` regardless of
        *x*. Otherwise return empty string. ``seq`` is the sequence of
        strings that this object was initialized with.
        

## FuncFormatter {doc}

    Use a user-defined function for formatting.

    The function should take in two inputs (a tick value ``x`` and a
    position ``pos``), and return a string containing the corresponding
    tick label.
    

## FuncFormatter.__call__ {doc}

        Return the value of the user defined function.

        *x* and *pos* are passed through as-is.
        

## FormatStrFormatter {doc}

    Use an old-style ('%' operator) format string to format the tick.

    The format string should have a single variable format (%) in it.
    It will be applied to the value (not the position) of the tick.

    Negative numeric values will use a dash, not a Unicode minus; use mathtext
    to get a Unicode minus by wrapping the format specifier with $ (e.g.
    "$%g$").
    

## FormatStrFormatter.__call__ {doc}

        Return the formatted label string.

        Only the value *x* is formatted. The position is ignored.
        

## StrMethodFormatter {doc}

    Use a new-style format string (as used by `str.format`) to format the tick.

    The field used for the tick value must be labeled *x* and the field used
    for the tick position must be labeled *pos*.
    

## StrMethodFormatter.__call__ {doc}

        Return the formatted label string.

        *x* and *pos* are passed to `str.format` as keyword arguments
        with those exact names.
        

## ScalarFormatter {doc}

    Format tick values as a number.

    Parameters
    ----------
    useOffset : bool or float, default: :rc:`axes.formatter.useoffset`
        Whether to use offset notation. See `.set_useOffset`.
    useMathText : bool, default: :rc:`axes.formatter.use_mathtext`
        Whether to use fancy math formatting. See `.set_useMathText`.
    useLocale : bool, default: :rc:`axes.formatter.use_locale`.
        Whether to use locale settings for decimal sign and positive sign.
        See `.set_useLocale`.

    Notes
    -----
    In addition to the parameters above, the formatting of scientific vs.
    floating point representation can be configured via `.set_scientific`
    and `.set_powerlimits`).

    **Offset notation and scientific notation**

    Offset notation and scientific notation look quite similar at first sight.
    Both split some information from the formatted tick values and display it
    at the end of the axis.

    - The scientific notation splits up the order of magnitude, i.e. a
      multiplicative scaling factor, e.g. ``1e6``.

    - The offset notation separates an additive constant, e.g. ``+1e6``. The
      offset notation label is always prefixed with a ``+`` or ``-`` sign
      and is thus distinguishable from the order of magnitude label.

    The following plot with x limits ``1_000_000`` to ``1_000_010`` illustrates
    the different formatting. Note the labels at the right edge of the x axis.

    .. plot::

        lim = (1_000_000, 1_000_010)

        fig, (ax1, ax2, ax3) = plt.subplots(3, 1, gridspec_kw={'hspace': 2})
        ax1.set(title='offset_notation', xlim=lim)
        ax2.set(title='scientific notation', xlim=lim)
        ax2.xaxis.get_major_formatter().set_useOffset(False)
        ax3.set(title='floating point notation', xlim=lim)
        ax3.xaxis.get_major_formatter().set_useOffset(False)
        ax3.xaxis.get_major_formatter().set_scientific(False)

    

## ScalarFormatter.get_useOffset {doc}

        Return whether automatic mode for offset notation is active.

        This returns True if ``set_useOffset(True)``; it returns False if an
        explicit offset was set, e.g. ``set_useOffset(1000)``.

        See Also
        --------
        ScalarFormatter.set_useOffset
        

## ScalarFormatter.set_useOffset {doc}

        Set whether to use offset notation.

        When formatting a set numbers whose value is large compared to their
        range, the formatter can separate an additive constant. This can
        shorten the formatted numbers so that they are less likely to overlap
        when drawn on an axis.

        Parameters
        ----------
        val : bool or float
            - If False, do not use offset notation.
            - If True (=automatic mode), use offset notation if it can make
              the residual numbers significantly shorter. The exact behavior
              is controlled by :rc:`axes.formatter.offset_threshold`.
            - If a number, force an offset of the given value.

        Examples
        --------
        With active offset notation, the values

        ``100_000, 100_002, 100_004, 100_006, 100_008``

        will be formatted as ``0, 2, 4, 6, 8`` plus an offset ``+1e5``, which
        is written to the edge of the axis.
        

## ScalarFormatter.get_useLocale {doc}

        Return whether locale settings are used for formatting.

        See Also
        --------
        ScalarFormatter.set_useLocale
        

## ScalarFormatter.set_useLocale {doc}

        Set whether to use locale settings for decimal sign and positive sign.

        Parameters
        ----------
        val : bool or None
            *None* resets to :rc:`axes.formatter.use_locale`.
        

## ScalarFormatter._format_maybe_minus_and_locale {doc}

        Format *arg* with *fmt*, applying Unicode minus and locale if desired.
        

## ScalarFormatter.get_useMathText {doc}

        Return whether to use fancy math formatting.

        See Also
        --------
        ScalarFormatter.set_useMathText
        

## ScalarFormatter.set_useMathText {doc}

        Set whether to use fancy math formatting.

        If active, scientific notation is formatted as :math:`1.2 \times 10^3`.

        Parameters
        ----------
        val : bool or None
            *None* resets to :rc:`axes.formatter.use_mathtext`.
        

## ScalarFormatter.__call__ {doc}

        Return the format for tick value *x* at position *pos*.
        

## ScalarFormatter.set_scientific {doc}

        Turn scientific notation on or off.

        See Also
        --------
        ScalarFormatter.set_powerlimits
        

## ScalarFormatter.set_powerlimits {doc}

        Set size thresholds for scientific notation.

        Parameters
        ----------
        lims : (int, int)
            A tuple *(min_exp, max_exp)* containing the powers of 10 that
            determine the switchover threshold. For a number representable as
            :math:`a \times 10^\mathrm{exp}` with :math:`1 <= |a| < 10`,
            scientific notation will be used if ``exp <= min_exp`` or
            ``exp >= max_exp``.

            The default limits are controlled by :rc:`axes.formatter.limits`.

            In particular numbers with *exp* equal to the thresholds are
            written in scientific notation.

            Typically, *min_exp* will be negative and *max_exp* will be
            positive.

            For example, ``formatter.set_powerlimits((-3, 4))`` will provide
            the following formatting:
            :math:`1 \times 10^{-3}, 9.9 \times 10^{-3}, 0.01,`
            :math:`9999, 1 \times 10^4`.

        See Also
        --------
        ScalarFormatter.set_scientific
        

## ScalarFormatter.format_data_short#if:value is np.ma.masked {lead}
docstring inherited

## ScalarFormatter.format_data_short#if:isinstance(value, Integral)/else/if:getattr(self.axis, "__name__", "") in ["xaxis", "yaxis"]/if:self.axis.__name__ == "xaxis"/else {trail}
yaxis:

## ScalarFormatter.format_data_short#if:isinstance(value, Integral)/else/if:getattr(self.axis, "__name__", "") in ["xaxis", "yaxis"]/else/assign:a, b {lead}
Rough approximation: no more than 1e4 divisions.

## ScalarFormatter.format_data#assign:e {lead}
docstring inherited

## ScalarFormatter.format_data#if:e == 0/elif:self._useMathText or self._usetex/return {lead}
reformat 1x10^y as 10^y

## ScalarFormatter.get_offset {doc}

        Return scientific notation, plus offset.
        

## ScalarFormatter.locs {lead}
docstring inherited

## ScalarFormatter._compute_offset#assign:vmin, vmax {lead}
Restrict to visible ticks.

## ScalarFormatter._compute_offset#if:lmin == lmax or lmin <= 0 <= lmax {lead}
Only use offset if there are at least two ticks and every tick has
the same sign.

## ScalarFormatter._compute_offset#assign:abs_min, abs_max {lead}
min, max comparing absolute values (we want division to round towards
zero so we work on absolute values).

## ScalarFormatter._compute_offset#assign:oom_max {lead}
What is the smallest power of ten such that abs_min and abs_max are
equal up to that precision?
Note: Internally using oom instead of 10 ** oom avoids some numerical
accuracy issues.

## ScalarFormatter._compute_offset#if:(abs_max - abs_min) / 10 ** oom <= 1e-2/assign:oom {lead}
Handle the case of straddling a multiple of a large power of ten
(relative to the span).
What is the smallest power of ten such that abs_min and abs_max
are no more than 1 apart at that precision?

## ScalarFormatter._compute_offset#assign:n {lead}
Only use offset if it saves at least _offset_threshold digits.

## ScalarFormatter._set_order_of_magnitude#if:not self._scientific {lead}
if scientific notation is to be used, find the appropriate exponent
if using a numerical offset, find the exponent after applying the
offset. When lower power limit = upper <> 0, use provided exponent.

## ScalarFormatter._set_order_of_magnitude#if:self._powerlimits[0] == self._powerlimits[1] != 0/assign:self.orderOfMagnitude {lead}
fixed scaling when lower power limit = upper <> 0.

## ScalarFormatter._set_order_of_magnitude#assign:vmin, vmax {lead}
restrict to visible ticks

## ScalarFormatter._set_format#if:len(self.locs) < 2~1 {lead}
set the format string to format all the ticklabels

## ScalarFormatter._set_format#if:len(self.locs) < 2~1/assign:_locs {lead}
Temporarily augment the locations with the axis end points.

## ScalarFormatter._set_format#if:loc_range == 0~1 {lead}
Curvilinear coordinates can yield two identical points.

## ScalarFormatter._set_format#if:loc_range == 0~2 {lead}
Both points might be zero.

## ScalarFormatter._set_format#if:len(self.locs) < 2~2/assign:locs {lead}
We needed the end points only for the loc_range calculation.

## ScalarFormatter._set_format#assign:sigfigs~1 {lead}
first estimate:

## ScalarFormatter._set_format#assign:thresh {lead}
refined estimate:

## LogFormatter {doc}

    Base class for formatting ticks on a log or symlog scale.

    It may be instantiated directly, or subclassed.

    Parameters
    ----------
    base : float, default: 10.
        Base of the logarithm used in all calculations.

    labelOnlyBase : bool, default: False
        If True, label ticks only at integer powers of base.
        This is normally True for major ticks and False for
        minor ticks.

    minor_thresholds : (subset, all), default: (1, 0.4)
        If labelOnlyBase is False, these two numbers control
        the labeling of ticks that are not at integer powers of
        base; normally these are the minor ticks. The controlling
        parameter is the log of the axis data range.  In the typical
        case where base is 10 it is the number of decades spanned
        by the axis, so we can call it 'numdec'. If ``numdec <= all``,
        all minor ticks will be labeled.  If ``all < numdec <= subset``,
        then only a subset of minor ticks will be labeled, so as to
        avoid crowding. If ``numdec > subset`` then no minor ticks will
        be labeled.

    linthresh : None or float, default: None
        If a symmetric log scale is in use, its ``linthresh``
        parameter must be supplied here.

    Notes
    -----
    The `set_locs` method must be called to enable the subsetting
    logic controlled by the ``minor_thresholds`` parameter.

    In some cases such as the colorbar, there is no distinction between
    major and minor ticks; the tick locations might be set manually,
    or by a locator that puts ticks at integer powers of base and
    at intermediate locations.  For this situation, disable the
    minor_thresholds logic by using ``minor_thresholds=(np.inf, np.inf)``,
    so that all ticks will be labeled.

    To disable labeling of minor ticks when 'labelOnlyBase' is False,
    use ``minor_thresholds=(0, 0)``.  This is the default for the
    "classic" style.

    Examples
    --------
    To label a subset of minor ticks when the view limits span up
    to 2 decades, and all of the ticks when zoomed in to 0.5 decades
    or less, use ``minor_thresholds=(2, 0.5)``.

    To label all minor ticks when the view limits span up to 1.5
    decades, use ``minor_thresholds=(1.5, 1.5)``.
    

## LogFormatter.base {doc}

        Change the *base* for labeling.

        .. warning::
           Should always match the base used for :class:`LogLocator`
        

## LogFormatter.set_base {doc}

        Change the *base* for labeling.

        .. warning::
           Should always match the base used for :class:`LogLocator`
        

## LogFormatter.label_minor {doc}

        Switch minor tick labeling on or off.

        Parameters
        ----------
        labelOnlyBase : bool
            If True, label ticks only at integer powers of base.
        

## LogFormatter.set_label_minor {doc}

        Switch minor tick labeling on or off.

        Parameters
        ----------
        labelOnlyBase : bool
            If True, label ticks only at integer powers of base.
        

## LogFormatter.set_locs {doc}

        Use axis view limits to control which ticks are labeled.

        The *locs* parameter is ignored in the present algorithm.
        

## LogFormatter.set_locs#assign:linthresh {lead}
Handle symlog case:

## LogFormatter.set_locs#if:linthresh is None and vmin <= 0/assign:self._sublabels {lead}
It's probably a colorbar with
a format kwarg setting a LogFormatter in the manner
that worked with 1.5.x, but that doesn't work now.

## LogFormatter.set_locs#if:linthresh is None and vmin <= 0/assign:self._sublabels/item:1 {trail}
label powers of base

## LogFormatter.set_locs#if:linthresh is not None {trail}
symlog

## LogFormatter.set_locs#if:linthresh is not None/assign:numdec {lead}
Only compute the number of decades in the logarithmic part of the
axis

## LogFormatter.set_locs#if:numdec > self.minor_thresholds[0]/assign:self._sublabels {lead}
Label only bases

## LogFormatter.set_locs#if:numdec > self.minor_thresholds[0]/elif:numdec > self.minor_thresholds[1]/assign:c {lead}
Add labels between bases at log-spaced coefficients;
include base powers in case the locations include
"major" and "minor" points, as in colorbar.

## LogFormatter.set_locs#if:numdec > self.minor_thresholds[0]/elif:numdec > self.minor_thresholds[1]/assign:self._sublabels/arg:np.round(c)/arg:c {post}
For base 10, this yields (1, 2, 3, 4, 6, 10).

## LogFormatter.set_locs#if:numdec > self.minor_thresholds[0]/else/assign:self._sublabels {lead}
Label all integer multiples of base**n.

## LogFormatter.__call__#if:x == 0.0 {lead}
docstring inherited

## LogFormatter.__call__#if:x == 0.0 {trail}
Symlog

## LogFormatter.__call__#assign:fx {lead}
only label the decades

## LogFormatter.format_data_short#return {lead}
docstring inherited

## LogFormatter._pprint_val#if:abs(x) < 1e4 and x == int(x) {lead}
If the number is not too big and it's an int, format it as an int.

## LogFormatterExponent {doc}

    Format values for log axis using ``exponent = log_base(value)``.
    

## LogFormatterMathtext {doc}

    Format values for log axis using ``exponent = log_base(value)``.
    

## LogFormatterMathtext._non_decade_format {doc}
Return string for non-decade locations.

## LogFormatterMathtext.__call__#assign:usetex {lead}
docstring inherited

## LogFormatterMathtext.__call__#if:x == 0 {trail}
Symlog

## LogFormatterMathtext.__call__#assign:fx {lead}
only label the decades

## LogFormatterMathtext.__call__#if:b % 1 == 0.0 {lead}
use string formatting of the base if it is not an integer

## LogFormatterSciNotation {doc}

    Format values following scientific notation in a logarithmic axis.
    

## LogFormatterSciNotation._non_decade_format {doc}
Return string for non-decade locations.

## LogitFormatter {doc}

    Probability formatter (using Math text).
    

## LogitFormatter.__init__ {doc}

        Parameters
        ----------
        use_overline : bool, default: False
            If x > 1/2, with x = 1-v, indicate if x should be displayed as
            $\overline{v}$. The default is to display $1-v$.

        one_half : str, default: r"\frac{1}{2}"
            The string used to represent 1/2.

        minor : bool, default: False
            Indicate if the formatter is formatting minor ticks or not.
            Basically minor ticks are not labelled, except when only few ticks
            are provided, ticks with most space with neighbor ticks are
            labelled. See other parameters to change the default behavior.

        minor_threshold : int, default: 25
            Maximum number of locs for labelling some minor ticks. This
            parameter have no effect if minor is False.

        minor_number : int, default: 6
            Number of ticks which are labelled when the number of ticks is
            below the threshold.
        

## LogitFormatter.use_overline {doc}

        Switch display mode with overline for labelling p>1/2.

        Parameters
        ----------
        use_overline : bool, default: False
            If x > 1/2, with x = 1-v, indicate if x should be displayed as
            $\overline{v}$. The default is to display $1-v$.
        

## LogitFormatter.set_one_half {doc}

        Set the way one half is displayed.

        one_half : str, default: r"\frac{1}{2}"
            The string used to represent 1/2.
        

## LogitFormatter.set_minor_threshold {doc}

        Set the threshold for labelling minors ticks.

        Parameters
        ----------
        minor_threshold : int
            Maximum number of locations for labelling some minor ticks. This
            parameter have no effect if minor is False.
        

## LogitFormatter.set_minor_number {doc}

        Set the number of minor ticks to label when some minor ticks are
        labelled.

        Parameters
        ----------
        minor_number : int
            Number of ticks which are labelled when the number of ticks is
            below the threshold.
        

## LogitFormatter.set_locs#if:all( _is_decade(x, rtol=1e-7) or _is_decade(1 - x, rtol=1e-7) or (_is_close_to_int(2 * x) and int(np.round(2 * x)) == 1) for x in locs )/return {lead}
minor ticks are subsample from ideal, so no label

## LogitFormatter.set_locs#if:len(locs) < self._minor_threshold/if:len(locs) < self._minor_number/else/assign:diff {lead}
we do not have a lot of minor ticks, so only few decades are
displayed, then we choose some (spaced) minor ticks to label.
Only minor ticks are known, we assume it is sufficient to
choice which ticks are displayed.
For each ticks we compute the distance between the ticks and
the previous, and between the ticks and the next one. Ticks
with smallest minimum are chosen. As tiebreak, the ticks
with smallest sum is chosen.

## LogitFormatter.format_data_short#if:value < 0.1 {lead}
docstring inherited
Thresholds chosen to use scientific notation iff exponent <= -2.

## EngFormatter {doc}

    Format axis values using engineering prefixes to represent powers
    of 1000, plus a specified unit, e.g., 10 MHz instead of 1e7.
    

## EngFormatter.ENG_PREFIXES {lead}
The SI engineering prefixes

## EngFormatter.__init__ {doc}

        Parameters
        ----------
        unit : str, default: ""
            Unit symbol to use, suitable for use with single-letter
            representations of powers of 1000. For example, 'Hz' or 'm'.

        places : int, default: None
            Precision with which to display the number, specified in
            digits after the decimal point (there will be between one
            and three digits before the decimal point). If it is None,
            the formatting falls back to the floating point format '%g',
            which displays up to 6 *significant* digits, i.e. the equivalent
            value for *places* varies between 0 and 5 (inclusive).

        sep : str, default: " "
            Separator used between the value and the prefix/unit. For
            example, one get '3.14 mV' if ``sep`` is " " (default) and
            '3.14mV' if ``sep`` is "". Besides the default behavior, some
            other useful options may be:

            * ``sep=""`` to append directly the prefix/unit to the value;
            * ``sep="\N{THIN SPACE}"`` (``U+2009``);
            * ``sep="\N{NARROW NO-BREAK SPACE}"`` (``U+202F``);
            * ``sep="\N{NO-BREAK SPACE}"`` (``U+00A0``).

        usetex : bool, default: :rc:`text.usetex`
            To enable/disable the use of TeX's math mode for rendering the
            numbers in the formatter.

        useMathText : bool, default: :rc:`axes.formatter.use_mathtext`
            To enable/disable the use mathtext for rendering the numbers in
            the formatter.
        

## EngFormatter.__call__#if:self.sep and s.endswith(self.sep) {lead}
Remove the trailing separator when there is neither prefix nor unit

## EngFormatter.format_eng#if:num != 0/else/assign:num {lead}
Force num to zero, to avoid inconsistencies like
format_eng(-0) = "0" and format_eng(0.0) = "0"
but format_eng(-0.0) = "-0.0"

## EngFormatter.format_eng#if:abs(float(format(mant, fmt))) >= 1000 and pow10 < max(self.ENG_PREFIXES) {lead}
Taking care of the cases like 999.9..., which may be rounded to 1000
instead of 1 k.  Beware of the corner case of values that are beyond
the range of SI prefixes (i.e. > 'Y').

## PercentFormatter {doc}

    Format numbers as a percentage.

    Parameters
    ----------
    xmax : float
        Determines how the number is converted into a percentage.
        *xmax* is the data value that corresponds to 100%.
        Percentages are computed as ``x / xmax * 100``. So if the data is
        already scaled to be percentages, *xmax* will be 100. Another common
        situation is where *xmax* is 1.0.

    decimals : None or int
        The number of decimal places to place after the point.
        If *None* (the default), the number will be computed automatically.

    symbol : str or None
        A string that will be appended to the label. It may be
        *None* or empty to indicate that no symbol should be used. LaTeX
        special characters are escaped in *symbol* whenever latex mode is
        enabled, unless *is_latex* is *True*.

    is_latex : bool
        If *False*, reserved LaTeX characters in *symbol* will be escaped.
    

## PercentFormatter.__call__ {doc}
Format the tick as a percentage with the appropriate scaling.

## PercentFormatter.format_pct {doc}

        Format the number as a percentage number with the correct
        number of decimals and adds the percent symbol, if any.

        If ``self.decimals`` is `None`, the number of digits after the
        decimal point is set based on the *display_range* of the axis
        as follows:

        ============= ======== =======================
        display_range decimals sample
        ============= ======== =======================
        >50           0        ``x = 34.5`` => 35%
        >5            1        ``x = 34.5`` => 34.5%
        >0.5          2        ``x = 34.5`` => 34.50%
        ...           ...      ...
        ============= ======== =======================

        This method will not be very good for tiny axis ranges or
        extremely large ones. It assumes that the values on the chart
        are percentages displayed on a reasonable scale.
        

## PercentFormatter.format_pct#if:self.decimals is None/assign:scaled_range {lead}
conversion works because display_range is a difference

## PercentFormatter.format_pct#if:self.decimals is None/if:scaled_range <= 0/else/assign:decimals {lead}
Luckily Python's built-in ceil rounds to +inf, not away from
zero. This is very important since the equation for decimals
starts out as `scaled_range > 0.5 * 10**(2 - decimals)`
and ends up with `decimals > 2 - log10(2 * scaled_range)`.

## PercentFormatter.symbol~1 {doc}

        The configured percent symbol as a string.

        If LaTeX is enabled via :rc:`text.usetex`, the special characters
        ``{'#', '$', '%', '&', '~', '_', '^', '\', '{', '}'}`` are
        automatically escaped in the string.
        

## PercentFormatter.symbol~1#if:not symbol/elif:mpl.rcParams['text.usetex'] and not self._is_latex/for:spec in r'\#$%&~_^{}' {lead}
Source: http://www.personal.ceu.hu/tex/specchar.htm
Backslash must be first for this to work correctly since
it keeps getting added in

## Locator {doc}

    Determine the tick locations;

    Note that the same locator should not be used across multiple
    `~matplotlib.axis.Axis` because the locator stores references to the Axis
    data and view limits.
    

## Locator.MAXTICKS {lead}
Some automatic tick locators can generate so many ticks they
kill the machine when you try and render them.
This parameter is set to cause locators to raise an error if too
many ticks are generated.

## Locator.set_params {doc}

        Do nothing, and raise a warning. Any locator class not supporting the
        set_params() function will call this.
        

## Locator.__call__ {doc}
Return the locations of the ticks.

## Locator.__call__#raise:NotImplementedError {lead}
note: some locators return data limits, other return view limits,
hence there is no *one* interface to call self.tick_values.

## Locator.raise_if_exceeds {doc}

        Log at WARNING level if *locs* is longer than `Locator.MAXTICKS`.

        This is intended to be called immediately before returning *locs* from
        ``__call__`` to inform users in case their Locator returns a huge
        number of ticks, causing Matplotlib to run out of memory.

        The "strange" name of this method dates back to when it would raise an
        exception instead of emitting a log.
        

## Locator.nonsingular {doc}

        Adjust a range as needed to avoid singularities.

        This method gets called during autoscaling, with ``(v0, v1)`` set to
        the data limits on the axes if the axes contains any data, or
        ``(-inf, +inf)`` if not.

        - If ``v0 == v1`` (possibly up to some floating point slop), this
          method returns an expanded interval around this value.
        - If ``(v0, v1) == (-inf, +inf)``, this method returns appropriate
          default view limits.
        - Otherwise, ``(v0, v1)`` is returned without modification.
        

## Locator.view_limits {doc}

        Select a scale for the range from vmin to vmax.

        Subclasses should override this method to change locator behaviour.
        

## IndexLocator {doc}

    Place a tick on every multiple of some base number of points
    plotted, e.g., on every 5th point.  It is assumed that you are doing
    index plotting; i.e., the axis is 0, len(data).  This is mainly
    useful for x ticks.
    

## IndexLocator.__init__ {doc}
Place ticks every *base* data point, starting at *offset*.

## IndexLocator.set_params {doc}
Set parameters within this locator

## IndexLocator.__call__ {doc}
Return the locations of the ticks

## FixedLocator {doc}

    Tick locations are fixed at *locs*.  If *nbins* is not None,
    the *locs* array of possible positions will be subsampled to
    keep the number of ticks <= *nbins* +1.
    The subsampling will be done to include the smallest
    absolute value; for example, if zero is included in the
    array of possibilities, then it is guaranteed to be one of
    the chosen ticks.
    

## FixedLocator.set_params {doc}
Set parameters within this locator.

## FixedLocator.tick_values {doc}

        Return the locations of the ticks.

        .. note::

            Because the values are fixed, vmin and vmax are not used in this
            method.

        

## NullLocator {doc}

    No ticks
    

## NullLocator.tick_values {doc}

        Return the locations of the ticks.

        .. note::

            Because the values are Null, vmin and vmax are not used in this
            method.
        

## LinearLocator {doc}

    Determine the tick locations

    The first time this function is called it will try to set the
    number of ticks to make a nice tick partitioning.  Thereafter, the
    number of ticks will be fixed so that interactive navigation will
    be nice

    

## LinearLocator.__init__ {doc}

        Parameters
        ----------
        numticks : int or None, default None
            Number of ticks. If None, *numticks* = 11.
        presets : dict or None, default: None
            Dictionary mapping ``(vmin, vmax)`` to an array of locations.
            Overrides *numticks* if there is an entry for the current
            ``(vmin, vmax)``.
        

## LinearLocator.numticks~1#return {lead}
Old hard-coded default.

## LinearLocator.set_params {doc}
Set parameters within this locator.

## LinearLocator.__call__ {doc}
Return the locations of the ticks.

## LinearLocator.view_limits {doc}
Try to choose the view limits intelligently.

## MultipleLocator {doc}

    Set a tick on each integer multiple of the *base* within the view
    interval.
    

## MultipleLocator.set_params {doc}
Set parameters within this locator.

## MultipleLocator.__call__ {doc}
Return the locations of the ticks.

## MultipleLocator.view_limits {doc}

        Set the view limits to the nearest multiples of *base* that
        contain the data.
        

## scale_range#assign:dv/arg:vmax - vmin {trail}
> 0 as nonsingular is called before.

## _Edge_integer {doc}

    Helper for `.MaxNLocator`, `.MultipleLocator`, etc.

    Take floating-point precision limitations into account when calculating
    tick locations as integer multiples of a step.
    

## _Edge_integer.__init__ {doc}

        Parameters
        ----------
        step : float > 0
            Interval between ticks.
        offset : float
            Offset subtracted from the data limits prior to calculating tick
            locations.
        

## _Edge_integer.closeto#if:self._offset > 0 {lead}
Allow more slop when the offset is large compared to the step.

## _Edge_integer.le {doc}
Return the largest n: n*step <= x.

## _Edge_integer.ge {doc}
Return the smallest n: n*step >= x.

## MaxNLocator {doc}

    Find nice tick locations with no more than *nbins* + 1 being within the
    view limits. Locations beyond the limits are added to support autoscaling.
    

## MaxNLocator.__init__ {doc}

        Parameters
        ----------
        nbins : int or 'auto', default: 10
            Maximum number of intervals; one less than max number of
            ticks.  If the string 'auto', the number of bins will be
            automatically determined based on the length of the axis.

        steps : array-like, optional
            Sequence of acceptable tick multiples, starting with 1 and
            ending with 10. For example, if ``steps=[1, 2, 4, 5, 10]``,
            ``20, 40, 60`` or ``0.4, 0.6, 0.8`` would be possible
            sets of ticks because they are multiples of 2.
            ``30, 60, 90`` would not be generated because 3 does not
            appear in this example list of steps.

        integer : bool, default: False
            If True, ticks will take only integer values, provided at least
            *min_n_ticks* integers are found within the view limits.

        symmetric : bool, default: False
            If True, autoscaling will result in a range symmetric about zero.

        prune : {'lower', 'upper', 'both', None}, default: None
            Remove edge ticks -- useful for stacked or ganged plots where
            the upper tick of one axes overlaps with the lower tick of the
            axes above it, primarily when :rc:`axes.autolimit_mode` is
            ``'round_numbers'``.  If ``prune=='lower'``, the smallest tick will
            be removed.  If ``prune == 'upper'``, the largest tick will be
            removed.  If ``prune == 'both'``, the largest and smallest ticks
            will be removed.  If *prune* is *None*, no ticks will be removed.

        min_n_ticks : int, default: 2
            Relax *nbins* and *integer* constraints if necessary to obtain
            this minimum number of ticks.
        

## MaxNLocator._staircase#return {lead}
Make an extended staircase within which the needed step will be
found.  This is probably much larger than necessary.

## MaxNLocator.set_params {doc}

        Set parameters for this locator.

        Parameters
        ----------
        nbins : int or 'auto', optional
            see `.MaxNLocator`
        steps : array-like, optional
            see `.MaxNLocator`
        integer : bool, optional
            see `.MaxNLocator`
        symmetric : bool, optional
            see `.MaxNLocator`
        prune : {'lower', 'upper', 'both', None}, optional
            see `.MaxNLocator`
        min_n_ticks : int, optional
            see `.MaxNLocator`
        

## MaxNLocator._raw_ticks {doc}

        Generate a list of tick locations including the range *vmin* to
        *vmax*.  In some applications, one or both of the end locations
        will not be needed, in which case they are trimmed off
        elsewhere.
        

## MaxNLocator._raw_ticks#if:self._integer/assign:igood {lead}
For steps > 1, keep only integer values.

## MaxNLocator._raw_ticks#if:mpl.rcParams['axes.autolimit_mode'] == 'round_numbers'/assign:floored_vmins {lead}
Classic round_numbers mode may require a larger step.
Get first multiple of steps that are <= _vmin

## MaxNLocator._raw_ticks#assign:istep {lead}
Find index of smallest large step

## MaxNLocator._raw_ticks#for:step in steps[:istep+1][::-1] {lead}
Start at smallest of the steps greater than the raw step, and check
if it provides enough ticks. If not, work backwards through
smaller steps until one is found that provides enough ticks.

## MaxNLocator._raw_ticks#for:step in steps[:istep+1][::-1]/assign:edge {lead}
Find tick locations spanning the vmin-vmax range, taking into
account degradation of precision when there is a large offset.
The edge ticks beyond vmin and/or vmax are needed for the
"round_numbers" autolimit mode.

## MaxNLocator._raw_ticks#for:step in steps[:istep+1][::-1]/assign:nticks {lead}
Count only the ticks that will be displayed.

## _is_decade {doc}
Return True if *x* is an integer power of *base*.

## _decade_less_equal {doc}

    Return the largest integer power of *base* that's less or equal to *x*.

    If *x* is negative, the exponent will be *greater*.
    

## _decade_greater_equal {doc}

    Return the smallest integer power of *base* that's greater or equal to *x*.

    If *x* is negative, the exponent will be *smaller*.
    

## _decade_less {doc}

    Return the largest integer power of *base* that's less than *x*.

    If *x* is negative, the exponent will be *greater*.
    

## _decade_greater {doc}

    Return the smallest integer power of *base* that's greater than *x*.

    If *x* is negative, the exponent will be *smaller*.
    

## LogLocator {doc}


    Determine the tick locations for log axes.

    Place ticks on the locations : ``subs[j] * base**i``

    Parameters
    ----------
    base : float, default: 10.0
        The base of the log used, so major ticks are placed at
        ``base**n``, where ``n`` is an integer.
    subs : None or {'auto', 'all'} or sequence of float, default: (1.0,)
        Gives the multiples of integer powers of the base at which
        to place ticks.  The default of ``(1.0, )`` places ticks only at
        integer powers of the base.
        Permitted string values are ``'auto'`` and ``'all'``.
        Both of these use an algorithm based on the axis view
        limits to determine whether and how to put ticks between
        integer powers of the base.  With ``'auto'``, ticks are
        placed only between integer powers; with ``'all'``, the
        integer powers are included.  A value of None is
        equivalent to ``'auto'``.
    numticks : None or int, default: None
        The maximum number of ticks to allow on a given axis. The default
        of ``None`` will try to choose intelligently as long as this
        Locator has already been assigned to an axis using
        `~.axis.Axis.get_tick_space`, but otherwise falls back to 9.

    

## LogLocator.__init__ {doc}
Place ticks on the locations : subs[j] * base**i.

## LogLocator.set_params {doc}
Set parameters within this locator.

## LogLocator.base {doc}
Set the log base (major tick every ``base**i``, i integer).

## LogLocator.subs {doc}

        Set the minor ticks for the log scaling every ``base**i*subs[j]``.
        

## LogLocator._set_subs {doc}

        Set the minor ticks for the log scaling every ``base**i*subs[j]``.
        

## LogLocator._set_subs#if:subs is None {trail}
consistency with previous bad API

## LogLocator.__call__ {doc}
Return the locations of the ticks.

## LogLocator.tick_values#if:isinstance(self._subs, str)/if:numdec > 10 or b < 3/if:self._subs == 'auto'/return/arg:[] {trail}
no minor or major ticks

## LogLocator.tick_values#if:isinstance(self._subs, str)/if:numdec > 10 or b < 3/if:self._subs == 'auto'/else/assign:subs/arg:[1.0]/item:1.0 {trail}
major ticks

## LogLocator.tick_values#assign:stride {lead}
Get decades between major ticks.

## LogLocator.tick_values#if:stride >= numdec {lead}
if we have decided that the stride is as big or bigger than
the range, clip the stride back to the available range - 1
with a floor of 1.  This prevents getting axis with only 1 tick
visible.

## LogLocator.tick_values#assign:have_subs {lead}
Does subs include anything other than 1?  Essentially a hack to know
whether we're a major or a minor locator.

## LogLocator.tick_values#if:hasattr(self, '_transform')/if:have_subs/if:stride == 1/else/assign:ticklocs {lead}
No ticklocs if we have >1 decade between major ticks.

## LogLocator.tick_values#if:len(subs) > 1 and stride == 1 and ((vmin <= ticklocs) & (ticklocs <= vmax)).sum() <= 1/return {lead}
If we're a minor locator *that expects at least two ticks per
decade* and the major locator stride is 1 and there's no more
than one minor tick, switch to AutoLocator.

## LogLocator.view_limits {doc}
Try to choose the view limits intelligently.

## LogLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/assign:vmin, vmax/item:1 {trail}
Initial range, no data plotted yet.

## LogLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/else/if:not np.isfinite(minpos)/assign:minpos {trail}
This should never take effect.

## SymmetricalLogLocator {doc}

    Determine the tick locations for symmetric log axes.
    

## SymmetricalLogLocator.__init__ {doc}

        Parameters
        ----------
        transform : `~.scale.SymmetricalLogTransform`, optional
            If set, defines the *base* and *linthresh* of the symlog transform.
        base, linthresh : float, optional
            The *base* and *linthresh* of the symlog transform, as documented
            for `.SymmetricalLogScale`.  These parameters are only used if
            *transform* is not set.
        subs : sequence of float, default: [1]
            The multiples of integer powers of the base where ticks are placed,
            i.e., ticks are placed at
            ``[sub * base**i for i in ... for sub in subs]``.

        Notes
        -----
        Either *transform*, or both *base* and *linthresh*, must be given.
        

## SymmetricalLogLocator.set_params {doc}
Set parameters within this locator.

## SymmetricalLogLocator.__call__ {doc}
Return the locations of the ticks.

## SymmetricalLogLocator.__call__#assign:vmin, vmax {lead}
Note, these are untransformed coordinates

## SymmetricalLogLocator.tick_values#if:-linthresh < vmin < vmax < linthresh {lead}
The domain is divided into three sections, only some of
which may actually be present.

<======== -t ==0== t ========>
aaaaaaaaa    bbbbb   ccccccccc

a) and c) will have ticks at integral log positions.  The
number of ticks needs to be reduced if there are more
than self.numticks of them.

b) has a tick at 0 and only 0 (we assume t is a small
number, and the linear segment is just an implementation
detail and not interesting.)

We could also add ticks at t, but that seems to usually be
uninteresting.

"simple" mode is when the range falls entirely within (-t,
t) -- it should just display (vmin, 0, vmax)

## SymmetricalLogLocator.tick_values#if:-linthresh < vmin < vmax < linthresh/return {lead}
only the linear range is present

## SymmetricalLogLocator.tick_values#assign:has_a {lead}
Lower log range is present

## SymmetricalLogLocator.tick_values#assign:has_c {lead}
Upper log range is present

## SymmetricalLogLocator.tick_values#assign:has_b {lead}
Check if linear range is present

## SymmetricalLogLocator.tick_values#assign:a_lo, a_hi {lead}
Calculate all the ranges, so we can determine striding

## SymmetricalLogLocator.tick_values#assign:total_ticks {lead}
Calculate the total number of integer exponents in a and c ranges

## SymmetricalLogLocator.tick_values#if:self._subs is None {lead}
Add the subticks if requested

## SymmetricalLogLocator.view_limits {doc}
Try to choose the view limits intelligently.

## AsinhLocator {doc}

    An axis tick locator specialized for the inverse-sinh scale

    This is very unlikely to have any use beyond
    the `~.scale.AsinhScale` class.

    .. note::

       This API is provisional and may be revised in the future
       based on early user feedback.
    

## AsinhLocator.__init__ {doc}

        Parameters
        ----------
        linear_width : float
            The scale parameter defining the extent
            of the quasi-linear region.
        numticks : int, default: 11
            The approximate number of major ticks that will fit
            along the entire axis
        symthresh : float, default: 0.2
            The fractional threshold beneath which data which covers
            a range that is approximately symmetric about zero
            will have ticks that are exactly symmetric.
        base : int, default: 10
            The number base used for rounding tick locations
            on a logarithmic scale. If this is less than one,
            then rounding is to the nearest integer multiple
            of powers of ten.
        subs : tuple, default: None
            Multiples of the number base, typically used
            for the minor ticks, e.g. (2, 5) when base=10.
        

## AsinhLocator.set_params {doc}
Set parameters within this locator.

## AsinhLocator.__call__#if:(vmin * vmax) < 0 and abs(1 + vmax / vmin) < self.symthresh/assign:bound {lead}
Data-range appears to be almost symmetric, so round up:

## AsinhLocator.tick_values#assign:ymin, ymax {lead}
Construct a set of "on-screen" locations
that are uniformly spaced:

## AsinhLocator.tick_values#if:(ymin * ymax) < 0/assign:ys {lead}
Ensure that the zero tick-mark is included,
if the axis straddles zero

## AsinhLocator.tick_values#assign:xs {lead}
Transform the "on-screen" grid to the data space:

## AsinhLocator.tick_values#if:self.base > 1 {lead}
Round the data-space values to be intuitive base-n numbers,
keeping track of positive and negative values separately,
but giving careful treatment to the zero value:

## LogitLocator {doc}

    Determine the tick locations for logit axes
    

## LogitLocator.__init__ {doc}

        Place ticks on the logit locations

        Parameters
        ----------
        nbins : int or 'auto', optional
            Number of ticks. Only used if minor is False.
        minor : bool, default: False
            Indicate if this locator is for minor ticks or not.
        

## LogitLocator.set_params {doc}
Set parameters within this locator.

## LogitLocator.tick_values#if:hasattr(self.axis, "axes") and self.axis.axes.name == "polar" {lead}
dummy axis has no axes attribute

## LogitLocator.tick_values.ideal_ticks {lead}
We define ideal ticks with their index:
linscale: ... 1e-3 1e-2 1e-1 1/2 1-1e-1 1-1e-2 1-1e-3 ...
b-scale : ... -3   -2   -1   0   1      2      3      ...

## LogitLocator.tick_values#if:numideal >= 2/if:numideal > nbins {lead}
have 2 or more wanted ideal ticks, so use them as major ticks

## LogitLocator.tick_values#if:numideal >= 2/if:numideal > nbins/assign:subsampling_factor {lead}
to many ideal ticks, subsampling ideals for major ticks, and
take others for minor ticks

## LogitLocator.tick_values#if:self._minor {lead}
the scale is zoomed so same ticks as linear scale can be used

## LogitLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/assign:vmin, vmax {trail}
Initial range, no data plotted yet.

## LogitLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/elif:vmax <= 0 or vmin >= 1/call:_api.warn_external {lead}
vmax <= 0 occurs when all values are negative
vmin >= 1 occurs when all values are greater than one

## LogitLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/else/if:not np.isfinite(minpos)/assign:minpos {trail}
This should never take effect.

## LogitLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/else/if:vmax >= 1 {lead}
NOTE: for vmax, we should query a property similar to get_minpos,
but related to the maximal, less-than-one data point.
Unfortunately, Bbox._minpos is defined very deep in the BBox and
updated with data, so for now we use 1 - minpos as a substitute.

## AutoLocator {doc}

    Dynamically find major tick positions. This is actually a subclass
    of `~matplotlib.ticker.MaxNLocator`, with parameters *nbins = 'auto'*
    and *steps = [1, 2, 2.5, 5, 10]*.
    

## AutoLocator.__init__ {doc}

        To know the values of the non-public parameters, please have a
        look to the defaults of `~matplotlib.ticker.MaxNLocator`.
        

## AutoMinorLocator {doc}

    Dynamically find minor tick positions based on the positions of
    major ticks. The scale must be linear with major ticks evenly spaced.
    

## AutoMinorLocator.__init__ {doc}

        *n* is the number of subdivisions of the interval between
        major ticks; e.g., n=2 will place a single minor tick midway
        between major ticks.

        If *n* is omitted or None, it will be set to 5 or 4.
        

## AutoMinorLocator.__call__ {doc}
Return the locations of the ticks.

## AutoMinorLocator.__call__#try/except:IndexError/return {lead}
Need at least two major ticks to find minor tick locations
TODO: Figure out a way to still be able to display minor
ticks without two major ticks visible. For now, just display
no ticks at all.
