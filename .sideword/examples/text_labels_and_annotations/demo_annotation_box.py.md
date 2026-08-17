---
style: plain
---

## <module> {doc}
===================
Demo Annotation Box
===================

The AnnotationBbox Artist creates an annotation using an OffsetBox. This
example demonstrates three different OffsetBoxes: TextArea, DrawingArea and
OffsetImage. AnnotationBbox gives more fine-grained control than using the axes
method annotate.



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

## <module>#with:get_sample_data("grace_hopper.png") {lead}
Annotate the 2nd position with another image (a Grace Hopper portrait)

## <module>#call:ax.set_xlim {lead}
Fix the display limits to see everything

## <module>#expr:Circle {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods and classes is shown in this
example:
