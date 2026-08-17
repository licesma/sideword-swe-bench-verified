---
style: plain
---

## <module> {doc}

==================
Embedding in wx #3
==================

Copyright (C) 2003-2004 Andrew Straw, Jeremy O'Donoghue and others

License: This work is licensed under the PSF. A copy should be included
with this source code, and is also available at
https://docs.python.org/3/license.html

This is yet another example of using matplotlib with wx.  Hopefully
this is pretty full-featured:

  - both matplotlib toolbar and WX buttons manipulate plot
  - full wxApp framework, including widget interaction
  - XRC (XML wxWidgets resource) file to create GUI (made with XRCed)

This was derived from embedding_in_wx and dynamic_image_wxagg.

Thanks to matplotlib and wx teams for creating such great software!


## ERR_TOL {trail}
floating point slop for peak-detection

## PlotPanel.toolbar#arg:self.canvas {trail}
matplotlib toolbar

## PlotPanel.__init__#call:self.toolbar.Realize {post}
self.toolbar.set_active([0,1])

## PlotPanel.__init__#assign:sizer {lead}
Now put all into a sizer

## PlotPanel.__init__#call:sizer.Add~1 {lead}
This way of adding to sizer allows resizing

## PlotPanel.__init__#call:sizer.Add~2 {lead}
Best to allow the toolbar to resize!

## PlotPanel.im#arg:z {trail}
, interpolation='nearest')

## PlotPanel.init_plot_data#call:self.toolbar.update {trail}
Not sure why this is needed - ADS

## PlotPanel.GetToolBar#return {lead}
You will need to override GetToolBar if you are using an
unmanaged toolbar in your frame

## MyApp.frame {lead}
main frame and panel ---------

## MyApp.OnInit#assign:plot_container {lead~1}
matplotlib panel -------------

## MyApp.OnInit#assign:plot_container {lead~2}
container for matplotlib panel (I like to make a container
panel for our panel so I know where it'll go when in XRCed.)

## MyApp.plotpanel {lead}
matplotlib panel itself

## MyApp.OnInit#call:sizer.Add {lead}
wx boilerplate

## MyApp.OnInit#assign:whiz_button {lead}
whiz button ------------------

## MyApp.OnInit#assign:bang_button {lead}
bang button ------------------

## MyApp.OnInit#call:self.frame.Show {lead}
final setup ------------------
