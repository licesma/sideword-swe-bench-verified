---
style: plain
---

## <module> {doc}

====================================================
Creating boxes from error bars using PatchCollection
====================================================

In this example, we snazz up a pretty standard error bar plot by adding
a rectangle patch defined by the limits of the bars in both the x- and
y- directions. To do this, we have to write our own custom function
called ``make_error_boxes``. Close inspection of this function will
reveal the preferred pattern in writing functions for matplotlib:

  1. an `~.axes.Axes` object is passed directly to the function
  2. the function operates on the ``Axes`` methods directly, not through
     the ``pyplot`` interface
  3. plotting keyword arguments that could be abbreviated are spelled out for
     better code readability in the future (for example we use *facecolor*
     instead of *fc*)
  4. the artists returned by the ``Axes`` plotting methods are then
     returned by the function so that, if desired, their styles
     can be modified later outside of the function (they are not
     modified in this example).


## n {lead}
Number of data points

## <module>#call:np.random.seed {lead}
Dummy data

## xerr {lead}
Dummy errors (above and below)

## make_error_boxes#assign:errorboxes {lead}
Loop over data points; create box from errors at each point

## make_error_boxes#assign:pc {lead}
Create patch collection with specified colour/alpha

## make_error_boxes#call:ax.add_collection {lead}
Add collection to axes

## make_error_boxes#assign:artists {lead}
Plot errorbars

## <module>#assign:fig, ax {lead}
Create figure and axes

## _ {lead}
Call function to create error boxes

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.axes.Axes.errorbar` / `matplotlib.pyplot.errorbar`
   - `matplotlib.axes.Axes.add_collection`
   - `matplotlib.collections.PatchCollection`
