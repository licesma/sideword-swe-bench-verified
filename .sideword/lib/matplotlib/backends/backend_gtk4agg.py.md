---
style: plain
---

## <module>#import:cairo {trail}
Presence of cairo is already checked by _backend_gtk.

## FigureCanvasGTK4Agg.draw#call:backend_agg.FigureCanvasAgg.draw {lead}
Call these explicitly because GTK's draw is a GObject method which
isn't cooperative with Python class methods.
