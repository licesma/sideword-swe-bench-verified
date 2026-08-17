---
style: plain
---

## <module> {doc}

=================================================================
Test with permutations the significance of a classification score
=================================================================

In order to test if a classification score is significative a technique
in repeating the classification procedure after randomizing, permuting,
the labels. The p-value is then given by the percentage of runs for
which the score obtained is greater than the classification score
obtained in the first place.



## <module>#call:print~1 {lead}
Author:  Alexandre Gramfort <alexandre.gramfort@inria.fr>
License: BSD 3 clause

## iris {lead}
\#############################################################################
Loading a dataset

## random {lead}
Some noisy data not correlated

## <module>#assign:X~2 {lead}
Add noisy data to the informative features for make the task harder

## <module>#call:plt.hist {lead}
\#############################################################################
View histogram of permutation scores

## <module>#call:plt.plot~1 {lead}
BUG: vlines(..., linestyle='--') fails on older versions of matplotlib
plt.vlines(score, ylim[0], ylim[1], linestyle='--',
         color='g', linewidth=3, label='Classification Score'
         ' (pvalue %s)' % pvalue)
plt.vlines(1.0 / n_classes, ylim[0], ylim[1], linestyle='--',
         color='k', linewidth=3, label='Luck')
