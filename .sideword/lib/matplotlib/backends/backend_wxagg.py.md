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
        

## FigureCanvasWxAgg.blit#assign:bitmap {lead}
docstring inherited

## _rgba_to_wx_bitmap {doc}
Convert an RGBA buffer to a wx.Bitmap.
