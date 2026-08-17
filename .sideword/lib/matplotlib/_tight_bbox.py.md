---
style: plain
---

## <module> {doc}

Helper module for the *bbox_inches* parameter in `.Figure.savefig`.


## adjust_bbox {doc}

    Temporarily adjust the figure so that only the specified area
    (bbox_inches) is saved.

    It modifies fig.bbox, fig.bbox_inches,
    fig.transFigure._boxout, and fig.patch.  While the figure size
    changes, the scale of the original figure is conserved.  A
    function which restores the original values are returned.
    

## adjust_bbox#for:ax in fig.axes/if:'apply_aspect' in ax.__dict__ {lead}
override the method that enforces the aspect ratio on the Axes

## adjust_bbox.restore_bbox#for:ax, loc, aspect in zip(fig.axes, locator_list, old_aspect)/if:aspect is sentinel/del:ax.apply_aspect {lead}
delete our no-op function which un-hides the original method

## process_figure_for_rasterizing {doc}

    A function that needs to be called when figure dpi changes during the
    drawing (e.g., rasterizing).  It recovers the bbox and re-adjust it with
    the new dpi.
    
