---
style: plain
---

## PlotWindow.__init__ {doc}

        Named Arguments
        ===============

        antialiasing = True
            True OR False
        ortho = False
            True OR False
        invert_mouse_zoom = False
            True OR False
        

## PlotWindow.draw#for:r in self.plot._functions.itervalues()/if:should_update_caption {lead}
might as well do this while we are
iterating and have the lock rather
than locking and iterating twice
per frame:
