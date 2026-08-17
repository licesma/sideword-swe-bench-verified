---
style: plain
---

## <module> {doc}

======================
Display mathtext in WX
======================

Demonstrates how to convert (math)text to a wx.Bitmap for display in various
controls on wxPython.


## mathtext_to_wxbitmap#assign:fig {lead}
We draw the text at position (0, 0) but then rely on
``facecolor="none"`` and ``bbox_inches="tight", pad_inches=0`` to get a
transparent mask that is then loaded into a wx.Bitmap.

## CanvasFrame.__init__#call:self.add_toolbar {trail}
comment this out for no toolbar

## CanvasFrame.__init__#assign:menu {lead}
File Menu

## CanvasFrame.__init__#if:IS_WIN/assign:menu {lead}
Equation Menu

## CanvasFrame.add_toolbar {doc}
Copied verbatim from embedding_wx2.py

## CanvasFrame.add_toolbar#call:self.sizer.Add {lead}
By adding toolbar in sizer, we are able to put it at the bottom
of the frame - so appearance is closer to GTK version.

## CanvasFrame.add_toolbar#call:self.toolbar.update {lead}
update the axes menu on the toolbar
