---
style: plain
---

## <module> {doc}

==========
Kernel PCA
==========

This example shows the difference between the Principal Components Analysis
(:class:`~sklearn.decomposition.PCA`) and its kernalized version
(:class:`~sklearn.decomposition.KernelPCA`).

On the one hand, we show that :class:`~sklearn.decomposition.KernelPCA` is able
to find a projection of the data which linearly separates them while it is not the case
with :class:`~sklearn.decomposition.PCA`.

Finally, we show that inverting this projection is an approximation with
:class:`~sklearn.decomposition.KernelPCA`, while it is exact with
:class:`~sklearn.decomposition.PCA`.


## <module>#import:sklearn.datasets {lead~1}
Authors: Mathieu Blondel
         Andreas Mueller
         Guillaume Lemaitre
License: BSD 3 clause

## <module>#import:sklearn.datasets {lead~2}
Projecting data: `PCA` vs. `KernelPCA`
--------------------------------------

In this section, we show the advantages of using a kernel when
projecting data using a Principal Component Analysis (PCA). We create a
dataset made of two nested circles.

## <module>#import:matplotlib.pyplot {lead}
Let's have a quick first look at the generated dataset.

## <module>#import:sklearn.decomposition {lead}
The samples from each class cannot be linearly separated: there is no
straight line that can split the samples of the inner set from the outer
set.

Now, we will use PCA with and without a kernel to see what is the effect of
using such a kernel. The kernel used here is a radial basis function (RBF)
kernel.

## X_reconstructed_pca {lead}
We recall that PCA transforms the data linearly. Intuitively, it means that
the coordinate system will be centered, rescaled on each component
with respected to its variance and finally be rotated.
The obtained data from this transformation is isotropic and can now be
projected on its *principal components*.

Thus, looking at the projection made using PCA (i.e. the middle figure), we
see that there is no change regarding the scaling; indeed the data being two
concentric circles centered in zero, the original data is already isotropic.
However, we can see that the data have been rotated. As a
conclusion, we see that such a projection would not help if define a linear
classifier to distinguish samples from both classes.

Using a kernel allows to make a non-linear projection. Here, by using an RBF
kernel, we expect that the projection will unfold the dataset while keeping
approximately preserving the relative distances of pairs of data points that
are close to one another in the original space.

We observe such behaviour in the figure on the right: the samples of a given
class are closer to each other than the samples from the opposite class,
untangling both sample sets. Now, we can use a linear classifier to separate
the samples from the two classes.

Projecting into the original feature space
------------------------------------------

One particularity to have in mind when using
:class:`~sklearn.decomposition.KernelPCA` is related to the reconstruction
(i.e. the back projection in the original feature space). With
:class:`~sklearn.decomposition.PCA`, the reconstruction will be exact if
`n_components` is the same than the number of original features.
This is the case in this example.

We can investigate if we get the original dataset when back projecting with
:class:`~sklearn.decomposition.KernelPCA`.

## <module> {post}
While we see a perfect reconstruction with
:class:`~sklearn.decomposition.PCA` we observe a different result for
:class:`~sklearn.decomposition.KernelPCA`.

Indeed, :meth:`~sklearn.decomposition.KernelPCA.inverse_transform` cannot
rely on an analytical back-projection and thus an exact reconstruction.
Instead, a :class:`~sklearn.kernel_ridge.KernelRidge` is internally trained
to learn a mapping from the kernalized PCA basis to the original feature
space. This method therefore comes with an approximation introducing small
differences when back projecting in the original feature space.

To improve the reconstruction using
:meth:`~sklearn.decomposition.KernelPCA.inverse_transform`, one can tune
`alpha` in :class:`~sklearn.decomposition.KernelPCA`, the regularization term
which controls the reliance on the training data during the training of
the mapping.
