---
style: plain
---

## <module> {doc}

================
GTK3 spreadsheet
================

Example of embedding Matplotlib in an application and interacting with a
treeview to store data.  Double-click on an entry to update plot data.


## <module>#import:matplotlib.backends.backend_gtk3agg/item:FigureCanvas {trail}
or gtk3cairo.

## DataManager.__init__#assign:fig {lead}
Matplotlib stuff

## DataManager.canvas#arg:fig {trail}
a Gtk.DrawingArea

## DataManager.__init__#assign:self.line,/arg:self.data[0, :]/item:0 {trail}
plot the first row

## DataManager.plot_row#assign:ind, {trail}
get the index into data
