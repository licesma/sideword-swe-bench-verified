---
style: plain
---

## <module> {doc}

====================================================
Plot multinomial and One-vs-Rest Logistic Regression
====================================================

Plot decision surface of multinomial and One-vs-Rest Logistic Regression.
The hyperplanes corresponding to the three One-vs-Rest (OVR) classifiers
are represented by the dashed lines.



## <module>#import:numpy {lead}
Authors: Tom Dupre la Tour <tom.dupre-la-tour@m4x.org>
License: BSD 3 clause

## centers {lead}
make 3-class dataset for classification

## <module>#for:multi_class in ("multinomial", "ovr")/call:print {lead}
print the training scores

## colors {lead}
Plot also the training points

## <module>#for:multi_class in ("multinomial", "ovr")/assign:xmin, xmax {lead}
Plot the three one-against-all classifiers
