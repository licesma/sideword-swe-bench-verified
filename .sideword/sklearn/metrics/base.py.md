---
style: numpy
---

## <module> {doc}

Common code for all metrics



## <module> {lead}
Authors: Alexandre Gramfort <alexandre.gramfort@inria.fr>
         Mathieu Blondel <mathieu@mblondel.org>
         Olivier Grisel <olivier.grisel@ensta.org>
         Arnaud Joly <a.joly@ulg.ac.be>
         Jochen Wersdorfer <jochen@wersdoerfer.de>
         Lars Buitinck
         Joel Nothman <joel.nothman@gmail.com>
         Noel Dawe <noel@dawe.me>
License: BSD 3 clause

## _average_binary_score {doc}
Average a binary metric for multilabel classification

    Parameters
    ----------
    y_true : array, shape = [n_samples] or [n_samples, n_classes]
        True binary labels in binary label indicators.

    y_score : array, shape = [n_samples] or [n_samples, n_classes]
        Target scores, can either be probability estimates of the positive
        class, confidence values, or binary decisions.

    average : string, [None, 'micro', 'macro' (default), 'samples', 'weighted']
        If ``None``, the scores for each class are returned. Otherwise,
        this determines the type of averaging performed on the data:

        ``'micro'``:
            Calculate metrics globally by considering each element of the label
            indicator matrix as a label.
        ``'macro'``:
            Calculate metrics for each label, and find their unweighted
            mean.  This does not take label imbalance into account.
        ``'weighted'``:
            Calculate metrics for each label, and find their average, weighted
            by support (the number of true instances for each label).
        ``'samples'``:
            Calculate metrics for each instance, and find their average.

        Will be ignored when ``y_true`` is binary.

    sample_weight : array-like of shape = [n_samples], optional
        Sample weights.

    binary_metric : callable, returns shape [n_classes]
        The binary metric function to use.

    Returns
    -------
    score : float or array of shape [n_classes]
        If not ``None``, average the score, else return the score for each
        classes.

    

## _average_binary_score#if:average == "micro"/elif:average == 'samples'/assign:average_weight {lead}
swap average_weight <-> score_weight

## _average_binary_score#if:average is not None {lead}
Average the results
