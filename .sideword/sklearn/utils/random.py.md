---
style: numpy
---

## <module>#import:numpy {lead}
Author: Hamzeh Alsalhi <ha258@cornell.edu>

License: BSD 3 clause

## _random_choice_csc {doc}
Generate a sparse random matrix given column class distributions

    Parameters
    ----------
    n_samples : int,
        Number of samples to draw in each column.

    classes : list of size n_outputs of arrays of size (n_classes,)
        List of classes for each column.

    class_probability : list of size n_outputs of arrays of \
        shape (n_classes,), default=None
        Class distribution of each column. If None, uniform distribution is
        assumed.

    random_state : int, RandomState instance or None, default=None
        Controls the randomness of the sampled classes.
        See :term:`Glossary <random_state>`.

    Returns
    -------
    random_matrix : sparse csc matrix of size (n_samples, n_outputs)

    

## _random_choice_csc#for:j in range(len(classes))/if:class_probability is None {lead}
use uniform distribution if no class_probability is given

## _random_choice_csc#for:j in range(len(classes))/if:0 not in classes[j] {lead}
If 0 is not present in the classes insert it with a probability 0.0

## _random_choice_csc#for:j in range(len(classes))/assign:rng {lead}
If there are nonzero classes choose randomly using class_probability

## _random_choice_csc#for:j in range(len(classes))/if:classes[j].shape[0] > 1/assign:classes_j_nonzero {lead}
Normalize probabilities for the nonzero elements
