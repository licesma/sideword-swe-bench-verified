---
style: plain
---

## <module> {doc}

================================================
Formatting date ticks using ConciseDateFormatter
================================================

Finding good tick values and formatting the ticks for an axis that
has date data is often a challenge.  `~.dates.ConciseDateFormatter` is
meant to improve the strings chosen for the ticklabels, and to minimize
the strings used in those tick labels as much as possible.

.. note::

    This formatter is a candidate to become the default date tick formatter
    in future versions of Matplotlib.  Please report any issues or
    suggestions for improvement to the GitHub repository or mailing list.



## base {lead}
\############################################################################
First, the default formatter.

## <module>#for:nn, ax in enumerate(axs)~1/for:label in ax.get_xticklabels() {lead}
rotate_labels...

## <module>#assign:fig, axs~2 {lead}
\############################################################################
The default date formatter is quite verbose, so we have the option of
using `~.dates.ConciseDateFormatter`, as shown below.  Note that
for this example the labels do not need to be rotated as they do for the
default formatter because the labels are as small as possible.

## <module>#import:matplotlib.units {lead}
\############################################################################
If all calls to axes that have dates are to be made using this converter,
it is probably most convenient to use the units registry where you do
imports:

## <module>#assign:fig, axs~4 {lead}
\############################################################################
Localization of date formats
============================

Dates formats can be localized if the default formats are not desirable by
manipulating one of three lists of strings.

The ``formatter.formats`` list of formats is for the normal tick labels,
There are six levels: years, months, days, hours, minutes, seconds.
The ``formatter.offset_formats`` is how the "offset" string on the right
of the axis is formatted.  This is usually much more verbose than the tick
labels. Finally, the ``formatter.zero_formats`` are the formats of the
ticks that are "zeros".  These are tick values that are either the first of
the year, month, or day of month, or the zeroth hour, minute, or second.
These are usually the same as the format of
the ticks a level above.  For example if the axis limits mean the ticks are
mostly days, then we label 1 Mar 2005 simply with a "Mar".  If the axis
limits are mostly hours, we label Feb 4 00:00 as simply "Feb-4".

Note that these format lists can also be passed to `.ConciseDateFormatter`
as optional keyword arguments.

Here we modify the labels to be "day month year", instead of the ISO
"year month day":

## <module>#for:nn, ax in enumerate(axs)~4/assign:formatter.formats/item:'%y' {trail}
ticks are mostly years

## <module>#for:nn, ax in enumerate(axs)~4/assign:formatter.formats/item:'%b' {trail}
ticks are mostly months

## <module>#for:nn, ax in enumerate(axs)~4/assign:formatter.formats/item:'%d' {trail}
ticks are mostly days

## <module>#for:nn, ax in enumerate(axs)~4/assign:formatter.formats/item:'%H:%M'~1 {trail}
hrs

## <module>#for:nn, ax in enumerate(axs)~4/assign:formatter.formats/item:'%H:%M'~2 {trail}
min

## <module>#for:nn, ax in enumerate(axs)~4/assign:formatter.formats/item:'%S.%f' {trail}
secs

## <module>#for:nn, ax in enumerate(axs)~4/assign:formatter.zero_formats {lead}
these are mostly just the level above...

## <module>#for:nn, ax in enumerate(axs)~4/assign:formatter.zero_formats[3] {lead}
...except for ticks that are mostly hours, then it is nice to have
month-day:

## <module>#import:datetime~2 {lead}
\############################################################################
Registering a converter with localization
=========================================

`.ConciseDateFormatter` doesn't have rcParams entries, but localization can
be accomplished by passing keyword arguments to `.ConciseDateConverter` and
registering the datatypes you will use with the units registry:

## formats#item:'%y' {trail}
ticks are mostly years

## formats#item:'%b' {trail}
ticks are mostly months

## formats#item:'%d' {trail}
ticks are mostly days

## formats#item:'%H:%M'~1 {trail}
hrs

## formats#item:'%H:%M'~2 {trail}
min

## formats#item:'%S.%f' {trail}
secs

## zero_formats {lead}
these can be the same, except offset by one level....

## <module>#assign:zero_formats[3] {lead}
...except for ticks that are mostly hours, then it's nice to have month-day
