---
style: plain
---

## <module> {doc}

=====================================
Plot the support vectors in LinearSVC
=====================================

Unlike SVC (based on LIBSVM), LinearSVC (based on LIBLINEAR) does not provide
the support vectors. This example demonstrates how to obtain the support
vectors in LinearSVC.



## clf {lead}
"hinge" is the standard SVM loss

## decision_function {lead}
obtain the support vectors through the decision function

## support_vector_indices {lead}
we can also calculate the decision function manually
decision_function = np.dot(X, clf.coef_[0]) + clf.intercept_[0]
The support vectors are the samples that lie within the margin
boundaries, whose size is conventionally constrained to 1
