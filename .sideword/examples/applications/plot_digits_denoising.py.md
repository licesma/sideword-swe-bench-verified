---
style: plain
---

## <module> {doc}

================================
Image denoising using kernel PCA
================================

This example shows how to use :class:`~sklearn.decomposition.KernelPCA` to
denoise images. In short, we take advantage of the approximation function
learned during `fit` to reconstruct the original image.

We will compare the results with an exact reconstruction using
:class:`~sklearn.decomposition.PCA`.

We will use USPS digits dataset to reproduce presented in Sect. 4 of [1]_.

.. topic:: References

   .. [1] `Bakır, Gökhan H., Jason Weston, and Bernhard Schölkopf.
      "Learning to find pre-images."
      Advances in neural information processing systems 16 (2004): 449-456.
      <https://papers.nips.cc/paper/2003/file/ac1ad983e08ad3304a97e147f522747e-Paper.pdf>`_



## <module>#import:numpy {lead~1}
Authors: Guillaume Lemaitre <guillaume.lemaitre@inria.fr>
Licence: BSD 3 clause

## <module>#import:numpy {lead~2}
Load the dataset via OpenML
---------------------------

The USPS digits datasets is available in OpenML. We use
:func:`~sklearn.datasets.fetch_openml` to get this dataset. In addition, we
normalize the dataset such that all pixel values are in the range (0, 1).

## <module>#assign:X_train, X_test, y_train, y_test {lead}
The idea will be to learn a PCA basis (with and without a kernel) on
noisy images and then use these models to reconstruct and denoise these
images.

Thus, we split our dataset into a training and testing set composed of 1,000
samples for the training and 100 samples for testing. These images are
noise-free and we will use them to evaluate the efficiency of the denoising
approaches. In addition, we create a copy of the original dataset and add a
Gaussian noise.

The idea of this application, is to show that we can denoise corrupted images
by learning a PCA basis on some uncorrupted images. We will use both a PCA
and a kernel-based PCA to solve this problem.

## <module>#import:matplotlib.pyplot {lead}
In addition, we will create a helper function to qualitatively assess the
image reconstruction by plotting the test images.

## plot_digits {doc}
Small helper function to plot 100 digits.

## <module>#call:plot_digits~1 {lead}
In addition, we will use the mean squared error (MSE) to quantitatively
assess the image reconstruction.

Let's first have a look to see the difference between noise-free and noisy
images. We will check the test set in this regard.

## <module>#import:sklearn.decomposition {lead}
Learn the `PCA` basis
---------------------

We can now learn our PCA basis using both a linear PCA and a kernel PCA that
uses a radial basis function (RBF) kernel.

## X_reconstructed_kernel_pca {lead}
Reconstruct and denoise test images
-----------------------------------

Now, we can transform and reconstruct the noisy test set. Since we used less
components than the number of original features, we will get an approximation
of the original set. Indeed, by dropping the components explaining variance
in PCA the least, we hope to remove noise. Similar thinking happens in kernel
PCA; however, we expect a better reconstruction because we use a non-linear
kernel to learn the PCA basis and a kernel ridge to learn the mapping
function.

## <module> {post}
PCA has a lower MSE than kernel PCA. However, the qualitative analysis might
not favor PCA instead of kernel PCA. We observe that kernel PCA is able to
remove background noise and provide a smoother image.

However, it should be noted that the results of the denoising with kernel PCA
will depend of the parameters `n_components`, `gamma`, and `alpha`.
