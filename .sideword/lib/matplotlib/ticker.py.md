---
style: numpy
---

## <module> {doc}

Tick locating and formatting
============================

This module contains classes to support completely configurable tick
locating and formatting. Although the locators know nothing about major
or minor ticks, they are used by the Axis class to support major and
minor tick locating and formatting. Generic tick locators and
formatters are provided, as well as domain specific custom ones.

Default Formatter
-----------------

The default formatter identifies when the x-data being plotted is a
small range on top of a large offset. To reduce the chances that the
ticklabels overlap, the ticks are labeled as deltas from a fixed offset.
For example::

   ax.plot(np.arange(2000, 2010), range(10))

will have tick of 0-9 with an offset of +2e3. If this is not desired
turn off the use of the offset on the default formatter::

   ax.get_xaxis().get_major_formatter().set_useOffset(False)

set the rcParam ``axes.formatter.useoffset=False`` to turn it off
globally, or set a different formatter.

Tick locating
-------------

The Locator class is the base class for all tick locators. The locators
handle autoscaling of the view limits based on the data limits, and the
choosing of tick locations. A useful semi-automatic tick locator is
`MultipleLocator`. It is initialized with a base, e.g., 10, and it picks
axis limits and ticks that are multiples of that base.

The Locator subclasses defined here are

:class:`AutoLocator`
    `MaxNLocator` with simple defaults.  This is the default tick locator for
    most plotting.

:class:`MaxNLocator`
    Finds up to a max number of intervals with ticks at nice locations.

:class:`LinearLocator`
    Space ticks evenly from min to max.

:class:`LogLocator`
    Space ticks logarithmically from min to max.

:class:`MultipleLocator`
    Ticks and range are a multiple of base; either integer or float.

:class:`FixedLocator`
    Tick locations are fixed.

:class:`IndexLocator`
    Locator for index plots (e.g., where ``x = range(len(y))``).

:class:`NullLocator`
    No ticks.

:class:`SymmetricalLogLocator`
    Locator for use with with the symlog norm; works like `LogLocator` for the
    part outside of the threshold and adds 0 if inside the limits.

:class:`LogitLocator`
    Locator for logit scaling.

:class:`OldAutoLocator`
    Choose a `MultipleLocator` and dynamically reassign it for intelligent
    ticking during navigation.

:class:`AutoMinorLocator`
    Locator for minor ticks when the axis is linear and the
    major ticks are uniformly spaced.  Subdivides the major
    tick interval into a specified number of minor intervals,
    defaulting to 4 or 5 depending on the major interval.


There are a number of locators specialized for date locations - see
the `dates` module.

You can define your own locator by deriving from Locator. You must
override the ``__call__`` method, which returns a sequence of locations,
and you will probably want to override the autoscale method to set the
view limits from the data limits.

If you want to override the default locator, use one of the above or a custom
locator and pass it to the x or y axis instance. The relevant methods are::

  ax.xaxis.set_major_locator(xmajor_locator)
  ax.xaxis.set_minor_locator(xminor_locator)
  ax.yaxis.set_major_locator(ymajor_locator)
  ax.yaxis.set_minor_locator(yminor_locator)

The default minor locator is `NullLocator`, i.e., no minor ticks on by default.

Tick formatting
---------------

Tick formatting is controlled by classes derived from Formatter. The formatter
operates on a single tick value and returns a string to the axis.

:class:`NullFormatter`
    No labels on the ticks.

:class:`IndexFormatter`
    Set the strings from a list of labels.

:class:`FixedFormatter`
    Set the strings manually for the labels.

:class:`FuncFormatter`
    User defined function sets the labels.

:class:`StrMethodFormatter`
    Use string `format` method.

:class:`FormatStrFormatter`
    Use an old-style sprintf format string.

:class:`ScalarFormatter`
    Default formatter for scalars: autopick the format string.

:class:`LogFormatter`
    Formatter for log axes.

:class:`LogFormatterExponent`
    Format values for log axis using ``exponent = log_base(value)``.

:class:`LogFormatterMathtext`
    Format values for log axis using ``exponent = log_base(value)``
    using Math text.

:class:`LogFormatterSciNotation`
    Format values for log axis using scientific notation.

