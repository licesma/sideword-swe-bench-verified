---
style: plain
---

## <module> {doc}

===============================
Rectangle and ellipse selectors
===============================

Click somewhere, move the mouse, and release the mouse button.
`.RectangleSelector` and `.EllipseSelector` draw a rectangle or an ellipse
from the initial click position to the current mouse position (within the same
axes) until the button is released.  A connected callback receives the click-
and release-events.


## select_callback {doc}

    Callback for line selection.

    *eclick* and *erelease* are the press and release events.
    

## N {trail}
If N is large one can see improvement by using blitting.

## <module>#for:ax, selector_class in zip(axs, [RectangleSelector, EllipseSelector])/call:ax.plot/arg:np.sin(2*np.pi*x)/arg:2*np.pi*x {trail}
plot something

## <module>#for:ax, selector_class in zip(axs, [RectangleSelector, EllipseSelector])/call:selectors.append/arg:selector_class( ax, select_callback, useblit=True, button=[1, 3], minspanx=5, minspany=5, spancoords='pixels', interactive=True)/arg:button/item:1 {trail}
disable middle button

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.widgets.RectangleSelector`
   - `matplotlib.widgets.EllipseSelector`
