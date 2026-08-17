---
style: plain
---

## <module> {doc}

===========
Poly Editor
===========

This is an example to show how to build cross-GUI applications using
Matplotlib event handling to interact with objects on the canvas.


## dist {doc}

    Return the distance between two points.
    

## dist_point_to_segment {doc}

    Get the distance of a point to a segment.
      *p*, *s0*, *s1* are *xy* sequences
    This algorithm from
    http://geomalgorithms.com/a02-_lines.html
    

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

## PolygonInteractor.draw_callback#call:self.ax.draw_artist~2/arg:self.line {post}
do not need to blit here, this will fire before the screen is
updated

## PolygonInteractor.poly_changed {doc}
this method is called whenever the polygon object is called

## PolygonInteractor.poly_changed#assign:vis {lead}
only copy the artist props to the line (except visibility)

## PolygonInteractor.poly_changed#call:self.line.set_visible/arg:vis {trail}
don't use the poly visibility state

## PolygonInteractor.get_ind_under_point {doc}
get the index of the vertex under point if within epsilon tolerance

## PolygonInteractor.get_ind_under_point#assign:xy {lead}
display coords

## PolygonInteractor.button_press_callback {doc}
whenever a mouse button is pressed

## PolygonInteractor.button_release_callback {doc}
whenever a mouse button is released

## PolygonInteractor.key_press_callback {doc}
whenever a key is pressed

## PolygonInteractor.key_press_callback#if:event.key == 't'/elif:event.key == 'i'/assign:p/item:event.x {trail}
display coords

## PolygonInteractor.motion_notify_callback {doc}
on mouse movement
