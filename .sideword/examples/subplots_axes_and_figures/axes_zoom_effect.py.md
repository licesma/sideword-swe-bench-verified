---
style: numpy
---

## <module> {doc}

================
Axes Zoom Effect
================



## connect_bbox#assign:p/arg:loc1a {lead}
loc1a=3, loc2a=2, loc1b=4, loc2b=1,

## zoom_effect01 {doc}

    Connect *ax1* and *ax2*. The *xmin*-to-*xmax* range in both axes will
    be marked.

    Parameters
    ----------
    ax1
        The main axes.
    ax2
        The zoomed axes.
    xmin, xmax
        The limits of the colored area in both plot axes.
    **kwargs
        Arguments passed to the patch constructor.
    

## zoom_effect02 {doc}

    ax1 : the main axes
    ax1 : the zoomed axes

    Similar to zoom_effect01.  The xmin & xmax will be taken from the
    ax1.viewLim.
    