:class:`LogitFormatter`
    Probability formatter.

:class:`EngFormatter`
    Format labels in engineering notation

:class:`PercentFormatter`
    Format labels as a percentage

You can derive your own formatter from the Formatter base class by
simply overriding the ``__call__`` method. The formatter class has
access to the axis view and data limits.

To control the major and minor tick label formats, use one of the
following methods::

  ax.xaxis.set_major_formatter(xmajor_formatter)
  ax.xaxis.set_minor_formatter(xminor_formatter)
  ax.yaxis.set_major_formatter(ymajor_formatter)
  ax.yaxis.set_minor_formatter(yminor_formatter)

See :doc:`/gallery/ticks_and_spines/major_minor_demo` for an
example of setting major and minor ticks. See the :mod:`matplotlib.dates`
module for more information and examples of using date locators and formatters.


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

        Returns the full string representation of the value with the
        position unspecified.
        

## Formatter.format_data_short {doc}

        Return a short string version of the tick value.

        Defaults to the position-independent long value.
        

## Formatter.fix_minus {doc}

        Some classes may want to replace a hyphen for minus with the
        proper unicode symbol (U+2212) for typographical correctness.
        The default is to not replace it.

        Note, if you use this method, e.g., in :meth:`format_data` or
        call, you probably don't want to use it for
        :meth:`format_data_short` since the toolbar uses this for
        interactive coord reporting and I doubt we can expect GUIs
        across platforms will handle the unicode correctly.  So for
        now the classes that override :meth:`fix_minus` should have an
        explicit :meth:`format_data_short` method
        

## Formatter._set_locator {doc}
Subclasses may want to override this to set a locator.

## IndexFormatter {doc}

    Format the position x to the nearest i-th label where ``i = int(x + 0.5)``.
    Positions where ``i < 0`` or ``i > len(list)`` have no tick labels.

    Parameters
    ----------
    labels : list
        List of labels.
    

## IndexFormatter.__call__ {doc}

        Return the format for tick value `x` at position pos.

        The position is ignored and the value is rounded to the nearest
        integer, which is used to look up the label.
        

## NullFormatter {doc}

    Always return the empty string.
    

## NullFormatter.__call__ {doc}

        Returns an empty string for all inputs.
        

## FixedFormatter {doc}

    Return fixed strings for tick labels based only on position, not value.
    

## FixedFormatter.__init__ {doc}

        Set the sequence of strings that will be used for labels.
        

## FixedFormatter.__call__ {doc}

        Returns the label that matches the position regardless of the
        value.

        For positions ``pos < len(seq)``, return `seq[i]` regardless of
        `x`. Otherwise return empty string. `seq` is the sequence of
        strings that this object was initialized with.
        

## FuncFormatter {doc}

    Use a user-defined function for formatting.

    The function should take in two inputs (a tick value ``x`` and a
    position ``pos``), and return a string containing the corresponding
    tick label.
    

## FuncFormatter.__call__ {doc}

        Return the value of the user defined function.

        `x` and `pos` are passed through as-is.
        

## FormatStrFormatter {doc}

    Use an old-style ('%' operator) format string to format the tick.

    The format string should have a single variable format (%) in it.
    It will be applied to the value (not the position) of the tick.
    

## FormatStrFormatter.__call__ {doc}

        Return the formatted label string.

        Only the value `x` is formatted. The position is ignored.
        

## StrMethodFormatter {doc}

    Use a new-style format string (as used by `str.format()`)
    to format the tick.

    The field used for the value must be labeled `x` and the field used
    for the position must be labeled `pos`.
    

## StrMethodFormatter.__call__ {doc}

        Return the formatted label string.

        `x` and `pos` are passed to `str.format` as keyword arguments
        with those exact names.
        

## OldScalarFormatter {doc}

    Tick location is a plain old number.
    

## OldScalarFormatter.__call__ {doc}

        Return the format for tick val `x` based on the width of the axis.

        The position `pos` is ignored.
        

## OldScalarFormatter.__call__#if:abs(x) < 1e4 and x == int(x) {lead}
If the number is not too big and it's an int, format it as an int.

