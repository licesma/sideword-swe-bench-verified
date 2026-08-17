---
style: plain
---

## <module> {doc}

==================
ggplot style sheet
==================

This example demonstrates the "ggplot" style, which adjusts the style to
emulate ggplot_ (a popular plotting package for R_).

These settings were shamelessly stolen from [1]_ (with permission).

.. [1] https://web.archive.org/web/20111215111010/http://www.huyng.com/archives/sane-color-scheme-for-matplotlib/691/

.. _ggplot: https://ggplot2.tidyverse.org/
.. _R: https://www.r-project.org/



## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#assign:x, y {lead}
scatter plot (Note: `plt.scatter` doesn't use default colors)

## L {lead}
sinusoidal lines with colors from default color cycle

## <module>#assign:x~2 {lead}
bar graphs

## <module>#for:i, color in enumerate(plt.rcParams['axes.prop_cycle']) {lead}
circles with colors from default color cycle
