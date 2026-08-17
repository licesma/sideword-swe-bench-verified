---
style: plain
---

## <module> {doc}

========================================
Plot multi-class SGD on the iris dataset
========================================

Plot decision surface of multi-class SGD on iris dataset.
The hyperplanes corresponding to the three one-versus-all (OVA) classifiers
are represented by the dashed lines.



## iris {lead}
import some data to play with

## X {lead}
we only take the first two features. We could
avoid this ugly slicing by using a two-dim dataset

## idx {lead}
shuffle

## mean {lead}
standardize

## <module>#for:i, color in zip(clf.classes_, colors)~1 {lead}
Plot also the training points

## <module>#assign:xmin, xmax {lead}
Plot the three one-against-all classifiers