## OldScalarFormatter.pprint_val {doc}

        Formats the value `x` based on the size of the axis range `d`.
        

## OldScalarFormatter.pprint_val#if:abs(x) < 1e4 and x == int(x) {lead}
If the number is not too big and it's an int, format it as an int.

## ScalarFormatter {doc}

    Format tick values as a number.

    Tick value is interpreted as a plain old number. If
    ``useOffset==True`` and the data range is much smaller than the data
    average, then an offset will be determined such that the tick labels
    are meaningful. Scientific notation is used for ``data < 10^-n`` or
    ``data >= 10^m``, where ``n`` and ``m`` are the power limits set
    using ``set_powerlimits((n,m))``. The defaults for these are
    controlled by the ``axes.formatter.limits`` rc parameter.
    

## ScalarFormatter.__init__#param:self {post}
useOffset allows plotting small data ranges with large offsets: for
example: [1+1e-9,1+2e-9,1+3e-9] useMathText will render the offset
and scientific notation in mathtext

## ScalarFormatter.fix_minus {doc}

        Replace hyphens with a unicode minus.
        

## ScalarFormatter.__call__ {doc}

        Return the format for tick value `x` at position `pos`.
        

## ScalarFormatter.set_scientific {doc}

        Turn scientific notation on or off.

        See Also
        --------
        ScalarFormatter.set_powerlimits
        

## ScalarFormatter.set_powerlimits {doc}

        Sets size thresholds for scientific notation.

        Parameters
        ----------
        lims : (min_exp, max_exp)
            A tuple containing the powers of 10 that determine the switchover
            threshold. Numbers below ``10**min_exp`` and above ``10**max_exp``
            will be displayed in scientific notation.

            For example, ``formatter.set_powerlimits((-3, 4))`` sets the
            pre-2007 default in which scientific notation is used for
            numbers less than 1e-3 or greater than 1e4.

        See Also
        --------
        ScalarFormatter.set_scientific
        

## ScalarFormatter.format_data_short {doc}

        Return a short formatted string representation of a number.
        

## ScalarFormatter.format_data {doc}

        Return a formatted string representation of a number.
        

## ScalarFormatter.get_offset {doc}

        Return scientific notation, plus offset.
        

## ScalarFormatter.set_locs {doc}

        Set the locations of the ticks.
        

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
if using an numerical offset, find the exponent after applying the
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

## ScalarFormatter._formatSciNotation#if:self._useLocale {lead}
transform 1e+004 into 1e4, for example

## ScalarFormatter._formatSciNotation#try/if:self._useMathText or self._usetex/if:significand == '1' and exponent != ''/assign:significand {lead}
reformat 1x10^y as 10^y

## LogFormatter {doc}

    Base class for formatting ticks on a log or symlog scale.

    It may be instantiated directly, or subclassed.

    Parameters
    ----------
    base : float, optional, default: 10.
        Base of the logarithm used in all calculations.

    labelOnlyBase : bool, optional, default: False
        If True, label ticks only at integer powers of base.
        This is normally True for major ticks and False for
        minor ticks.

    minor_thresholds : (subset, all), optional, default: (1, 0.4)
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

    linthresh : None or float, optional, default: None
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

        

## LogFormatter.label_minor {doc}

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

## LogFormatter.__call__ {doc}

        Return the format for tick val *x*.
        

## LogFormatter.__call__#if:x == 0.0 {trail}
Symlog

## LogFormatter.__call__#assign:fx {lead}
only label the decades

## LogFormatter.format_data_short {doc}

        Return a short formatted string representation of a number.
        

## LogFormatter._pprint_val#if:abs(x) < 1e4 and x == int(x) {lead}
If the number is not too big and it's an int, format it as an int.

## LogFormatterExponent {doc}

    Format values for log axis using ``exponent = log_base(value)``.
    

## LogFormatterMathtext {doc}

    Format values for log axis using ``exponent = log_base(value)``.
    

## LogFormatterMathtext._non_decade_format {doc}
Return string for non-decade locations

## LogFormatterMathtext.__call__ {doc}

        Return the format for tick value *x*.

        The position *pos* is ignored.
        

