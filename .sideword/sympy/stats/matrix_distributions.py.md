---
style: plain
---

## MatrixPSpace {lead}
\###############################################################################
------------------------Matrix Probability Space------------------------------#
\###############################################################################

## MatrixPSpace {doc}

    Represents probability space for
    Matrix Distributions.
    

## MatrixPSpace.sample {doc}

        Internal sample method

        Returns dictionary mapping RandomMatrixSymbol to realization value.
        

## SampleMatrixScipy {doc}
Returns the sample from scipy of the given distribution

## SampleMatrixScipy._sample_scipy {doc}
Sample from SciPy.

## SampleMatrixNumpy {doc}
Returns the sample from numpy of the given distribution

## SampleMatrixNumpy.__new__ {lead}
\## TODO: Add tests after adding matrix distributions in numpy_rv_map

## SampleMatrixNumpy._sample_numpy {doc}
Sample from NumPy.

## SampleMatrixPymc {doc}
Returns the sample from pymc3 of the given distribution

## SampleMatrixPymc._sample_pymc3 {doc}
Sample from PyMC3.

## MatrixDistribution {lead}
\###############################################################################
-------------------------Matrix Distribution----------------------------------#
\###############################################################################

## MatrixDistribution {doc}

    Abstract class for Matrix Distribution.
    

## MatrixDistribution.sample {doc}

        Internal sample method

        Returns dictionary mapping RandomSymbol to realization value.
        

## MatrixGammaDistribution {lead~1}
\###############################################################################
------------------------Matrix Distribution Types-----------------------------#
\###############################################################################

## MatrixGammaDistribution {lead~2}
-------------------------------------------------------------------------------
Matrix Gamma distribution ----------------------------------------------------

## WishartDistribution {lead}
-------------------------------------------------------------------------------
Wishart Distribution ---------------------------------------------------------

## MatrixNormalDistribution {lead}
-------------------------------------------------------------------------------
Matrix Normal distribution ---------------------------------------------------

## MatrixStudentTDistribution {lead}
-------------------------------------------------------------------------------
Matrix Student's T distribution ---------------------------------------------------
