---
style: plain
---

## <module> {doc}

========================
Text in Matplotlib Plots
========================

Introduction to plotting and working with text in Matplotlib.

Matplotlib has extensive text support, including support for
mathematical expressions, truetype support for raster and
vector outputs, newline separated text with arbitrary
rotations, and Unicode support.

Because it embeds fonts directly in output documents, e.g., for postscript
or PDF, what you see on the screen is what you get in the hardcopy.
`FreeType <https://www.freetype.org/>`_ support
produces very nice, antialiased fonts, that look good even at small
raster sizes.  Matplotlib includes its own
:mod:`matplotlib.font_manager` (thanks to Paul Barrett), which
implements a cross platform, `W3C <https://www.w3.org/>`_
compliant font finding algorithm.

The user has a great deal of control over text properties (font size, font
weight, text location and color, etc.) with sensible defaults set in
the :doc:`rc file </tutorials/introductory/customizing>`.
And significantly, for those interested in mathematical
or scientific figures, Matplotlib implements a large number of TeX
math symbols and commands, supporting :doc:`mathematical expressions
</tutorials/text/mathtext>` anywhere in your figure.


Basic text commands
===================

The following commands are used to create text in the implicit and explicit
interfaces (see :ref:`api_interfaces` for an explanation of the tradeoffs):

=================== =================== ======================================
implicit API        explicit API        description
=================== =================== ======================================
`~.pyplot.text`     `~.Axes.text`       Add text at an arbitrary location of
                                        the `~matplotlib.axes.Axes`.

`~.pyplot.annotate` `~.Axes.annotate`   Add an annotation, with an optional
                                        arrow, at an arbitrary location of the
                                        `~matplotlib.axes.Axes`.

`~.pyplot.xlabel`   `~.Axes.set_xlabel` Add a label to the
                                        `~matplotlib.axes.Axes`\\'s x-axis.

`~.pyplot.ylabel`   `~.Axes.set_ylabel` Add a label to the
                                        `~matplotlib.axes.Axes`\\'s y-axis.

`~.pyplot.title`    `~.Axes.set_title`  Add a title to the
                                        `~matplotlib.axes.Axes`.

`~.pyplot.figtext`  `~.Figure.text`     Add text at an arbitrary location of
                                        the `.Figure`.

`~.pyplot.suptitle` `~.Figure.suptitle` Add a title to the `.Figure`.
=================== =================== ======================================

All of these functions create and return a `.Text` instance, which can be
configured with a variety of font and other properties.  The example below
shows all of these commands in action, and more detail is provided in the
sections that follow.



## <module>#call:fig.suptitle {lead}
Set titles for the figure and the subplot respectively

## <module>#call:ax.axis {lead}
Set both x- and y-axis limits to [0, 10] instead of default [0, 1]

## <module>#import:matplotlib.pyplot~2 {lead}
\##############################################################################
Labels for x- and y-axis
========================

Specifying the labels for the x- and y-axis is straightforward, via the
`~matplotlib.axes.Axes.set_xlabel` and `~matplotlib.axes.Axes.set_ylabel`
methods.

## <module>#assign:fig, ax~2 {lead}
\##############################################################################
The x- and y-labels are automatically placed so that they clear the x- and
y-ticklabels.  Compare the plot below with that above, and note the y-label
is to the left of the one above.

## <module>#assign:fig, ax~3 {lead}
\##############################################################################
If you want to move the labels, you can specify the *labelpad* keyword
argument, where the value is points (1/72", the same unit used to specify
fontsizes).

## <module>#assign:fig, ax~4 {lead}
\##############################################################################
Or, the labels accept all the `.Text` keyword arguments, including
*position*, via which we can manually specify the label positions.  Here we
put the xlabel to the far left of the axis.  Note, that the y-coordinate of
this position has no effect - to adjust the y-position we need to use the
*labelpad* keyword argument.

## <module>#import:matplotlib.font_manager {lead}
\#############################################################################
All the labelling in this tutorial can be changed by manipulating the
`matplotlib.font_manager.FontProperties` method, or by named keyword
arguments to `~matplotlib.axes.Axes.set_xlabel`

## <module>#assign:fig, ax~6 {lead}
\#############################################################################
Finally, we can use native TeX rendering in all text objects and have
multiple lines:

## <module>#assign:fig, axs~1 {lead}
\#############################################################################
Titles
======

Subplot titles are set in much the same way as labels, but there is
the *loc* keyword arguments that can change the position and justification
from the default value of ``loc=center``.

