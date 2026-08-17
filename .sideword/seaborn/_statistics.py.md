---
style: plain
---

## <module> {doc}
Statistical transformations for visualization.

This module is currently private, but is being written to eventually form part
of the public API.

The classes should behave roughly in the style of scikit-learn.

- All data-independent parameters should be passed to the class constructor.
- Each class should implement a default transformation that is exposed through
  __call__. These are currently written for vector arguments, but I think
  consuming a whole `plot_data` DataFrame and return it with transformed
  variables would make more sense.
- Some class have data-dependent preprocessing that should be cached and used
  multiple times (think defining histogram bins off all data and then counting
  observations within each bin multiple times per data subsets). These currently
  have unique names, but it would be good to have a common name. Not quite
  `fit`, but something similar.
- Alternatively, the transform interface could take some information about grouping
  variables and do a groupby internally.
- Some classes should define alternate transforms that might make the most sense
  with a different function. For example, KDE usually evaluates the distribution
  on a regular grid, but it would be useful for it to transform at the actual
  datapoints. Then again, this could be controlled by a parameter at  the time of
  class instantiation.



## KDE {doc}
Univariate and bivariate kernel density estimator.

## KDE._define_support_grid {doc}
Create the grid of evaluation points depending for vector x.

## KDE._define_support_univariate {doc}
Create a 1D grid of evaluation points.

## KDE._define_support_bivariate {doc}
Create a 2D grid of evaluation points.

## KDE.define_support {doc}
Create the evaluation grid for a given data set.

## KDE._fit {doc}
Fit the scipy kde while adding bw_adjust logic and version check.

## KDE._eval_univariate {doc}
Fit and evaluate a univariate on univariate data.

## KDE._eval_bivariate {doc}
Fit and evaluate a univariate on bivariate data.

## KDE.__call__ {doc}
Fit and evaluate on univariate or bivariate data.

## Histogram {lead}
Note: we no longer use this for univariate histograms in histplot,
preferring _stats.Hist. We'll deprecate this once we have a bivariate Stat class.

## Histogram {doc}
Univariate and bivariate histogram estimator.

## Histogram._define_bin_edges {doc}
Inner function that takes bin parameters as arguments.

## Histogram._define_bin_edges#if:discrete/elif:binwidth is not None/if:bin_edges.max() < stop or len(bin_edges) < 2 {lead}
Handle roundoff error (maybe there is a less clumsy way?)

## Histogram.define_bin_params {doc}
Given data, return numpy.histogram parameters to define bins.

## Histogram.define_bin_params#if:x2 is None/else/for:i, x in enumerate([x1, x2])/assign:bins {lead}
Resolve out whether bin parameters are shared
or specific to each variable

## Histogram.define_bin_params#if:x2 is None/else/for:i, x in enumerate([x1, x2])/call:bin_edges.append {lead}
Define the bins for this variable

## Histogram._eval_bivariate {doc}
Inner function for histogram of two variables.

## Histogram._eval_univariate {doc}
Inner function for histogram of one variable.

## Histogram.__call__ {doc}
Count the occurrences in each bin, maybe normalize.

## ECDF {doc}
Univariate empirical cumulative distribution estimator.

## ECDF._eval_bivariate {doc}
Inner function for ECDF of two variables.

## ECDF._eval_univariate {doc}
Inner function for ECDF of one variable.

## ECDF.__call__ {doc}
Return proportion or count of observations below each sorted datapoint.

## EstimateAggregator.__call__ {doc}
Aggregate over `var` column of `data` with estimate and error interval.

## EstimateAggregator.__call__#if:callable(self.estimator)/assign:estimate {lead}
You would think we could pass to vals.agg, and yet:
https://github.com/mwaskom/seaborn/issues/2943

## EstimateAggregator.__call__#if:self.error_method is None {lead}
Options that produce no error bars

## EstimateAggregator.__call__#if:self.error_method is None/elif:callable(self.error_method) {lead}
Generic errorbars from user-supplied function

## EstimateAggregator.__call__#if:self.error_method is None/elif:self.error_method == "sd" {lead}
Parametric options

## EstimateAggregator.__call__#if:self.error_method is None/elif:self.error_method == "pi" {lead}
Nonparametric options

## _percentile_interval {doc}
Return a percentile interval from data of a given width.

## _validate_errorbar_arg {doc}
Check type and value of errorbar argument and assign default level.
