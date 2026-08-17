---
style: plain
---

## <module> {doc}

=========================================================
SVM-Kernels
=========================================================

Three different types of SVM-Kernels are displayed below.
The polynomial and RBF are especially useful when the
data-points are not linearly separable.




## <module>#import:numpy {lead}
Code source: Gaël Varoquaux
License: BSD 3 clause

## X {lead}
Our dataset and targets

## X#item:(1.3, 0.8) {lead}
--

## fignum {lead}
figure number

## <module>#for:kernel in ("linear", "poly", "rbf") {lead}
fit the model

## <module>#for:kernel in ("linear", "poly", "rbf")/call:plt.figure~1 {lead}
plot the line, the points, and the nearest vectors to the plane

## <module>#for:kernel in ("linear", "poly", "rbf")/assign:Z~2 {lead}
Put the result into a color plot
