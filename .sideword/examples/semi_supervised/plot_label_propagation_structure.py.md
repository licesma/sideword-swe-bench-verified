---
style: plain
---

## <module> {doc}

==============================================
Label Propagation learning a complex structure
==============================================

Example of LabelPropagation learning a complex internal structure
to demonstrate "manifold learning". The outer circle should be
labeled "red" and the inner circle "blue". Because both label groups
lie inside their own distinct shape, we can see that the labels
propagate correctly around the circle.



## <module> {lead}
Authors: Clay Woolam <clay@woolam.org>
         Andreas Mueller <amueller@ais.uni-bonn.de>
License: BSD

## <module>#import:numpy {lead}
We generate a dataset with two concentric circles. In addition, a label
is associated with each sample of the dataset that is: 0 (belonging to
the outer circle), 1 (belonging to the inner circle), and -1 (unknown).
Here, all labels but two are tagged as unknown.

## <module>#import:matplotlib.pyplot {lead}
Plot raw data

## <module>#import:sklearn.semi_supervised {lead}

The aim of :class:`~sklearn.semi_supervised.LabelSpreading` is to associate
a label to sample where the label is initially unknown.

## output_labels {lead}
Now, we can check which labels have been associated with each sample
when the label was unknown.
