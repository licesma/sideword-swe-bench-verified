---
style: plain
---

## <module> {doc}

===========================================================
Plot class probabilities calculated by the VotingClassifier
===========================================================

Plot the class probabilities of the first sample in a toy dataset
predicted by three different classifiers and averaged by the
`VotingClassifier`.

First, three examplary classifiers are initialized (`LogisticRegression`,
`GaussianNB`, and `RandomForestClassifier`) and used to initialize a
soft-voting `VotingClassifier` with weights `[1, 1, 5]`, which means that
the predicted probabilities of the `RandomForestClassifier` count 5 times
as much as the weights of the other classifiers when the averaged probability
is calculated.

To visualize the probability weighting, we fit each classifier on the training
set and plot the predicted class probabilities for the first sample in this
example dataset.



## probas {lead}
predict class probabilities for all classifiers

## class1_1 {lead}
get class probabilities for the first sample in the dataset

## N {lead}
plotting

## N {trail}
number of groups

## ind#arg:N {trail}
group positions

## width {trail}
bar width

## p1 {lead}
bars for classifier 1-3

## p3 {lead}
bars for VotingClassifier

## <module>#call:plt.axvline {lead}
plot annotations
