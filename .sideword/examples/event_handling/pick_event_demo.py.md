---
style: plain
---

## <module> {doc}

===============
Pick Event Demo
===============


You can enable picking by setting the "picker" property of an artist
(for example, a matplotlib Line2D, Text, Patch, Polygon, AxesImage,
etc...)

There are a variety of meanings of the picker property

    None -  picking is disabled for this artist (default)

    boolean - if True then picking will be enabled and the
      artist will fire a pick event if the mouse event is over
      the artist

    float - if picker is a number it is interpreted as an
      epsilon tolerance in points and the artist will fire
      off an event if it's data is within epsilon of the mouse
      event.  For some artists like lines and patch collections,
      the artist may provide additional data to the pick event
      that is generated, for example, the indices of the data within
      epsilon of the pick event

    function - if picker is callable, it is a user supplied
      function which determines whether the artist is hit by the
      mouse event.

         hit, props = picker(artist, mouseevent)

      to determine the hit test.  If the mouse event is over the
      artist, return hit=True and props is a dictionary of properties
      you want added to the PickEvent attributes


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


## pick_simple#assign:fig, (ax1, ax2) {lead}
simple picking, lines, rectangles and text

## pick_simple#assign:line,/arg:rand(100)/arg:100 {trail}
5 points tolerance

## pick_simple#assign:bars {lead}
pick the rectangle

## pick_simple#for:label in ax2.get_xticklabels() {trail}
make the xtick labels pickable

## pick_custom_hit#returns {post}
picking with a custom hit test function
you can define custom pickers by setting picker to a callable
function.  The function has the signature

 hit, props = func(artist, mouseevent)

to determine the hit test.  if the mouse event is over the artist,
return hit=True and props is a dictionary of
properties you want added to the PickEvent attributes

## pick_custom_hit.line_picker {doc}

        find the points within a certain distance from the mouseclick in
        data coords and attach some extra attributes, pickx and picky
        which are the data points that were picked
        

## pick_scatter_plot#returns {post}
picking on a scatter plot (matplotlib.collections.RegularPolyCollection)

## pick_scatter_plot#call:fig.canvas.mpl_connect {lead}
fig.savefig('pscoll.eps')

## pick_image#assign:fig, ax {lead}
picking images (matplotlib.image.AxesImage)
