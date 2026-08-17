---
style: plain
---

## <module> {doc}

==========
Linestyles
==========

Simple linestyles can be defined using the strings "solid", "dotted", "dashed"
or "dashdot". More refined control can be achieved by providing a dash tuple
``(offset, (on_off_seq))``. For example, ``(0, (3, 10, 1, 15))`` means
(3pt line, 10pt space, 1pt line, 15pt space) with no offset, while
``(5, (10, 3))``, means (10pt line, 3pt space), but skip the first 5pt line.
See also `.Line2D.set_linestyle`.

*Note*: The dash style can also be configured via `.Line2D.set_dashes`
as shown in :doc:`/gallery/lines_bars_and_markers/line_demo_dash_control`
and passing a list of dash sequences using the keyword *dashes* to the
cycler in :doc:`property_cycle </tutorials/intermediate/color_cycle>`.


## linestyle_str#item:('solid', 'solid')/item:'solid'~1 {trail}
Same as (0, ()) or '-'

## linestyle_str#item:('dotted', 'dotted')/item:'dotted'~1 {trail}
Same as (0, (1, 1)) or ':'

## linestyle_str#item:('dashed', 'dashed')/item:'dashed'~1 {trail}
Same as '--'

## linestyle_str#item:('dashdot', 'dashdot')/item:'dashdot'~1 {trail}
Same as '-.'

## plot_linestyles#for:i, (name, linestyle) in enumerate(linestyles)~2 {lead}
For each line style, add a text annotation with a small offset from
the reference point (0 in Axes coords, y tick value in Data coords).
