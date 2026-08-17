---
style: plain
---

## <module> {doc}

============================
Nearest Neighbors regression
============================

Demonstrate the resolution of a regression problem
using a k-Nearest Neighbor and the interpolation of the
target using both barycenter and constant weights.



## <module>#import:numpy {lead~1}
Author: Alexandre Gramfort <alexandre.gramfort@inria.fr>
        Fabian Pedregosa <fabian.pedregosa@inria.fr>

License: BSD 3 clause (C) INRIA

## <module>#import:numpy {lead~2}
\#############################################################################
Generate sample data

## <module>#assign:y[::5] {lead}
Add noise to targets

## n_neighbors {lead}
\#############################################################################
Fit regression model
