---
style: plain
---

## <module> {doc}

===========
Cursor Demo
===========

This example shows how to use Matplotlib to provide a data cursor.  It uses
Matplotlib to draw the cursor and may be a slow since this requires redrawing
the figure with every mouse move.

Faster cursoring is possible using native GUI drawing, as in
:doc:`/gallery/user_interfaces/wxcursor_demo_sgskip`.

The mpldatacursor__ and mplcursors__ third-party packages can be used to
achieve a similar effect.

__ https://github.com/joferkington/mpldatacursor
__ https://github.com/anntzer/mplcursors


## Cursor.lx#arg:color {trail}
the horiz line

## Cursor.ly#arg:color {trail}
the vert line

## Cursor.txt {lead}
text location in axes coords

## Cursor.mouse_move#call:self.lx.set_ydata {lead}
update the line positions

## SnaptoCursor {doc}

    Like Cursor but the crosshair snaps to the nearest x, y point.
    For simplicity, this assumes that *x* is sorted.
    

## SnaptoCursor.lx#arg:color {trail}
the horiz line

## SnaptoCursor.ly#arg:color {trail}
the vert line

## SnaptoCursor.txt {lead}
text location in axes coords

## SnaptoCursor.mouse_move#call:self.lx.set_ydata {lead}
update the line positions