## LogFormatterMathtext.__call__#if:x == 0 {trail}
Symlog

## LogFormatterMathtext.__call__#assign:fx {lead}
only label the decades

## LogFormatterMathtext.__call__#if:b % 1 == 0.0 {lead}
use string formatting of the base if it is not an integer

## LogFormatterSciNotation {doc}

    Format values following scientific notation in a logarithmic axis.
    

## LogFormatterSciNotation._non_decade_format {doc}
Return string for non-decade locations

## LogitFormatter {doc}

    Probability formatter (using Math text).
    

## LogitFormatter.__call__#if:0.01 <= x <= 0.99/else {trail}
x > 0.99

## LogitFormatter.format_data_short {doc}
return a short formatted string representation of a number

## EngFormatter {doc}

    Formats axis values using engineering prefixes to represent powers
    of 1000, plus a specified unit, e.g., 10 MHz instead of 1e7.
    

## EngFormatter.ENG_PREFIXES {lead}
The SI engineering prefixes

## EngFormatter.__init__ {doc}

        Parameters
        ----------
        unit : str (default: "")
            Unit symbol to use, suitable for use with single-letter
            representations of powers of 1000. For example, 'Hz' or 'm'.

        places : int (default: None)
            Precision with which to display the number, specified in
            digits after the decimal point (there will be between one
            and three digits before the decimal point). If it is None,
            the formatting falls back to the floating point format '%g',
            which displays up to 6 *significant* digits, i.e. the equivalent
            value for *places* varies between 0 and 5 (inclusive).

        sep : str (default: " ")
            Separator used between the value and the prefix/unit. For
            example, one get '3.14 mV' if ``sep`` is " " (default) and
            '3.14mV' if ``sep`` is "". Besides the default behavior, some
            other useful options may be:

            * ``sep=""`` to append directly the prefix/unit to the value;
            * ``sep="\\N{THIN SPACE}"`` (``U+2009``);
            * ``sep="\\N{NARROW NO-BREAK SPACE}"`` (``U+202F``);
            * ``sep="\\N{NO-BREAK SPACE}"`` (``U+00A0``).

        usetex : bool (default: None)
            To enable/disable the use of TeX's math mode for rendering the
            numbers in the formatter.

        useMathText : bool (default: None)
            To enable/disable the use mathtext for rendering the numbers in
            the formatter.
        

## EngFormatter.fix_minus {doc}

        Replace hyphens with a unicode minus.
        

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
        situation is where `xmax` is 1.0.

    decimals : None or int
        The number of decimal places to place after the point.
        If *None* (the default), the number will be computed automatically.

    symbol : string or None
        A string that will be appended to the label. It may be
        *None* or empty to indicate that no symbol should be used. LaTeX
        special characters are escaped in *symbol* whenever latex mode is
        enabled, unless *is_latex* is *True*.

    is_latex : bool
        If *False*, reserved LaTeX characters in *symbol* will be escaped.
    

## PercentFormatter.__call__ {doc}

        Formats the tick as a percentage with the appropriate scaling.
        

## PercentFormatter.format_pct {doc}

        Formats the number as a percentage number with the correct
        number of decimals and adds the percent symbol, if any.

        If `self.decimals` is `None`, the number of digits after the
        decimal point is set based on the `display_range` of the axis
        as follows:

        +---------------+----------+------------------------+
        | display_range | decimals |          sample        |
        +---------------+----------+------------------------+
        | >50           |     0    | ``x = 34.5`` => 35%    |
        +---------------+----------+------------------------+
        | >5            |     1    | ``x = 34.5`` => 34.5%  |
        +---------------+----------+------------------------+
        | >0.5          |     2    | ``x = 34.5`` => 34.50% |
        +---------------+----------+------------------------+
        |      ...      |    ...   |          ...           |
        +---------------+----------+------------------------+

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
        ``{'#', '$', '%', '&', '~', '_', '^', '\\', '{', '}'}`` are
        automatically escaped in the string.
        

## PercentFormatter.symbol~1#if:not symbol/elif:rcParams['text.usetex'] and not self._is_latex/for:spec in r'\#$%&~_^{}' {lead}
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
Return the locations of the ticks

