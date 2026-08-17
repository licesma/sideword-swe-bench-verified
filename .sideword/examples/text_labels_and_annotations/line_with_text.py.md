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

## MyLine.draw#call:lines.Line2D.draw {lead}
draw my label at the end of the line with 2 pixel offset

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#call:line.text.set_color {lead}
line.text.set_text('line label')

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
