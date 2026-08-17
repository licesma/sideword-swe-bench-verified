---
style: plain
---

## <module> {doc}

********************************
Choosing Colormaps in Matplotlib
********************************

Matplotlib has a number of built-in colormaps accessible via
`.matplotlib.cm.get_cmap`.  There are also external libraries that
have many extra colormaps, which can be viewed in the
`Third-party colormaps`_ section of the Matplotlib documentation.
Here we briefly discuss how to choose between the many options.  For
help on creating your own colormaps, see
:doc:`/tutorials/colors/colormap-manipulation`.

Overview
========

The idea behind choosing a good colormap is to find a good representation in 3D
colorspace for your data set. The best colormap for any given data set depends
on many things including:

- Whether representing form or metric data ([Ware]_)

- Your knowledge of the data set (*e.g.*, is there a critical value
  from which the other values deviate?)

- If there is an intuitive color scheme for the parameter you are plotting

- If there is a standard in the field the audience may be expecting

For many applications, a perceptually uniform colormap is the best choice;
i.e. a colormap in which equal steps in data are perceived as equal
steps in the color space. Researchers have found that the human brain
perceives changes in the lightness parameter as changes in the data
much better than, for example, changes in hue. Therefore, colormaps
which have monotonically increasing lightness through the colormap
will be better interpreted by the viewer. Wonderful examples of
perceptually uniform colormaps can be found in the
`Third-party colormaps`_ section as well.

Color can be represented in 3D space in various ways. One way to represent color
is using CIELAB. In CIELAB, color space is represented by lightness,
:math:`L^*`; red-green, :math:`a^*`; and yellow-blue, :math:`b^*`. The lightness
parameter :math:`L^*` can then be used to learn more about how the matplotlib
colormaps will be perceived by viewers.

An excellent starting resource for learning about human perception of colormaps
is from [IBM]_.


.. _color-colormaps_reference:

Classes of colormaps
====================

Colormaps are often split into several categories based on their function (see,
*e.g.*, [Moreland]_):

1. Sequential: change in lightness and often saturation of color
   incrementally, often using a single hue; should be used for
   representing information that has ordering.

2. Diverging: change in lightness and possibly saturation of two
   different colors that meet in the middle at an unsaturated color;
   should be used when the information being plotted has a critical
   middle value, such as topography or when the data deviates around
   zero.

3. Cyclic: change in lightness of two different colors that meet in
   the middle and beginning/end at an unsaturated color; should be
   used for values that wrap around at the endpoints, such as phase
   angle, wind direction, or time of day.

4. Qualitative: often are miscellaneous colors; should be used to
   represent information which does not have ordering or
   relationships.


## cmaps {lead}
\##############################################################################

First, we'll show the range of each colormap. Note that some seem
to change more "quickly" than others.

## plot_color_gradients~1#assign:nrows {lead}
Create figure and adjust figure height to number of colormaps

## plot_color_gradients~1#for:ax in axs {lead}
Turn off *all* ticks & spines, not just the ones with colormaps.

## plot_color_gradients~1#assign:cmaps[category] {lead}
Save colormap list for later.

## <module>#call:plot_color_gradients~1 {lead}
\##############################################################################
Sequential
----------

For the Sequential plots, the lightness value increases monotonically through
the colormaps. This is good. Some of the :math:`L^*` values in the colormaps
span from 0 to 100 (binary and the other grayscale), and others start around
:math:`L^*=20`. Those that have a smaller range of :math:`L^*` will accordingly
have a smaller perceptual range. Note also that the :math:`L^*` function varies
amongst the colormaps: some are approximately linear in :math:`L^*` and others
are more curved.

## <module>#call:plot_color_gradients~2 {lead}
\##############################################################################

## <module>#call:plot_color_gradients~3 {lead}
\##############################################################################
Sequential2
-----------

Many of the :math:`L^*` values from the Sequential2 plots are monotonically
increasing, but some (autumn, cool, spring, and winter) plateau or even go both
up and down in :math:`L^*` space. Others (afmhot, copper, gist_heat, and hot)
have kinks in the :math:`L^*` functions. Data that is being represented in a
region of the colormap that is at a plateau or kink will lead to a perception of
banding of the data in those values in the colormap (see [mycarta-banding]_ for
an excellent example of this).

## <module>#call:plot_color_gradients~4 {lead}
\##############################################################################
Diverging
---------

