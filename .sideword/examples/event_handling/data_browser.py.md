---
style: plain
---

## <module> {doc}

============
Data Browser
============

Connecting data between multiple canvases.

This example covers how to interact data with multiple canvases. This
let's you select and highlight a point on one axis, and generating the
data of that point on the other axis.

.. note::
    This example exercises the interactive capabilities of Matplotlib, and this
    will not appear in the static documentation. Please run this code on your
    machine to see the interactivity.

    You can copy and paste individual parts, or download the entire example
    using the link at the bottom of the page.


## PointBrowser {doc}

    Click on a point to select and highlight it -- the data that
    generated the point will be shown in the lower axes.  Use the 'n'
    and 'p' keys to browse through the next and previous points
    

## PointBrowser.on_pick#assign:x {lead}
the click locations

## <module>#if:__name__ == '__main__'/call:np.random.seed {lead}
Fixing random state for reproducibility
