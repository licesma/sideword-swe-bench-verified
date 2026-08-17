---
style: plain
---

## <module> {doc}

Agglomerative clustering with different metrics
===============================================

Demonstrates the effect of different metrics on the hierarchical clustering.

The example is engineered to show the effect of the choice of different
metrics. It is applied to waveforms, which can be seen as
high-dimensional vector. Indeed, the difference between metrics is
usually more pronounced in high dimension (in particular for euclidean
and cityblock).

We generate data from three groups of waveforms. Two of the waveforms
(waveform 1 and waveform 2) are proportional one to the other. The cosine
distance is invariant to a scaling of the data, as a result, it cannot
distinguish these two waveforms. Thus even with no noise, clustering
using this distance will not separate out waveform 1 and 2.

We add observation noise to these waveforms. We generate very sparse
noise: only 6% of the time points contain noise. As a result, the
l1 norm of this noise (ie "cityblock" distance) is much smaller than it's
l2 norm ("euclidean" distance). This can be seen on the inter-class
distance matrices: the values on the diagonal, that characterize the
spread of the class, are much bigger for the Euclidean distance than for
the cityblock distance.

When we apply clustering to the data, we find that the clustering
reflects what was in the distance matrices. Indeed, for the Euclidean
distance, the classes are ill-separated because of the noise, and thus
the clustering does not separate the waveforms. For the cityblock
distance, the separation is good and the waveform classes are recovered.
Finally, the cosine distance does not separate at all waveform 1 and 2,
thus the clustering puts them in the same cluster.



## <module>#import:matplotlib.pyplot {lead}
Author: Gael Varoquaux
License: BSD 3-Clause or CC-0

## n_features {lead}
Generate waveform data

## <module>#for:i, (phi, a) in enumerate([(0.5, 0.15), (0.5, 0.6), (0.3, 0.2)])/for:_ in range(30)/assign:additional_noise[np.abs(additional_noise) < 0.997] {lead}
Make the noise sparse

## <module>#call:plt.figure {lead}
Plot the ground-truth labelling

## <module>#for:index, metric in enumerate(["cosine", "euclidean", "cityblock"])~1 {lead}
Plot the distances

## <module>#for:index, metric in enumerate(["cosine", "euclidean", "cityblock"])~2 {lead}
Plot clustering results
