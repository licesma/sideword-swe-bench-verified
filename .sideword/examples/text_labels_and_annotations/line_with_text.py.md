---
style: plain
---

## <module> {doc}

=======================
Artist within an artist
=======================

Override basic methods so an artist can contain another
artist.  In this case, the line contains a Text instance to label it.


## MyLine.text {lead}
we'll update the position when the line data is set

## MyLine.__init__#call:self.text.set_text {lead}
we can't access the label attr until *after* the line is
initiated

## MyLine.set_transform#assign:texttrans {lead}
2 pixel offset

## MyLine.draw#call:super().draw {lead}
draw my label at the end of the line with 2 pixel offset

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module> {post}
\############################################################################

.. admonition:: References

   The use of the following functions, methods, classes and modules is shown
   in this example:

   - `matplotlib.lines`
   - `matplotlib.lines.Line2D`
   - `matplotlib.lines.Line2D.set_data`
   - `matplotlib.artist`
   - `matplotlib.artist.Artist`
   - `matplotlib.artist.Artist.draw`
   - `matplotlib.artist.Artist.set_transform`
   - `matplotlib.text`
   - `matplotlib.text.Text`
   - `matplotlib.text.Text.set_color`
   - `matplotlib.text.Text.set_fontsize`
   - `matplotlib.text.Text.set_position`
   - `matplotlib.axes.Axes.add_line`
   - `matplotlib.transforms`
   - `matplotlib.transforms.Affine2D`
