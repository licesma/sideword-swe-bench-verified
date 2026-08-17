---
style: plain
---

## <module> {doc}

==========================
Non-negative least squares
==========================

In this example, we fit a linear model with positive constraints on the
regression coefficients and compare the estimated coefficients to a classic
linear regression.



## <module>#call:np.random.seed {lead}
Generate some random data

## <module>#assign:true_coef[true_coef < 0] {lead}
Threshold coefficients to render them non-negative

## <module>#assign:y~2 {lead}
Add some noise

## <module>#import:sklearn.model_selection {lead}
Split the data in train set and test set

## <module>#import:sklearn.linear_model {lead}
Fit the Non-Negative least squares.

## reg_ols {lead}
Fit an OLS.

## <module>#assign:fig, ax {lead}
Comparing the regression coefficients between OLS and NNLS, we can observe
they are highly correlated (the dashed line is the identity relation),
but the non-negative constraint shrinks some to 0.
The Non-Negative Least squares inherently yield sparse results.
