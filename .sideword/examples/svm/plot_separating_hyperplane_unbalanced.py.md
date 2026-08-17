---
style: plain
---

## <module> {doc}

=================================================
SVM: Separating hyperplane for unbalanced classes
=================================================

Find the optimal separating hyperplane using an SVC for classes that
are unbalanced.

We first find the separating plane with a plain SVC and then plot
(dashed) the separating hyperplane with automatically correction for
unbalanced classes.

.. currentmodule:: sklearn.linear_model

.. note::

    This example will also work by replacing ``SVC(kernel="linear")``
    with ``SGDClassifier(loss="hinge")``. Setting the ``loss`` parameter
    of the :class:`SGDClassifier` equal to ``hinge`` will yield behaviour
    such as that of a SVC with a linear kernel.

    For example try instead of the ``SVC``::

        clf = SGDClassifier(n_iter=100, alpha=0.01)



## rng {lead}
we create clusters with 1000 and 100 points

## clf {lead}
fit the model and get the separating hyperplane

## wclf {lead}
fit the model and get the separating hyperplane using weighted classes

## <module>#call:plt.scatter {lead}
plot separating hyperplanes and samples

## ax {lead}
plot the decision functions for both classifiers

## xx {lead}
create grid to evaluate model

## Z {lead}
get the separating hyperplane

## a {lead}
plot decision boundary and margins

## <module>#assign:Z~2 {lead}
get the separating hyperplane for weighted classes

## b {lead}
plot decision boundary and margins for weighted classes
