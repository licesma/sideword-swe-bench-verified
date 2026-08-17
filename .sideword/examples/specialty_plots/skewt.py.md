---
style: plain
---

## <module> {doc}

===========================================================
SkewT-logP diagram: using transforms and custom projections
===========================================================

This serves as an intensive exercise of Matplotlib's transforms and custom
projection API. This example produces a so-called SkewT-logP diagram, which is
a common plot in meteorology for displaying vertical profiles of temperature.
As far as Matplotlib is concerned, the complexity comes from having X and Y
axes that are not orthogonal. This is handled by including a skew component to
the basic Axes transforms. Additional complexity comes in handling the fact
that the upper and lower X-axes have different data ranges, which necessitates
a bunch of custom classes for ticks, spines, and axis to handle this.


## SkewXTick {lead}
The sole purpose of this class is to look at the upper, lower, or total
interval as appropriate and see what parts of the tick to draw, if any.

## SkewXTick.draw#with:ExitStack() {lead}
When adding the callbacks with `stack.callback`, we fetch the current
visibility state of the artist with `get_visible`; the ExitStack will
restore these states (`set_visible`) at the end of the block (after
the draw).

## SkewXAxis {lead}
This class exists to provide two separate sets of intervals to the tick,
as well as create instances of the custom tick

## SkewSpine {lead}
This class exists to calculate the separate data range of the
upper X-axis and draw the spine there. It also provides this range
to the X-axis artist for ticking and gridlines

## SkewXAxes {lead}
This class handles registration of the skew-xaxes as a projection as well
as setting up the appropriate transformations. It also overrides standard
spines and axes instances as appropriate.

## SkewXAxes.name {lead}
The projection must specify a name.  This will be used be the
user to select the projection, i.e. ``subplot(projection='skewx')``.

## SkewXAxes.xaxis {lead}
Taken from Axes and modified to use our modified X-axis

## SkewXAxes._set_lim_and_transforms {doc}

        This is called once when the plot is created to set up all the
        transforms for the data, text and grids.
        

## SkewXAxes._set_lim_and_transforms#call:super()._set_lim_and_transforms {lead}
Get the standard transform setup from the Axes base class

## SkewXAxes.transDataToAxes {lead}
Need to put the skew in the middle, after the scale and limits,
but before the transAxes. This way, the skew is done in Axes
coordinates thus performing the transform around the proper origin
We keep the pre-transAxes transform around for other users, like the
spines for finding bounds

## SkewXAxes.transData {lead}
Create the full transform from Data to Pixels

## SkewXAxes._xaxis_transform {lead}
Blended transforms like this need to have the skewing applied using
both axes, in axes coords like before.

## <module>#call:register_projection {lead}
Now register the projection with matplotlib so the user can select it.

## <module>#if:__name__ == '__main__'/import:io {lead}
Now make a simple example using the custom projection.

## data_txt {lead}
Some example data.

## sound_data {lead}
Parse the data

## fig {lead}
Create a new figure. The dimensions here give a good aspect ratio

## <module>#if:__name__ == '__main__'/call:ax.semilogy~1 {lead}
Plot the data using normal plotting functions, in this case using
log scaling in Y, as dictated by the typical meteorological plot

## l {lead}
An example of a slanted line at constant X

## <module>#if:__name__ == '__main__'/call:ax.yaxis.set_major_formatter {lead}
Disables the log-formatting that comes with semilogy

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.transforms`
   - `matplotlib.spines`
   - `matplotlib.spines.Spine`
   - `matplotlib.spines.Spine.register_axis`
   - `matplotlib.projections`
   - `matplotlib.projections.register_projection`
