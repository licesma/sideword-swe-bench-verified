---
style: plain
---

## <module> {doc}

=========================================================
Linear Regression Example
=========================================================
This example uses the only the first feature of the `diabetes` dataset, in
order to illustrate a two-dimensional plot of this regression technique. The
straight line can be seen in the plot, showing how linear regression attempts
to draw a straight line that will best minimize the residual sum of squares
between the observed responses in the dataset, and the responses predicted by
the linear approximation.

The coefficients, the residual sum of squares and the coefficient
of determination are also calculated.



## <module>#import:matplotlib.pyplot {lead}
Code source: Jaques Grobler
License: BSD 3 clause

## <module>#assign:diabetes_X, diabetes_y {lead}
Load the diabetes dataset

## diabetes_X {lead}
Use only one feature

## diabetes_X_train {lead}
Split the data into training/testing sets

## diabetes_y_train {lead}
Split the targets into training/testing sets

## regr {lead}
Create linear regression object

## <module>#call:regr.fit {lead}
Train the model using the training sets

## diabetes_y_pred {lead}
Make predictions using the testing set

## <module>#call:print~2 {lead}
The coefficients

## <module>#call:print~3 {lead}
The mean squared error

## <module>#call:print~4 {lead}
The coefficient of determination: 1 is perfect prediction

## <module>#call:plt.scatter {lead}
Plot outputs
