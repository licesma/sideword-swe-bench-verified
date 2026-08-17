---
style: plain
---

## <module> {doc}

=======================
Multiple axes animation
=======================

This example showcases:

- how animation across multiple subplots works,
- using a figure artist in the animation.

Output generate via `matplotlib.animation.Animation.to_jshtml`.


## x {lead}
draw circle with initial point in left Axes

## <module>#assign:sine, {lead}
draw full curve to set view limits in right Axes

## con {lead}
draw connecting line between both graphs

## ani#arg:blit {trail}
blitting can't be used with Figure artists

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.patches.ConnectionPatch`
   - `matplotlib.animation.FuncAnimation`
