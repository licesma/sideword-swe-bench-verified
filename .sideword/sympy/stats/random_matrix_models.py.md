---
style: plain
---

## RandomMatrixEnsembleModel {doc}

    Base class for random matrix ensembles.
    It acts as an umbrella and contains
    the methods common to all the ensembles
    defined in sympy.stats.random_matrix_models.
    

## GaussianEnsembleModel {doc}

    Abstract class for Gaussian ensembles.
    Contains the properties common to all the
    gaussian ensembles.

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Random_matrix#Gaussian_ensembles
    .. [2] https://arxiv.org/pdf/1712.07903.pdf
    

## GaussianEnsembleModel._compute_normalization_constant {doc}

        Helper function for computing normalization
        constant for joint probability density of eigen
        values of Gaussian ensembles.

        References
        ==========

        .. [1] https://en.wikipedia.org/wiki/Selberg_integral#Mehta's_integral
        

## GaussianEnsembleModel._compute_joint_eigen_distribution {doc}

        Helper function for computing the joint
        probability distribution of eigen values
        of the random matrix.
        

## CircularEnsembleModel {doc}

    Abstract class for Circular ensembles.
    Contains the properties and methods
    common to all the circular ensembles.

    References
    ==========

    .. [1] https://en.wikipedia.org/wiki/Circular_ensemble
    

## CircularEnsembleModel.density#raise:NotImplementedError {lead}
TODO : Add support for Lie groups(as extensions of sympy.diffgeom)
       and define measures on them

## CircularEnsembleModel._compute_joint_eigen_distribution {doc}

        Helper function to compute the joint distribution of phases
        of the complex eigen values of matrices belonging to any
        circular ensembles.
        