## <module>#assign:fig, ax~7 {lead}
\#############################################################################
Vertical spacing for titles is controlled via :rc:`axes.titlepad`.
Setting to a different value moves the title.

## <module>#assign:fig, axs~2 {lead}
\#############################################################################
Ticks and ticklabels
====================

Placing ticks and ticklabels is a very tricky aspect of making a figure.
Matplotlib does its best to accomplish the task automatically, but it also
offers a very flexible framework for determining the choices for tick
locations, and how they are labelled.

Terminology
~~~~~~~~~~~

*Axes* have an `matplotlib.axis.Axis` object for the ``ax.xaxis`` and
``ax.yaxis`` that contain the information about how the labels in the axis
are laid out.

The axis API is explained in detail in the documentation to
`~matplotlib.axis`.

An Axis object has major and minor ticks.  The Axis has
`.Axis.set_major_locator` and `.Axis.set_minor_locator` methods that use the
data being plotted to determine the location of major and minor ticks.  There
are also `.Axis.set_major_formatter` and `.Axis.set_minor_formatter` methods
that format the tick labels.

Simple ticks
~~~~~~~~~~~~

It is often convenient to simply define the
tick values, and sometimes the tick labels, overriding the default
locators and formatters.  This is discouraged because it breaks interactive
navigation of the plot.  It also can reset the axis limits: note that
the second plot has the ticks we asked for, including ones that are
well outside the automatic view limits.

## <module>#assign:fig, axs~3 {lead}
\############################################################################
We can of course fix this after the fact, but it does highlight a
weakness of hard-coding the ticks.  This example also changes the format
of the ticks:

## tickla {lead}
list comprehension to get all tick labels...

## <module>#assign:fig, axs~4 {lead}
\############################################################################
Tick Locators and Formatters
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Instead of making a list of all the ticklabels, we could have
used `matplotlib.ticker.StrMethodFormatter` (new-style ``str.format()``
format string) or `matplotlib.ticker.FormatStrFormatter` (old-style '%'
format string) and passed it to the ``ax.xaxis``.  A
`matplotlib.ticker.StrMethodFormatter` can also be created by passing a
``str`` without having to explicitly create the formatter.

## <module>#assign:fig, axs~5 {lead}
\############################################################################
And of course we could have used a non-default locator to set the
tick locations.  Note we still pass in the tick values, but the
x-limit fix used above is *not* needed.

## <module>#assign:fig, axs~6 {lead}
\############################################################################
The default formatter is the `matplotlib.ticker.MaxNLocator` called as
``ticker.MaxNLocator(self, nbins='auto', steps=[1, 2, 2.5, 5, 10])``
The *steps* keyword contains a list of multiples that can be used for
tick values.  i.e. in this case, 2, 4, 6 would be acceptable ticks,
as would 20, 40, 60 or 0.2, 0.4, 0.6. However, 3, 6, 9 would not be
acceptable because 3 doesn't appear in the list of steps.

``nbins=auto`` uses an algorithm to determine how many ticks will
be acceptable based on how long the axis is.  The fontsize of the
ticklabel is taken into account, but the length of the tick string
is not (because it's not yet known.)  In the bottom row, the
ticklabels are quite large, so we set ``nbins=4`` to make the
labels fit in the right-hand plot.

## formatoddticks {lead}
\#############################################################################
 Finally, we can specify functions for the formatter using
`matplotlib.ticker.FuncFormatter`.  Further, like
`matplotlib.ticker.StrMethodFormatter`, passing a function will
automatically create a `matplotlib.ticker.FuncFormatter`.

## formatoddticks {doc}
Format odd tick positions.

## <module>#import:datetime {lead}
\#############################################################################
Dateticks
~~~~~~~~~

Matplotlib can accept `datetime.datetime` and `numpy.datetime64`
objects as plotting arguments.  Dates and times require special
formatting, which can often benefit from manual intervention. In
order to help, dates have special Locators and Formatters,
defined in the `matplotlib.dates` module.

A simple example is as follows.  Note how we have to rotate the
tick labels so that they don't over-run each other.

## <module>#import:matplotlib.dates {lead}
\#############################################################################
We can pass a format to `matplotlib.dates.DateFormatter`.  Also note that the
29th and the next month are very close together.  We can fix this by using
the `.dates.DayLocator` class, which allows us to specify a list of days of
the month to use. Similar formatters are listed in the `matplotlib.dates`
module.

## <module> {post}
\#############################################################################
Legends and Annotations
=======================

- Legends: :doc:`/tutorials/intermediate/legend_guide`
- Annotations: :doc:`/tutorials/text/annotations`

