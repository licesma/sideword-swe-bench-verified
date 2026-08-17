---
style: plain
---

## FigureCanvasWxAgg {doc}

    The FigureCanvas contains the figure and does event handling.

    In the wxPython backend, it is derived from wxPanel, and (usually)
    lives inside a frame instantiated by a FigureManagerWx. The parent
    window probably implements a wxSizer to control the displayed
    control size - but we give a hint as to our preferred minimum
    size.
    

## FigureCanvasWxAgg.draw {doc}

        Render the figure using agg.
        

## FigureCanvasWxAgg.blit {doc}

        Transfer the region of the agg buffer defined by bbox to the display.
        If bbox is None, the entire buffer is transferred.
        

## _convert_agg_to_wx_bitmap {doc}

    Convert the region of the agg buffer bounded by bbox to a wx.Bitmap.  If
    bbox is None, the entire buffer is converted.
    Note: agg must be a backend_agg.RendererAgg instance.
    

## _convert_agg_to_wx_bitmap#if:bbox is None/return {lead}
agg => rgba buffer -> bitmap

## _convert_agg_to_wx_bitmap#if:bbox is None/else/assign:l, b, width, height {lead}
agg => rgba buffer -> bitmap => clipped bitmap