For the Diverging maps, we want to have monotonically increasing :math:`L^*`
values up to a maximum, which should be close to :math:`L^*=100`, followed by
monotonically decreasing :math:`L^*` values. We are looking for approximately
equal minimum :math:`L^*` values at opposite ends of the colormap. By these
measures, BrBG and RdBu are good options. coolwarm is a good option, but it
doesn't span a wide range of :math:`L^*` values (see grayscale section below).

## <module>#call:plot_color_gradients~5 {lead}
\##############################################################################
Cyclic
------

For Cyclic maps, we want to start and end on the same color, and meet a
symmetric center point in the middle. :math:`L^*` should change monotonically
from start to middle, and inversely from middle to end. It should be symmetric
on the increasing and decreasing side, and only differ in hue. At the ends and
middle, :math:`L^*` will reverse direction, which should be smoothed in
:math:`L^*` space to reduce artifacts. See [kovesi-colormaps]_ for more
information on the design of cyclic maps.

The often-used HSV colormap is included in this set of colormaps, although it
is not symmetric to a center point. Additionally, the :math:`L^*` values vary
widely throughout the colormap, making it a poor choice for representing data
for viewers to see perceptually. See an extension on this idea at
[mycarta-jet]_.

## <module>#call:plot_color_gradients~6 {lead}
\##############################################################################
Qualitative
-----------

Qualitative colormaps are not aimed at being perceptual maps, but looking at the
lightness parameter can verify that for us. The :math:`L^*` values move all over
the place throughout the colormap, and are clearly not monotonically increasing.
These would not be good options for use as perceptual colormaps.

## <module>#call:plot_color_gradients~7 {lead}
\##############################################################################
Miscellaneous
-------------

Some of the miscellaneous colormaps have particular uses for which
they have been created. For example, gist_earth, ocean, and terrain
all seem to be created for plotting topography (green/brown) and water
depths (blue) together. We would expect to see a divergence in these
colormaps, then, but multiple kinks may not be ideal, such as in
gist_earth and terrain. CMRmap was created to convert well to
grayscale, though it does appear to have some small kinks in
:math:`L^*`.  cubehelix was created to vary smoothly in both lightness
and hue, but appears to have a small hump in the green hue area. turbo
was created to display depth and disparity data.

The often-used jet colormap is included in this set of colormaps. We can see
that the :math:`L^*` values vary widely throughout the colormap, making it a
poor choice for representing data for viewers to see perceptually. See an
extension on this idea at [mycarta-jet]_ and [turbo]_.

## <module>#call:mpl.rcParams.update~1 {lead}
\##############################################################################
Lightness of Matplotlib colormaps
=================================

Here we examine the lightness values of the matplotlib colormaps.
Note that some documentation on the colormaps is available
([list-colormaps]_).

## _DSUBS {lead}
Number of colormap per subplot for particular cmap categories

## _DC {lead}
Spacing between the colormaps of a subplot

## x {lead}
Indices to step through colormap

## <module>#for:cmap_category, cmap_list in cmaps.items()~1 {lead}
Do plot

## dsub {lead}
Do subplots so that colormaps have enough space.
Default is 6 colormaps per subplot.

## <module>#for:cmap_category, cmap_list in cmaps.items()~1/assign:fig, axs {lead}
squeeze=False to handle similarly the case of a single subplot

## locs {trail}
locations for text labels

## rgb {lead}
Get RGB values for colormap and convert the colormap in
CAM02-UCS colorspace.  lab[0, :, 0] is the lightness.

## <module>#for:cmap_category, cmap_list in cmaps.items()~1/for:i, ax in enumerate(axs.flat)/for:j, cmap in enumerate(cmap_list[i*dsub:(i+1)*dsub])/if:cmap_category == 'Sequential' {lead}
Plot colormap L values.  Do separately for each category
so each plot can be pretty.  To make scatter markers change
color along plot:
https://stackoverflow.com/q/8202605/

## y_ {lead}
These colormaps all start at high lightness but we want them
reversed to look nice in the plot, so reverse the order.

## dc#arg:cmap_category {trail}
cmaps horizontal spacing

## <module>#for:cmap_category, cmap_list in cmaps.items()~1/for:i, ax in enumerate(axs.flat)/for:j, cmap in enumerate(cmap_list[i*dsub:(i+1)*dsub])/if:cmap_category in ('Perceptually Uniform Sequential', 'Sequential') {lead}
Store locations for colormap labels

