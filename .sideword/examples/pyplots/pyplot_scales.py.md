---
style: plain
---

## <module> {doc}

=============
Pyplot Scales
=============

Create plots on different scales. Here a linear, a logarithmic, a symmetric
logarithmic and a logit scale are shown. For further examples also see the
:ref:`scales_examples` section of the gallery.


## <module>#import:matplotlib.ticker/item:NullFormatter {trail}
useful for `logit` scale

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## y {lead}
make up some data in the interval ]0, 1[

## <module>#call:plt.figure {lead}
plot with various axes scales

## <module>#call:plt.subplot~1 {lead}
linear

## <module>#call:plt.subplot~2 {lead}
log

## <module>#call:plt.subplot~3 {lead}
symmetric log

## <module>#call:plt.subplot~4 {lead}
logit

## <module>#call:plt.gca().yaxis.set_minor_formatter {lead}
Format the minor tick labels of the y-axis into empty strings with
`NullFormatter`, to avoid cumbering the axis with too many labels.

## <module>#call:plt.subplots_adjust {lead}
Adjust the subplot layout, because the logit one may take more space
than usual, due to y-tick labels like "1 - 10^{-3}"

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
