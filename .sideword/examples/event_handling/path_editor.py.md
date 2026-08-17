---
style: plain
---

## <module> {doc}

===========
Path Editor
===========

Sharing events across GUIs.

This example demonstrates a cross-GUI application using Matplotlib event
handling to interact with and modify objects on the canvas.


## PathInteractor {doc}

    An path editor.

    Key-bindings

      't' toggle vertex markers on and off.  When vertex markers are on,
          you can move them, delete them


    

## PathInteractor.epsilon {trail}
max pixel distance to count as a vertex hit

## PathInteractor._ind {trail}
the active vert

## PathInteractor.pathpatch_changed {doc}
this method is called whenever the pathpatchgon object is called

## PathInteractor.pathpatch_changed#assign:vis {lead}
only copy the artist props to the line (except visibility)

## PathInteractor.pathpatch_changed#call:self.line.set_visible/arg:vis {trail}
don't use the pathpatch visibility state

## PathInteractor.get_ind_under_point {doc}
get the index of the vertex under point if within epsilon tolerance

## PathInteractor.get_ind_under_point#assign:xy {lead}
display coords

## PathInteractor.button_press_callback {doc}
whenever a mouse button is pressed

## PathInteractor.button_release_callback {doc}
whenever a mouse button is released

## PathInteractor.key_press_callback {doc}
whenever a key is pressed

## PathInteractor.motion_notify_callback {doc}
on mouse movement