## Locator.__call__#raise:NotImplementedError {lead}
note: some locators return data limits, other return view limits,
hence there is no *one* interface to call self.tick_values.

## Locator.raise_if_exceeds {doc}
raise a RuntimeError if Locator attempts to create more than
           MAXTICKS locs

## Locator.nonsingular {doc}
Modify the endpoints of a range as needed to avoid singularities.

## Locator.view_limits {doc}

        Select a scale for the range from vmin to vmax.

        Subclasses should override this method to change locator behaviour.
        

## Locator.autoscale {doc}
autoscale the view limits

## Locator.pan {doc}
Pan numticks (can be positive or negative)

## Locator.zoom {doc}
Zoom in/out on axis; if direction is >0 zoom in, else zoom out

## Locator.refresh {doc}
refresh internal information based on current lim

## IndexLocator {doc}

    Place a tick on every multiple of some base number of points
    plotted, e.g., on every 5th point.  It is assumed that you are doing
    index plotting; i.e., the axis is 0, len(data).  This is mainly
    useful for x ticks.
    

## IndexLocator.__init__ {doc}
place ticks on the i-th data points where (i-offset)%base==0

## IndexLocator.set_params {doc}
Set parameters within this locator

## IndexLocator.__call__ {doc}
Return the locations of the ticks

## FixedLocator {doc}

    Tick locations are fixed.  If nbins is not None,
    the array of possible positions will be subsampled to
    keep the number of ticks <= nbins +1.
    The subsampling will be done so as to include the smallest
    absolute value; for example, if zero is included in the
    array of possibilities, then it is guaranteed to be one of
    the chosen ticks.
    

## FixedLocator.set_params {doc}
Set parameters within this locator.

## FixedLocator.tick_values {doc}
"
        Return the locations of the ticks.

        .. note::

            Because the values are fixed, vmin and vmax are not used in this
            method.

        

## NullLocator {doc}

    No ticks
    

## NullLocator.tick_values {doc}
"
        Return the locations of the ticks.

        .. note::

            Because the values are Null, vmin and vmax are not used in this
            method.
        

## LinearLocator {doc}

    Determine the tick locations

    The first time this function is called it will try to set the
    number of ticks to make a nice tick partitioning.  Thereafter the
    number of ticks will be fixed so that interactive navigation will
    be nice

    

## LinearLocator.__init__ {doc}

        Use presets to set locs based on lom.  A dict mapping vmin, vmax->locs
        

## LinearLocator.set_params {doc}
Set parameters within this locator.

## LinearLocator.__call__ {doc}
Return the locations of the ticks

## LinearLocator._set_numticks#assign:self.numticks {trail}
todo; be smart here; this is just for dev

## LinearLocator.view_limits {doc}
Try to choose the view limits intelligently

## Base {doc}
this solution has some hacks to deal with floating point inaccuracies

## Base.lt {doc}
return the largest multiple of base < x

## Base.le {doc}
return the largest multiple of base <= x

## Base.le#if:closeto(m / self._base, 1) {trail}
was closeto(m, self._base)

## Base.le#if:closeto(m / self._base, 1)/return {lead}
looks like floating point error

## Base.gt {doc}
return the smallest multiple of base > x

## Base.gt#if:closeto(m / self._base, 1)/return {lead}
looks like floating point error

## Base.ge {doc}
return the smallest multiple of base >= x

## MultipleLocator {doc}

    Set a tick on each integer multiple of a base within the view interval.
    

## MultipleLocator.set_params {doc}
Set parameters within this locator.

## MultipleLocator.__call__ {doc}
Return the locations of the ticks

## MultipleLocator.view_limits {doc}

        Set the view limits to the nearest multiples of base that
        contain the data.
        

## scale_range#assign:dv/arg:vmax - vmin {trail}
> 0 as nonsingular is called before.

## _Edge_integer {doc}

    Helper for MaxNLocator, MultipleLocator, etc.

    Take floating point precision limitations into account when calculating
    tick locations as integer multiples of a step.
    

## _Edge_integer.__init__ {doc}

        *step* is a positive floating-point interval between ticks.
        *offset* is the offset subtracted from the data limits
        prior to calculating tick locations.
        

