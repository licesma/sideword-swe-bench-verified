---
style: plain
---

## <module> {doc}

=================================================
Pixel importances with a parallel forest of trees
=================================================

This example shows the use of forests of trees to evaluate the importance
of the pixels in an image classification task (faces). The hotter the pixel,
the more important.

The code below also illustrates how the construction and the computation
of the predictions can be parallelized within multiple jobs.


## n_jobs {lead}
Number of cores to use to perform parallel fitting of the forest model

## data {lead}
Load the faces dataset

## mask {trail}
Limit to 5 classes

## <module>#call:print~2 {lead}
Build a forest and compute the pixel importances

## <module>#call:plt.matshow {lead}
Plot pixel importances
