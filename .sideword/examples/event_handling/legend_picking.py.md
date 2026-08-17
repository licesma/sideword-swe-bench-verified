---
style: plain
---

## <module> {doc}

==============
Legend picking
==============

Enable picking on the legend to toggle the original line on and off

.. note::
    This example exercises the interactive capabilities of Matplotlib, and this
    will not appear in the static documentation. Please run this code on your
    machine to see the interactivity.

    You can copy and paste individual parts, or download the entire example
    using the link at the bottom of the page.


## lined {trail}
Will map legend lines to original lines.

## <module>#for:legline, origline in zip(leg.get_lines(), lines)/call:legline.set_picker/arg:True {trail}
Enable picking on the legend line.

## on_pick#assign:legline {lead}
On the pick event, find the original line corresponding to the legend
proxy line, and toggle its visibility.

## on_pick#call:legline.set_alpha {lead}
Change the alpha on the line in the legend, so we can see what lines
have been toggled.
