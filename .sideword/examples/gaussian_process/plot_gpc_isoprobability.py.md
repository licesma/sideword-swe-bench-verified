---
style: plain
---

## <module> {doc}

=================================================================
Iso-probability lines for Gaussian Processes classification (GPC)
=================================================================

A two-dimensional classification example showing iso-probability lines for
the predicted probabilities.



## <module>#import:numpy {lead}
Author: Vincent Dubourg <vincent.dubourg@gmail.com>
Adapted to GaussianProcessClassifier:
        Jan Hendrik Metzen <jhm@informatik.uni-bremen.de>
License: BSD 3 clause

## lim {lead}
A few constants

## g {doc}
The function to predict (classification will then consist in predicting
    whether g(x) <= 0 or not)

## X {lead}
Design of experiments

## y {lead}
Observations

## kernel {lead}
Instantiate and fit Gaussian Process Model

## res {lead}
Evaluate real function and the predicted probability

## fig {lead}
Plot the probabilistic classification iso-values
