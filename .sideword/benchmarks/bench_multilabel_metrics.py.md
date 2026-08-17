---
style: numpy
---

## <module> {doc}

A comparison of multilabel target formats and metrics over them


## benchmark {doc}
Times metric calculations for a number of inputs

    Parameters
    ----------
    metrics : array-like of callables (1d or 0d)
        The metric functions to time.

    formats : array-like of callables (1d or 0d)
        These may transform a dense indicator matrix into multilabel
        representation.

    samples : array-like of ints (1d or 0d)
        The number of samples to generate as input.

    classes : array-like of ints (1d or 0d)
        The number of classes in the input.

    density : array-like of ints (1d or 0d)
        The density of positive labels in the input.

    n_times : int
        Time calling the metric n_times times.

    Returns
    -------
    array of floats shaped like (metrics, formats, samples, classes, density)
        Time in seconds.
    

## _tabulate {doc}
Prints results by metric and format

    Uses the last ([-1]) value of other fields
    

## _plot {doc}

    Plot the results by metric, format and some other variable given by
    x_label
    
