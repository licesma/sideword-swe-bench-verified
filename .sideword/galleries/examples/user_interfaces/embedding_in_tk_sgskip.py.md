---
style: plain
---

## <module> {doc}

===============
Embedding in Tk
===============



## <module>#import:matplotlib.backend_bases {lead}
Implement the default Matplotlib key bindings.

## canvas#arg:fig {trail}
A tk.DrawingArea.

## toolbar {lead}
pack_toolbar=False will make it easier to use a layout manager later on.

## update_frequency#assign:f {lead}
retrieve frequency

## update_frequency#assign:y {lead}
update data

## update_frequency#call:canvas.draw {lead}
required to update canvas and attached toolbar!

## <module>#call:button_quit.pack {lead}
Packing order is important. Widgets are processed sequentially and if there
is no space left, because the window is too small, they are not displayed.
The canvas is rather flexible in its size, so we pack it last which makes
sure the UI controls are displayed as long as possible.
