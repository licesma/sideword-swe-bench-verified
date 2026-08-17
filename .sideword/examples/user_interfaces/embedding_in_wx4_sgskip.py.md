---
style: plain
---

## <module> {doc}

==================
Embedding in wx #4
==================

An example of how to use wx or wxagg in an application with a custom toolbar.


## MyNavigationToolbar {doc}
Extend the default wx toolbar with your own event handlers.

## MyNavigationToolbar.__init__#assign:tool {lead}
for simplicity I'm going to reuse a bitmap from wx, you'll
probably want to add your own.

## MyNavigationToolbar._on_custom#param:self {post}
add some text to the axes in a random location in axes (0,1)
coords) with a random color

## MyNavigationToolbar._on_custom#assign:ax {lead}
get the axes

## MyNavigationToolbar._on_custom#assign:x, y {lead}
generate a random location can color

## MyNavigationToolbar._on_custom#call:ax.text {lead}
add the text and draw

## CanvasFrame.__init__#call:self.sizer.Add~2 {lead}
By adding toolbar in sizer, we are able to put it at the bottom
of the frame - so appearance is closer to GTK version.

## CanvasFrame.__init__#call:self.toolbar.update {lead}
update the axes menu on the toolbar

## App.OnInit {doc}
Create the main window and insert the custom frame
