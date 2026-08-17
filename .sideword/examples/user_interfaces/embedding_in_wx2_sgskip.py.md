---
style: plain
---

## <module> {doc}

==================
Embedding in wx #2
==================

An example of how to use wxagg in an application with the new
toolbar - comment out the add_toolbar line for no toolbar.


## CanvasFrame.__init__#call:self.add_toolbar {trail}
comment this out for no toolbar

## CanvasFrame.add_toolbar#call:self.sizer.Add {lead}
By adding toolbar in sizer, we are able to put it at the bottom
of the frame - so appearance is closer to GTK version.

## CanvasFrame.add_toolbar#call:self.toolbar.update {lead}
update the axes menu on the toolbar

## App {lead}
Alternatively you could use:
class App(wx.App):

## App.OnInit {doc}
Create the main window and insert the custom frame.
