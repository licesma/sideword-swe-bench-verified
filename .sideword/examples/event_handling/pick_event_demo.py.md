---
style: plain
---

## <module> {doc}

===============
Pick Event Demo
===============

You can enable picking by setting the "picker" property of an artist
(for example, a Matplotlib Line2D, Text, Patch, Polygon, AxesImage,
etc.)

There are a variety of meanings of the picker property:

* *None* - picking is disabled for this artist (default)

* bool - if *True* then picking will be enabled and the artist will fire a pick
  event if the mouse event is over the artist.

  Setting ``pickradius`` will add an epsilon tolerance in points and the artist
  will fire off an event if its data is within epsilon of the mouse event.  For
  some artists like lines and patch collections, the artist may provide
  additional data to the pick event that is generated, for example, the indices
  of the data within epsilon of the pick event

* function - if picker is callable, it is a user supplied function which
  determines whether the artist is hit by the mouse event.

     hit, props = picker(artist, mouseevent)

  to determine the hit test.  If the mouse event is over the artist, return
  hit=True and props is a dictionary of properties you want added to the
  PickEvent attributes.

After you have enabled an artist for picking by setting the "picker"
property, you need to connect to the figure canvas pick_event to get
pick callbacks on mouse press events.  For example,

  def pick_handler(event):
      mouseevent = event.mouseevent
      artist = event.artist
      # now do something with this...


The pick event (matplotlib.backend_bases.PickEvent) which is passed to
your callback is always fired with two attributes:

  mouseevent - the mouse event that generate the pick event.  The
    mouse event in turn has attributes like x and y (the coordinates in
    display space, such as pixels from left, bottom) and xdata, ydata (the
    coords in data space).  Additionally, you can get information about
    which buttons were pressed, which keys were pressed, which Axes
    the mouse is over, etc.  See matplotlib.backend_bases.MouseEvent
    for details.

  artist - the matplotlib.artist that generated the pick event.

Additionally, certain artists like Line2D and PatchCollection may
attach additional meta data like the indices into the data that meet
the picker criteria (for example, all the points in the line that are within
the specified epsilon tolerance)

The examples below illustrate each of these methods.

.. note::
    These examples exercises the interactive capabilities of Matplotlib, and
    this will not appear in the static documentation. Please run this code on
    your machine to see the interactivity.

    You can copy and paste individual parts, or download the entire example
    using the link at the bottom of the page.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#assign:fig, (ax1, ax2) {lead}
\############################################################################
Simple picking, lines, rectangles and text
------------------------------------------

## <module>#call:ax2.bar {lead}
Pick the rectangle.

## <module>#for:label in ax2.get_xticklabels() {trail}
Make the xtick labels pickable.

## line_picker {lead}
\############################################################################
Picking with a custom hit test function
---------------------------------------
You can define custom pickers by setting picker to a callable function. The
function has the signature::

 hit, props = func(artist, mouseevent)

to determine the hit test. If the mouse event is over the artist, return
``hit=True`` and ``props`` is a dictionary of properties you want added to
the `.PickEvent` attributes.

## line_picker {doc}

    Find the points within a certain distance from the mouseclick in
    data coords and attach some extra attributes, pickx and picky
    which are the data points that were picked.
    

## <module>#assign:x, y, c, s {lead}
\############################################################################
Picking on a scatter plot
-------------------------
A scatter plot is backed by a `~matplotlib.collections.PathCollection`.

## <module>#assign:fig, ax~3 {lead}
\############################################################################
Picking images
--------------
Images plotted using `.Axes.imshow` are `~matplotlib.image.AxesImage`
objects.