## <module>#for:cmap_category, cmap_list in cmaps.items()~1/for:i, ax in enumerate(axs.flat)/call:ax.set_xlim {lead}
Set up the axis limits:
  * the 1st subplot is used as a reference for the x-axis limits
  * lightness values goes from 0 to 100 (y-axis limits)

## <module>#for:cmap_category, cmap_list in cmaps.items()~1/for:i, ax in enumerate(axs.flat)/call:ax.xaxis.set_ticks_position {lead}
Set up labels for colormaps

## <module>#call:mpl.rcParams.update~2 {lead}
\##############################################################################
Grayscale conversion
====================

It is important to pay attention to conversion to grayscale for color
plots, since they may be printed on black and white printers.  If not
carefully considered, your readers may end up with indecipherable
plots because the grayscale changes unpredictably through the
colormap.

Conversion to grayscale is done in many different ways [bw]_. Some of the
better ones use a linear combination of the rgb values of a pixel, but
weighted according to how we perceive color intensity. A nonlinear method of
conversion to grayscale is to use the :math:`L^*` values of the pixels. In
general, similar principles apply for this question as they do for presenting
one's information perceptually; that is, if a colormap is chosen that is
monotonically increasing in :math:`L^*` values, it will print in a reasonable
manner to grayscale.

With this in mind, we see that the Sequential colormaps have reasonable
representations in grayscale. Some of the Sequential2 colormaps have decent
enough grayscale representations, though some (autumn, spring, summer,
winter) have very little grayscale change. If a colormap like this was used
in a plot and then the plot was printed to grayscale, a lot of the
information may map to the same gray values. The Diverging colormaps mostly
vary from darker gray on the outer edges to white in the middle. Some
(PuOr and seismic) have noticeably darker gray on one side than the other
and therefore are not very symmetric. coolwarm has little range of gray scale
and would print to a more uniform plot, losing a lot of detail. Note that
overlaid, labeled contours could help differentiate between one side of the
colormap vs. the other since color cannot be used once a plot is printed to
grayscale. Many of the Qualitative and Miscellaneous colormaps, such as
Accent, hsv, jet and turbo, change from darker to lighter and back to darker
grey throughout the colormap. This would make it impossible for a viewer to
interpret the information in a plot once it is printed in grayscale.

## <module>#assign:x~2 {lead}
Indices to step through colormap.

## plot_color_gradients~2#for:ax, name in zip(axs, cmap_list)/assign:rgb {lead}
Get RGB values for colormap.

## plot_color_gradients~2#for:ax, name in zip(axs, cmap_list)/assign:lab {lead}
Get colormap in CAM02-UCS colorspace. We want the lightness.

## plot_color_gradients~2#for:ax in axs.flat {lead}
Turn off *all* ticks & spines, not just the ones with colormaps.

## <module> {post}
\##############################################################################
Color vision deficiencies
=========================

There is a lot of information available about color blindness (*e.g.*,
[colorblindness]_). Additionally, there are tools available to convert images
to how they look for different types of color vision deficiencies.

The most common form of color vision deficiency involves differentiating
between red and green. Thus, avoiding colormaps with both red and green will
avoid many problems in general.


References
==========

.. _Third-party colormaps: https://matplotlib.org/mpl-third-party/#colormaps-and-styles
.. [Ware] http://ccom.unh.edu/sites/default/files/publications/Ware_1988_CGA_Color_sequences_univariate_maps.pdf
.. [Moreland] http://www.kennethmoreland.com/color-maps/ColorMapsExpanded.pdf
.. [list-colormaps] https://gist.github.com/endolith/2719900#id7
.. [mycarta-banding] https://mycarta.wordpress.com/2012/10/14/the-rainbow-is-deadlong-live-the-rainbow-part-4-cie-lab-heated-body/
.. [mycarta-jet] https://mycarta.wordpress.com/2012/10/06/the-rainbow-is-deadlong-live-the-rainbow-part-3/
.. [kovesi-colormaps] https://arxiv.org/abs/1509.03700
.. [bw] https://tannerhelland.com/3643/grayscale-image-algorithm-vb6/
.. [colorblindness] http://www.color-blindness.com/
.. [IBM] https://doi.org/10.1109/VISUAL.1995.480803
.. [turbo] https://ai.googleblog.com/2019/08/turbo-improved-rainbow-colormap-for.html
