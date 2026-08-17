---
style: plain
---

## <module> {doc}

================================
Gaussian Mixture Model Selection
================================

This example shows that model selection can be performed with
Gaussian Mixture Models using information-theoretic criteria (BIC).
Model selection concerns both the covariance type
and the number of components in the model.
In that case, AIC also provides the right result (not shown to save time),
but BIC is better suited if the problem is to identify the right model.
Unlike Bayesian procedures, such inferences are prior-free.

In that case, the model with 2 components and full covariance
(which corresponds to the true generative model) is selected.


## n_samples {lead}
Number of samples per component

## <module>#call:np.random.seed {lead}
Generate random sample, two components

## gmm {lead}
Fit a Gaussian mixture with EM

## <module>#call:plt.figure {lead}
Plot the BIC scores

## splot {lead}
Plot the winner

## angle {lead}
Plot an ellipse to show the Gaussian component

## <module>#for:i, (mean, cov, color) in enumerate(zip(clf.means_, clf.covariances_, color_iter))/assign:angle~2 {trail}
convert to degrees
