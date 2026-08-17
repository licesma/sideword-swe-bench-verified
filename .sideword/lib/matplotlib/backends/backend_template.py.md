---
style: plain
---

## <module> {doc}

This is a fully functional do nothing backend to provide a template to
backend writers.  It is fully functional in that you can select it as
a backend with

  import matplotlib
  matplotlib.use('Template')

and your matplotlib scripts will (should!) run without error, though
no output is produced.  This provides a nice starting point for
backend writers because you can selectively implement methods
(draw_rectangle, draw_lines, etc...) and slowly see your figure come
to life w/o having to have a full blown implementation before getting
any results.

Copy this to backend_xxx.py and replace all instances of 'template'
with 'xxx'.  Then implement the class methods and functions below, and
add 'xxx' to the switchyard in matplotlib/backends/__init__.py and
'xxx' to the backends list in the validate_backend method in
matplotlib/__init__.py and you're off.  You can use your backend with::

  import matplotlib
  matplotlib.use('xxx')
  import matplotlib.pyplot as plt
  plt.plot([1,2,3])
  plt.show()

matplotlib also supports external backends, so you can place you can
use any module in your PYTHONPATH with the syntax::

  import matplotlib
  matplotlib.use('module://my_backend')

where my_backend.py is your module name.  This syntax is also
recognized in the rc file and in the -d argument in pylab, e.g.,::

  python simple_plot.py -dmodule://my_backend

If your backend implements support for saving figures (i.e. has a print_xyz()
method) you can register it as the default handler for a given file type

  from matplotlib.backend_bases import register_backend
  register_backend('xyz', 'my_backend', 'XYZ File Format')
  ...
  plt.savefig("figure.xyz")

The files that are most relevant to backend_writers are

  matplotlib/backends/backend_your_backend.py
  matplotlib/backend_bases.py
  matplotlib/backends/__init__.py
  matplotlib/__init__.py
  matplotlib/_pylab_helpers.py

Naming Conventions

  * classes Upper or MixedUpperCase

  * variables lower or lowerUpper

  * functions lower or underscore_separated



## RendererTemplate {doc}

    The renderer handles drawing/rendering operations.

    This is a minimal do-nothing class that can be used to get started when
    writing a new backend. Refer to backend_bases.RendererBase for
    documentation of the classes methods.
    

## RendererTemplate.draw_image {lead~1}
draw_markers is optional, and we get more correct relative
timings by leaving it out.  backend implementers concerned with
performance will probably want to implement it

## RendererTemplate.draw_image {lead~2}
    def draw_markers(self, gc, marker_path, marker_trans, path, trans,
                     rgbFace=None):
        pass

## RendererTemplate.draw_image {lead~3}
draw_path_collection is optional, and we get more correct
relative timings by leaving it out. backend implementers concerned with
performance will probably want to implement it

## RendererTemplate.draw_image {lead~4}
    def draw_path_collection(self, gc, master_transform, paths,
                             all_transforms, offsets, offsetTrans,
                             facecolors, edgecolors, linewidths, linestyles,
                             antialiaseds):
        pass

## RendererTemplate.draw_image {lead~5}
draw_quad_mesh is optional, and we get more correct
relative timings by leaving it out.  backend implementers concerned with
performance will probably want to implement it

## RendererTemplate.draw_image {lead~6}
    def draw_quad_mesh(self, gc, master_transform, meshWidth, meshHeight,
                       coordinates, offsets, offsetTrans, facecolors,
                       antialiased, edgecolors):
        pass

## RendererTemplate.flipy#return {lead}
docstring inherited

## RendererTemplate.get_canvas_width_height#return {lead}
docstring inherited

## RendererTemplate.new_gc#return {lead}
docstring inherited

## RendererTemplate.points_to_pixels#return {lead}
if backend doesn't have dpi, e.g., postscript or svg

## RendererTemplate.points_to_pixels#return {post}
elif backend assumes a value for pixels_per_inch
return points/72.0 * self.dpi.get() * pixels_per_inch/72.0
else
return points/72.0 * self.dpi.get()

## GraphicsContextTemplate {doc}

    The graphics context provides the color, line styles, etc...  See the cairo
    and postscript backends for examples of mapping the graphics context
    attributes (cap styles, join styles, line widths, colors) to a particular
    backend.  In cairo this is done by wrapping a cairo.Context object and
    forwarding the appropriate calls to it using a dictionary mapping styles
    to gdk constants.  In Postscript, all the work is done by the renderer,
    mapping line styles to postscript calls.

    If it's more appropriate to do the mapping at the renderer level (as in
    the postscript backend), you don't need to override any of the GC methods.
    If it's more appropriate to wrap an instance (as in the cairo backend) and
    do the mapping here, you'll need to override several of the setter
    methods.

    The base GraphicsContext stores colors as a RGB tuple on the unit
    interval, e.g., (0.5, 0.0, 1.0). You may need to map this to colors
    appropriate for your backend.
    

## draw_if_interactive {lead}
\#######################################################################

The following functions and classes are for pylab and implement
window/figure managers, etc...

\#######################################################################

## draw_if_interactive {doc}

    For image backends - is not required.
    For GUI backends - this should be overridden if drawing should be done in
    interactive python mode.
    

## show {doc}

    For image backends - is not required.
    For GUI backends - show() is usually the last line of a pyplot script and
    tells the backend that it is time to draw.  In interactive mode, this
    should do nothing.
    

## show#for:manager in Gcf.get_all_fig_managers()/pass {lead}
do something to display the GUI

## new_figure_manager {doc}

    Create a new figure manager instance
    

## new_figure_manager#assign:thisFig {lead}
If a main-level app must be created, this (and
new_figure_manager_given_figure) is the usual place to do it -- see
backend_wx, backend_wxagg and backend_tkagg for examples.  Not all GUIs
require explicit instantiation of a main-level app (e.g., backend_gtk3)
for pylab.

## new_figure_manager_given_figure {doc}

    Create a new figure manager instance for the given figure.
    

## FigureCanvasTemplate {doc}

    The canvas the figure renders into.  Calls the draw and print fig
    methods, creates the renderers, etc.

    Note: GUI templates will want to connect events for button presses,
    mouse movements and key presses to functions that call the base
    class methods button_press_event, button_release_event,
    motion_notify_event, key_press_event, and key_release_event.  See the
    implementations of the interactive backends for examples.

    Attributes
    ----------
    figure : `matplotlib.figure.Figure`
        A high-level Figure instance
    

## FigureCanvasTemplate.draw {doc}

        Draw the figure using the renderer
        

## FigureCanvasTemplate.filetypes {lead~1}
You should provide a print_xxx function for every file format
you can write.

## FigureCanvasTemplate.filetypes {lead~2}
If the file type is not in the base set of filetypes,
you should add it to the class-scope filetypes dictionary as follows:

## FigureCanvasTemplate.print_foo {doc}

        Write out format foo.  The dpi, facecolor and edgecolor are restored
        to their original values after this call, so you don't need to
        save and restore them.
        

## FigureManagerTemplate {doc}

    Wrap everything up into a window for the pylab interface

    For non interactive backends, the base class does all the work
    

## FigureCanvas {lead}
\#######################################################################

Now just provide the standard names that backend.__init__ is expecting

\#######################################################################
