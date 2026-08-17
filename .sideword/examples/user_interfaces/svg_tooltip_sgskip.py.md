---
style: plain
---

## <module> {doc}

===========
SVG Tooltip
===========

This example shows how to create a tooltip that will show up when
hovering over a matplotlib patch.

Although it is possible to create the tooltip from CSS or javascript,
here we create it in matplotlib and simply toggle its visibility on
when hovering over the patch. This approach provides total control over
the tooltip placement and appearance, at the expense of more code up
front.

The alternative approach would be to put the tooltip content in ``title``
attributes of SVG objects. Then, using an existing js/CSS library, it
would be relatively straightforward to create the tooltip in the
browser. The content would be dictated by the ``title`` attribute, and
the appearance by the CSS.


:author: David Huard


## rect1 {lead}
Create patches to which tooltips will be assigned.

## <module>#call:ax.set_xlim {lead}
Save the figure in a fake file object

## <module>#assign:tree, xmlid {lead~1}
--- Add interactivity ---

## <module>#assign:tree, xmlid {lead~2}
Create XML tree from the SVG file.

## index {lead}
Get the index of the shape

## tooltip {lead}
Hide the tooltips

## mypatch {lead}
Assign onmouseover and onmouseout callbacks to patches.

## script {lead}
This is the script defining the ShowTooltip and HideTooltip functions.

## <module>#call:tree.insert {lead}
Insert the script at the top of the file and save it.
