---
style: plain
---

## FigureCanvasWxCairo {doc}

    The FigureCanvas contains the figure and does event handling.

    In the wxPython backend, it is derived from wxPanel, and (usually) lives
    inside a frame instantiated by a FigureManagerWx. The parent window
    probably implements a wxSizer to control the displayed control size - but
    we give a hint as to our preferred minimum size.
    

## FigureCanvasWxCairo.__init__#call:_FigureCanvasWxBase.__init__ {lead}
_FigureCanvasWxBase should be fixed to have the same signature as
every other FigureCanvas and use cooperative inheritance, but in the
meantime the following will make do.
