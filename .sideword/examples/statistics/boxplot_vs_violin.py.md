---
style: plain
---

## <module> {doc}

===================================
Box plot vs. violin plot comparison
===================================

Note that although violin plots are closely related to Tukey's (1977)
box plots, they add useful information such as the distribution of the
sample data (density trace).

By default, box plots show data points outside 1.5 * the inter-quartile
range as outliers above or below the whiskers whereas violin plots show
the whole range of the data.

A good general reference on boxplots and their history can be found
here: http://vita.had.co.nz/papers/boxplots.pdf

Violin plots require matplotlib >= 1.4.

For more information on violin plots, the scikit-learn docs have a great
section: http://scikit-learn.org/stable/modules/density.html


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## all_data {lead}
generate some random test data

## <module>#call:axes[0].violinplot {lead}
plot violin plot

## <module>#call:axes[1].boxplot {lead}
plot box plot

## <module>#for:ax in axes {lead}
adding horizontal grid lines

## <module>#call:plt.setp {lead}
add x-tick labels
