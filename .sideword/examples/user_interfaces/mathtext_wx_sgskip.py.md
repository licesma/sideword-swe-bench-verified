---
style: plain
---

## <module> {doc}

===========
MathText WX
===========

Demonstrates how to convert mathtext to a wx.Bitmap for display in various
controls on wxPython.


## <module>#import:matplotlib.mathtext {lead}
\###########################################################
This is where the "magic" happens.

## mathtext_to_wxbitmap {post}
\###########################################################

## CanvasFrame.__init__#call:self.add_toolbar {trail}
comment this out for no toolbar

## CanvasFrame.__init__#assign:menu {lead}
File Menu

## CanvasFrame.__init__#if:IS_GTK or IS_WIN/assign:menu {lead}
Equation Menu

## CanvasFrame.add_toolbar {doc}
Copied verbatim from embedding_wx2.py

## CanvasFrame.add_toolbar#call:self.sizer.Add {lead}
By adding toolbar in sizer, we are able to put it at the bottom
of the frame - so appearance is closer to GTK version.

## CanvasFrame.add_toolbar#call:self.toolbar.update {lead}
update the axes menu on the toolbar
