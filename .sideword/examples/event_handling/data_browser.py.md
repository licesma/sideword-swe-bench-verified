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


## PointBrowser {doc}

    Click on a point to select and highlight it -- the data that
    generated the point will be shown in the lower axes.  Use the 'n'
    and 'p' keys to browse through the next and previous points
    

## PointBrowser.onpick#assign:x {lead}
the click locations

## <module>#if:__name__ == '__main__'/call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#if:__name__ == '__main__'/assign:line,/arg:xs {trail}
5 points tolerance
