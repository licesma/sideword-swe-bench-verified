---
style: numpy
---

## <module> {doc}

==================================
Faster rendering by using blitting
==================================

*Blitting* is a `standard technique
<https://en.wikipedia.org/wiki/Bit_blit>`__ in raster graphics that,
in the context of Matplotlib, can be used to (drastically) improve
performance of interactive figures. For example, the
:mod:`.animation` and :mod:`.widgets` modules use blitting
internally. Here, we demonstrate how to implement your own blitting, outside
of these classes.

Blitting speeds up repetitive drawing by rendering all non-changing
graphic elements into a background image once. Then, for every draw, only the
changing elements need to be drawn onto this background. For example,
if the limits of an Axes have not changed, we can render the empty Axes
including all ticks and labels once, and only draw the changing data later.

The strategy is

- Prepare the constant background:

  - Draw the figure, but exclude all artists that you want to animate by
    marking them as *animated* (see `.Artist.set_animated`).
  - Save a copy of the RBGA buffer.

- Render the individual images:

  - Restore the copy of the RGBA buffer.
  - Redraw the animated artists using `.Axes.draw_artist` /
    `.Figure.draw_artist`.
  - Show the resulting image on the screen.

One consequence of this procedure is that your animated artists are always
drawn on top of the static artists.

Not all backends support blitting.  You can check if a given canvas does via
the `.FigureCanvasBase.supports_blit` property.

.. warning::

   This code does not work with the OSX backend (but does work with other
   GUI backends on mac).

Minimal example
---------------

We can use the `.FigureCanvasAgg` methods
`~.FigureCanvasAgg.copy_from_bbox` and
`~.FigureCanvasAgg.restore_region` in conjunction with setting
``animated=True`` on our artist to implement a minimal example that
uses blitting to accelerate rendering



## <module>#assign:(ln,)~1 {lead}
animated=True tells matplotlib to only draw the artist when we
explicitly request it

## <module>#call:plt.show~1 {lead}
make sure the window is raised, but the script keeps going

## <module>#call:plt.pause~1 {lead}
stop to admire our empty window axes and ensure it is rendered at
least once.

We need to fully draw the figure at its final size on the screen
before we continue on so that :
 a) we have the correctly sized and drawn background to grab
 b) we have a cached renderer so that ``ax.draw_artist`` works
so we spin the event loop to let the backend process any pending operations

## bg {lead}
get copy of entire figure (everything inside fig.bbox) sans animated artist

## <module>#call:ax.draw_artist {lead}
draw the animated artist, this uses a cached renderer

## <module>#call:fig.canvas.blit {lead}
show the result to the screen, this pushes the updated RGBA buffer from the
renderer to the GUI framework so you can see it

## <module>#for:j in range(100)~1/call:fig.canvas.restore_region {lead}
reset the background back in the canvas state, screen unchanged

## <module>#for:j in range(100)~1/call:ln.set_ydata {lead}
update the artist, neither the canvas state nor the screen have changed

## <module>#for:j in range(100)~1/call:ax.draw_artist {lead}
re-render the artist, updating the canvas state, but not the screen

## <module>#for:j in range(100)~1/call:fig.canvas.blit {lead}
copy the image to the GUI state, but screen might not be changed yet

## <module>#for:j in range(100)~1/call:fig.canvas.flush_events {lead}
flush any pending GUI events, re-painting the screen if needed

## <module>#for:j in range(100)~1/call:fig.canvas.flush_events {post}
you can put a pause in if you want to slow things down
plt.pause(.1)

## BlitManager {lead}
\##############################################################################
This example works and shows a simple animation, however because we
are only grabbing the background once, if the size of the figure in
pixels changes (due to either the size or dpi of the figure
changing) , the background will be invalid and result in incorrect
(but sometimes cool looking!) images.  There is also a global
variable and a fair amount of boiler plate which suggests we should
wrap this in a class.

Class-based example
-------------------

We can use a class to encapsulate the boilerplate logic and state of
restoring the background, drawing the artists, and then blitting the
result to the screen.  Additionally, we can use the ``'draw_event'``
callback to capture a new background whenever a full re-draw
happens to handle resizes correctly.

## BlitManager.__init__ {doc}

        Parameters
        ----------
        canvas : FigureCanvasAgg
            The canvas to work with, this only works for sub-classes of the Agg
            canvas which have the `~FigureCanvasAgg.copy_from_bbox` and
            `~FigureCanvasAgg.restore_region` methods.

        animated_artists : Iterable[Artist]
            List of the artists to manage
        

## BlitManager.cid {lead}
grab the background on every draw

## BlitManager.on_draw {doc}
Callback to register with 'draw_event'.

## BlitManager.add_artist {doc}

        Add an artist to be managed.

        Parameters
        ----------
        art : Artist

            The artist to be added.  Will be set to 'animated' (just
            to be safe).  *art* must be in the figure associated with
            the canvas this class is managing.

        

## BlitManager._draw_animated {doc}
Draw all of the animated artists.

## BlitManager.update {doc}
Update the screen with animated artists.

## BlitManager.update#if:self._bg is None {lead}
paranoia in case we missed the draw event,

## BlitManager.update#if:self._bg is None/else/call:cv.restore_region {lead}
restore the background

## BlitManager.update#if:self._bg is None/else/call:self._draw_animated {lead}
draw all of the animated artists

## BlitManager.update#if:self._bg is None/else/call:cv.blit {lead}
update the GUI state

## BlitManager.update#call:cv.flush_events {lead}
let the GUI event loop process anything it has to do

## <module>#assign:fig, ax~2 {lead~1}
\##############################################################################
Here is how we would use our class.  This is a slightly more complicated
example than the first case as we add a text frame counter as well.

## <module>#assign:fig, ax~2 {lead~2}
make a new figure

## <module>#assign:(ln,)~2 {lead}
add a line

## fr_number {lead}
add a frame number

## <module>#call:plt.show~2 {lead}
make sure our window is on the screen and drawn

## <module>#for:j in range(100)~2/call:ln.set_ydata {lead}
update the artists

## <module>#for:j in range(100)~2/call:bm.update {lead}
tell the blitting manager to do its thing

## <module> {post}
\##############################################################################
This class does not depend on `.pyplot` and is suitable to embed
into larger GUI application.
