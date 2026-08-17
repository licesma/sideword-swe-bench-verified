---
style: plain
---

## <module>#import:cairo {trail}
Presence of cairo is already checked by _backend_gtk.

## FigureCanvasGTK3Agg.blit#if:bbox is None {lead}
If bbox is None, blit the entire canvas to gtk. Otherwise
blit only the area defined by the bbox.

## FigureCanvasGTK3Agg.draw#call:backend_agg.FigureCanvasAgg.draw {lead}
Call these explicitly because GTK's draw is a GObject method which
isn't cooperative with Python class methods.
