---
style: plain
---

## <module> {doc}

==================
Embedding in wx #4
==================

An example of how to use wxagg in a wx application with a custom toolbar.


## MyNavigationToolbar {doc}
Extend the default wx toolbar with your own event handlers.

## MyNavigationToolbar.__init__#assign:bmp {lead}
We use a stock wx bitmap, but you could also use your own image file.

## MyNavigationToolbar._on_custom#assign:ax {lead}
add some text to the axes in a random location in axes coords with a
random color

## MyNavigationToolbar._on_custom#assign:x, y/arg:2 {trail}
generate a random location

## MyNavigationToolbar._on_custom#assign:rgb/arg:3 {trail}
generate a random color

## CanvasFrame.__init__#call:self.sizer.Add~2 {lead}
By adding toolbar in sizer, we are able to put it at the bottom
of the frame - so appearance is closer to GTK version.

## CanvasFrame.__init__#call:self.toolbar.update {lead}
update the axes menu on the toolbar

## App.OnInit {doc}
Create the main window and insert the custom frame.
