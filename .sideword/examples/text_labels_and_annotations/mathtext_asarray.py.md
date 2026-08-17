---
style: plain
---

## <module> {doc}

=======================
Convert texts to images
=======================


## text_to_rgba#assign:fig {lead}
To convert a text string to an image, we can:
- draw it on an empty and transparent figure;
- save the figure to a temporary buffer using ``bbox_inches="tight",
  pad_inches=0`` which will pick the correct area to save;
- load the buffer using ``plt.imread``.

(If desired, one can also directly save the image to the filesystem.)

## <module>#call:fig.figimage~1 {lead}
One can then draw such text images to a Figure using `.Figure.figimage`.

## <module>#call:fig.text~1 {lead}
One can also directly draw texts to a figure with positioning
in pixel coordinates by using `.Figure.text` together with
`.transforms.IdentityTransform`.

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.figure.Figure.figimage`
   - `matplotlib.figure.Figure.text`
   - `matplotlib.transforms.IdentityTransform`
   - `matplotlib.image.imread`
