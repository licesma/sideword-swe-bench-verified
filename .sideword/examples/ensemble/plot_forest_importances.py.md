---
style: plain
---

## <module> {doc}

=========================================
Feature importances with forests of trees
=========================================

This examples shows the use of forests of trees to evaluate the importance of
features on an artificial classification task. The red bars are the feature
importances of the forest, along with their inter-trees variability.

As expected, the plot suggests that 3 features are informative, while the
remaining are not.


## <module>#assign:X, y {lead}
Build a classification task using 3 informative features

## forest {lead}
Build a forest and compute the feature importances

## <module>#call:print~2 {lead}
Print the feature ranking

## <module>#call:plt.figure {lead}
Plot the feature importances of the forest
