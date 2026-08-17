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

## h {trail}
step size in the mesh

## <module>#assign:x_min, x_max {lead}
create a mesh to plot in

## Z {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#assign:Z~2 {lead}
Put the result into a color plot

## <module>#for:i, color in zip(clf.classes_, colors)~1 {lead}
Plot also the training points

## <module>#assign:xmin, xmax {lead}
Plot the three one-against-all classifiers
