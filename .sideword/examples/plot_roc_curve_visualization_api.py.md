---
style: plain
---

## <module> {doc}

================================
ROC Curve with Visualization API
================================
Scikit-learn defines a simple API for creating visualizations for machine
learning. The key features of this API is to allow for quick plotting and
visual adjustments without recalculation. In this example, we will demonstrate
how to use the visualization API by comparing ROC curves.


## <module>#import:matplotlib.pyplot {lead}
\#############################################################################
Load Data and Train a SVC
-------------------------
First, we load the wine dataset and convert it to a binary classification
problem. Then, we train a support vector classifier on a training dataset.

## svc_disp {lead}
\#############################################################################
Plotting the ROC Curve
----------------------
Next, we plot the ROC curve with a single call to
:func:`sklearn.metrics.plot_roc_curve`. The returned `svc_disp` object allows
us to continue using the already computed ROC curve for the SVC in future
plots.

## rfc {lead}
\#############################################################################
Training a Random Forest and Plotting the ROC Curve
--------------------------------------------------------
We train a random forest classifier and create a plot comparing it to the SVC
ROC curve. Notice how `svc_disp` uses
:func:`~sklearn.metrics.RocCurveDisplay.plot` to plot the SVC ROC curve
without recomputing the values of the roc curve itself. Futhermore, we
pass `alpha=0.8` to the plot functions to adjust the alpha values of the
curves.
