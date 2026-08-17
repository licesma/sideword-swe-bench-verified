---
style: plain
---

## <module> {doc}

===========
Poly Editor
===========

This is an example to show how to build cross-GUI applications using
Matplotlib event handling to interact with objects on the canvas.

.. note::
    This example exercises the interactive capabilities of Matplotlib, and this
    will not appear in the static documentation. Please run this code on your
    machine to see the interactivity.

    You can copy and paste individual parts, or download the entire example
    using the link at the bottom of the page.


## dist {doc}

    Return the distance between two points.
    

## dist_point_to_segment {doc}

    Get the distance of a point to a segment.
      *p*, *s0*, *s1* are *xy* sequences
    This algorithm from
    http://www.geomalgorithms.com/algorithms.html
    

## PolygonInteractor {doc}

    A polygon editor.

    Key-bindings

      't' toggle vertex markers on and off.  When vertex markers are on,
          you can move them, delete them

      'd' delete the vertex under point

      'i' insert a vertex at point.  You must be within epsilon of the
          line connecting two existing vertices

    

## PolygonInteractor.epsilon {trail}
max pixel distance to count as a vertex hit

## PolygonInteractor._ind {trail}
the active vert

## PolygonInteractor.on_draw#call:self.ax.draw_artist~2/arg:self.line {post}
do not need to blit here, this will fire before the screen is
updated

## PolygonInteractor.poly_changed {doc}
This method is called whenever the pathpatch object is called.

## PolygonInteractor.poly_changed#assign:vis {lead}
only copy the artist props to the line (except visibility)

## PolygonInteractor.poly_changed#call:self.line.set_visible/arg:vis {trail}
don't use the poly visibility state

## PolygonInteractor.get_ind_under_point {doc}

        Return the index of the point closest to the event position or *None*
        if no point is within ``self.epsilon`` to the event position.
        

## PolygonInteractor.get_ind_under_point#assign:xy {lead}
display coords

## PolygonInteractor.on_button_press {doc}
Callback for mouse button presses.

## PolygonInteractor.on_button_release {doc}
Callback for mouse button releases.

## PolygonInteractor.on_key_press {doc}
Callback for key presses.

## PolygonInteractor.on_key_press#if:event.key == 't'/elif:event.key == 'i'/assign:p/item:event.x {trail}
display coords

## PolygonInteractor.on_mouse_move {doc}
Callback for mouse movements.
