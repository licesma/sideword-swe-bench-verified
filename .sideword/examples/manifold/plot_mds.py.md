---
style: plain
---

## <module> {doc}

=========================
Multi-dimensional scaling
=========================

An illustration of the metric and non-metric MDS on generated noisy data.

The reconstructed points using the metric MDS and non metric MDS are slightly
shifted to avoid overlapping.



## <module>#import:numpy {lead}
Author: Nelle Varoquaux <nelle.varoquaux@gmail.com>
License: BSD

## <module>#assign:X_true~3 {lead}
Center the data

## noise {lead}
Add noise to the similarities

## <module>#assign:pos~2 {lead}
Rescale the data

## clf {lead}
Rotate the data

## <module>#assign:start_idx, end_idx {lead}
Plot the edges

## segments {lead}
a sequence of (*line0*, *line1*, *line2*), where::
           linen = (x0, y0), (x1, y1), ... (xm, ym)
