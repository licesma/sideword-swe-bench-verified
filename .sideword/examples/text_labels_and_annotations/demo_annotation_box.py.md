---
style: plain
---

## <module> {doc}

===================
AnnotationBbox demo
===================

`.AnnotationBbox` creates an annotation using an `.OffsetBox`, and
provides more fine-grained control than `.Axes.annotate`.  This example
demonstrates the use of AnnotationBbox together with three different
OffsetBoxes: `.TextArea`, `.DrawingArea`, and `.OffsetImage`.


## xy {lead}
Define a 1st position to annotate (display it with a marker)

## offsetbox {lead}
Annotate the 1st position with a text box ('Test 1')

## <module>#assign:offsetbox~2 {lead}
Annotate the 1st position with another text box ('Test')

## <module>#assign:xy~2 {lead}
Define a 2nd position to annotate (don't display with a marker this time)

## da {lead}
Annotate the 2nd position with a circle patch

## arr {lead}
Annotate the 2nd position with an image (a generated array of pixels)

## <module>#with:get_sample_data("grace_hopper.jpg") {lead}
Annotate the 2nd position with another image (a Grace Hopper portrait)

## <module>#call:ax.set_xlim {lead}
Fix the display limits to see everything

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.patches.Circle`
   - `matplotlib.offsetbox.TextArea`
   - `matplotlib.offsetbox.DrawingArea`
   - `matplotlib.offsetbox.OffsetImage`
   - `matplotlib.offsetbox.AnnotationBbox`
   - `matplotlib.cbook.get_sample_data`
   - `matplotlib.pyplot.subplots`
   - `matplotlib.pyplot.imread`