## _Edge_integer.closeto#if:self._offset > 0 {lead}
Allow more slop when the offset is large compared to the step.

## _Edge_integer.le {doc}
Return the largest n: n*step <= x.

## _Edge_integer.ge {doc}
Return the smallest n: n*step >= x.

## MaxNLocator {doc}

    Select no more than N intervals at nice locations.
    

## MaxNLocator.__init__ {doc}

        Parameters
        ----------
        nbins : int or 'auto', optional, default: 10
            Maximum number of intervals; one less than max number of
            ticks.  If the string `'auto'`, the number of bins will be
            automatically determined based on the length of the axis.

        steps : array-like, optional
            Sequence of nice numbers starting with 1 and ending with 10;
            e.g., [1, 2, 4, 5, 10], where the values are acceptable
            tick multiples.  i.e. for the example, 20, 40, 60 would be
            an acceptable set of ticks, as would 0.4, 0.6, 0.8, because
            they are multiples of 2.  However, 30, 60, 90 would not
            be allowed because 3 does not appear in the list of steps.

        integer : bool, optional, default: False
            If True, ticks will take only integer values, provided
            at least `min_n_ticks` integers are found within the
            view limits.

        symmetric : bool, optional, default: False
            If True, autoscaling will result in a range symmetric about zero.

        prune : {'lower', 'upper', 'both', None}, optional, default: None
            Remove edge ticks -- useful for stacked or ganged plots where
            the upper tick of one axes overlaps with the lower tick of the
            axes above it, primarily when :rc:`axes.autolimit_mode` is
            ``'round_numbers'``.  If ``prune=='lower'``, the smallest tick will
            be removed.  If ``prune == 'upper'``, the largest tick will be
            removed.  If ``prune == 'both'``, the largest and smallest ticks
            will be removed.  If ``prune == None``, no ticks will be removed.

        min_n_ticks : int, optional, default: 2
            Relax *nbins* and *integer* constraints if necessary to obtain
            this minimum number of ticks.

        

## MaxNLocator._staircase#assign:flights {lead}
Make an extended staircase within which the needed
step will be found.  This is probably much larger
than necessary.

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

## MaxNLocator._raw_ticks#if:rcParams['axes.autolimit_mode'] == 'round_numbers' {lead}
Classic round_numbers mode may require a larger step.

## MaxNLocator._raw_ticks#for:istep in reversed(range(istep + 1)) {lead}
This is an upper limit; move to smaller steps if necessary.

## MaxNLocator._raw_ticks#for:istep in reversed(range(istep + 1))/assign:edge {lead}
Find tick locations spanning the vmin-vmax range, taking into
account degradation of precision when there is a large offset.
The edge ticks beyond vmin and/or vmax are needed for the
"round_numbers" autolimit mode.

## MaxNLocator._raw_ticks#for:istep in reversed(range(istep + 1))/assign:nticks {lead}
Count only the ticks that will be displayed.

## decade_down {doc}
floor x to the nearest lower decade

## decade_up {doc}
ceil x to the nearest higher decade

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

    Determine the tick locations for log axes
    

## LogLocator.__init__ {doc}

        Place ticks on the locations : subs[j] * base**i

        Parameters
        ----------
        subs : None, string, or sequence of float, optional, default (1.0,)
            Gives the multiples of integer powers of the base at which
            to place ticks.  The default places ticks only at
            integer powers of the base.
            The permitted string values are ``'auto'`` and ``'all'``,
            both of which use an algorithm based on the axis view
            limits to determine whether and how to put ticks between
            integer powers of the base.  With ``'auto'``, ticks are
            placed only between integer powers; with ``'all'``, the
            integer powers are included.  A value of None is
            equivalent to ``'auto'``.

        

## LogLocator.set_params {doc}
Set parameters within this locator.

## LogLocator.base {lead}
FIXME: these base and subs functions are contrary to our
usual and desired API.

## LogLocator.base {doc}

        set the base of the log scaling (major tick every base**i, i integer)
        

## LogLocator.subs {doc}

        set the minor ticks for the log scaling every base**i*subs[j]
        

## LogLocator.subs#if:subs is None {trail}
consistency with previous bad API

