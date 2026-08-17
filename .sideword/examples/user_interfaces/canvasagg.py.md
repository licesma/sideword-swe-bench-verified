---
style: plain
---

## <module> {doc}

==============
CanvasAgg demo
==============

This example shows how to use the agg backend directly to create images, which
may be of use to web application developers who want full control over their
code without using the pyplot interface to manage figures, figure closing etc.

.. note::

    It is not necessary to avoid using the pyplot interface in order to
    create figures without a graphical front-end - simply setting
    the backend to "Agg" would be sufficient.

In this example, we show how to save the contents of the agg canvas to a file,
and how to extract them to a string, which can in turn be passed off to PIL or
put in a numpy array.  The latter functionality allows e.g. to use Matplotlib
inside a cgi-script *without* needing to write a figure to disk.


## canvas {lead}
A canvas must be manually attached to the figure (pyplot would automatically
do it).  This is done by instantiating the canvas with the figure as
argument.

## ax {lead}
Do some plotting.

## <module>#call:fig.savefig {lead}
Option 1: Save the figure to a file; can also be a file-like object (BytesIO,
etc.).

## <module>#call:canvas.draw {lead}
Option 2: Save the figure to a string.

## X {lead}
Option 2a: Convert to a NumPy array.

## <module>#import:PIL {lead}
Option 2b: Pass off to PIL.

## <module>#import:matplotlib {lead~1}
Uncomment this line to display the image using ImageMagick's `display` tool.
im.show()

## <module>#import:matplotlib {lead~2}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
