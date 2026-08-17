---
style: plain
---

## <module> {doc}

===========
Path editor
===========

Sharing events across GUIs.

This example demonstrates a cross-GUI application using Matplotlib event
handling to interact with and modify objects on the canvas.

.. note::
    This example exercises the interactive capabilities of Matplotlib, and this
    will not appear in the static documentation. Please run this code on your
    machine to see the interactivity.

    You can copy and paste individual parts, or download the entire example
    using the link at the bottom of the page.


## PathInteractor {doc}

    A path editor.

    Press 't' to toggle vertex markers on and off.  When vertex markers are on,
    they can be dragged with the mouse.
    

## PathInteractor.epsilon {trail}
max pixel distance to count as a vertex hit

## PathInteractor._ind {trail}
the active vertex

## PathInteractor.get_ind_under_point {doc}

        Return the index of the point closest to the event position or *None*
        if no point is within ``self.epsilon`` to the event position.
        

## PathInteractor.get_ind_under_point#assign:xyt/arg:xy {trail}
to display coords

## PathInteractor.on_draw {doc}
Callback for draws.

## PathInteractor.on_button_press {doc}
Callback for mouse button presses.

## PathInteractor.on_button_release {doc}
Callback for mouse button releases.

## PathInteractor.on_key_press {doc}
Callback for key presses.

## PathInteractor.on_mouse_move {doc}
Callback for mouse movements.