## LogLocator.__call__ {doc}
Return the locations of the ticks

## LogLocator.tick_values#if:hasattr(self.axis, 'axes') and self.axis.axes.name == 'polar' {lead}
dummy axis has no axes attribute

## LogLocator.tick_values#if:isinstance(self._subs, str)/if:numdec > 10 or b < 3/if:self._subs == 'auto'/return/arg:[] {trail}
no minor or major ticks

## LogLocator.tick_values#if:isinstance(self._subs, str)/if:numdec > 10 or b < 3/if:self._subs == 'auto'/else/assign:subs/arg:[1.0]/item:1.0 {trail}
major ticks

## LogLocator.tick_values#assign:stride {lead}
Get decades between major ticks.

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
Try to choose the view limits intelligently

## LogLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/return/item:1 {trail}
initial range, no data plotted yet

## LogLocator.nonsingular#if:not np.isfinite(minpos)/assign:minpos {trail}
This should never take effect.

## SymmetricalLogLocator {doc}

    Determine the tick locations for symmetric log axes
    

## SymmetricalLogLocator.__init__ {doc}

        place ticks on the location= base**i*subs[j]
        

## SymmetricalLogLocator.set_params {doc}
Set parameters within this locator.

## SymmetricalLogLocator.__call__ {doc}
Return the locations of the ticks

## SymmetricalLogLocator.__call__#assign:vmin, vmax {lead}
Note, these are untransformed coordinates

## SymmetricalLogLocator.tick_values#assign:has_a {lead}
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

## SymmetricalLogLocator.tick_values#if:has_a~1 {lead}
First, calculate all the ranges, so we can determine striding

## SymmetricalLogLocator.tick_values#if:self._subs is None {lead}
Add the subticks if requested

## SymmetricalLogLocator.view_limits {doc}
Try to choose the view limits intelligently

## LogitLocator {doc}

    Determine the tick locations for logit axes
    

## LogitLocator.__init__ {doc}

        place ticks on the logit locations
        

## LogitLocator.set_params {doc}
Set parameters within this locator.

## LogitLocator.__call__ {doc}
Return the locations of the ticks

## LogitLocator.tick_values#if:hasattr(self.axis, 'axes') and self.axis.axes.name == 'polar' {lead}
dummy axis has no axes attribute

## LogitLocator.tick_values#if:not self.minor {lead}
major ticks

## LogitLocator.tick_values#if:not self.minor/else {lead}
minor ticks

## LogitLocator.nonsingular#if:not np.isfinite(vmin) or not np.isfinite(vmax)/return {trail}
no data plotted yet

## LogitLocator.nonsingular#if:self.axis is not None {lead}
what to do if a window beyond ]0, 1[ is chosen

## LogitLocator.nonsingular#if:self.axis is not None/if:not np.isfinite(minpos)/return {trail}
again, no data plotted

## LogitLocator.nonsingular#if:self.axis is not None/else/assign:minpos {trail}
should not occur in normal use

## LogitLocator.nonsingular#if:vmin <= 0 {lead}
NOTE: for vmax, we should query a property similar to get_minpos, but
related to the maximal, less-than-one data point. Unfortunately,
Bbox._minpos is defined very deep in the BBox and updated with data,
so for now we use 1 - minpos as a substitute.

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
Return the locations of the ticks

## AutoMinorLocator.__call__#try/except:IndexError/return {lead}
Need at least two major ticks to find minor tick locations
TODO: Figure out a way to still be able to display minor
ticks without two major ticks visible. For now, just display
no ticks at all.

## OldAutoLocator {doc}

    On autoscale this class picks the best MultipleLocator to set the
    view limits and the tick locs.

    

## OldAutoLocator.__call__ {doc}
Return the locations of the ticks

## OldAutoLocator.refresh {doc}
refresh internal information based on current lim

## OldAutoLocator.view_limits {doc}
Try to choose the view limits intelligently

## OldAutoLocator.get_locator {doc}
pick the best locator based on a distance

## OldAutoLocator.get_locator#if:d <= 0/else/if:d >= 5 * base {lead}
if ld==fld:  base = 10**(fld-1)
else:        base = 10**fld
