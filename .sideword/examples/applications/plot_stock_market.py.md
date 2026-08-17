---
style: plain
---

## <module> {doc}

=======================================
Visualizing the stock market structure
=======================================

This example employs several unsupervised learning techniques to extract
the stock market structure from variations in historical quotes.

The quantity that we use is the daily variation in quote price: quotes
that are linked tend to fluctuate in relation to each other during a day.


## <module> {lead}
Author: Gael Varoquaux gael.varoquaux@normalesup.org
License: BSD 3 clause

## <module>#import:sys {lead}
Retrieve the data from Internet
-------------------------------

The data is from 2003 - 2008. This is reasonably calm: (not too long ago so
that we get high-tech firms, and before the 2008 crash). This kind of
historical data can be obtained from APIs like the
`data.nasdaq.com <https://data.nasdaq.com/>`_ and
`alphavantage.co <https://www.alphavantage.co/>`_.

## variation {lead}
The daily variations of the quotes are what carry the most information

## <module>#import:sklearn~1 {lead}
.. _stock_market:

Learning a graph structure
--------------------------

We use sparse inverse covariance estimation to find which quotes are
correlated conditionally on the others. Specifically, sparse inverse
covariance gives us a graph, that is a list of connections. For each
symbol, the symbols that it is connected to are those useful to explain
its fluctuations.

## X {lead}
standardize the time series: using correlations rather than covariance
former is more efficient for structure recovery

## <module>#import:sklearn~2 {lead}
Clustering using affinity propagation
-------------------------------------

We use clustering to group together quotes that behave similarly. Here,
amongst the :ref:`various clustering techniques <clustering>` available
in the scikit-learn, we use :ref:`affinity_propagation` as it does
not enforce equal-size clusters, and it can choose automatically the
number of clusters from the data.

Note that this gives us a different indication than the graph, as the
graph reflects conditional relations between variables, while the
clustering reflects marginal properties: variables clustered together can
be considered as having a similar impact at the level of the full stock
market.

## <module>#import:sklearn~3 {lead~1}
Embedding in 2D space
---------------------

For visualization purposes, we need to lay out the different symbols on a
2D canvas. For this we use :ref:`manifold` techniques to retrieve 2D
embedding.
We use a dense eigen_solver to achieve reproducibility (arpack is initiated
with the random vectors that we don't control). In addition, we use a large
number of neighbors to capture the large-scale structure.

## <module>#import:sklearn~3 {lead~2}
Finding a low-dimension embedding for visualization: find the best position of
the nodes (the stocks) on a 2D plane

## <module>#import:matplotlib.pyplot {lead}
Visualization
-------------

The output of the 3 models are combined in a 2D graph where nodes
represents the stocks and edges the:

- cluster labels are used to define the color of the nodes
- the sparse covariance model is used to display the strength of the edges
- the 2D embedding is used to position the nodes in the plan

This example has a fair amount of visualization-related code, as
visualization is crucial here to display the graph. One of the challenge
is to position the labels minimizing overlap. For this we use an
heuristic based on the direction of the nearest neighbor along each
axis.

## partial_correlations {lead}
Plot the graph of partial correlations

## <module>#call:plt.scatter {lead}
Plot the nodes using the coordinates of our embedding

## <module>#assign:start_idx, end_idx {lead}
Plot the edges

## segments {lead}
a sequence of (*line0*, *line1*, *line2*), where::
           linen = (x0, y0), (x1, y1), ... (xm, ym)

## <module>#for:index, (name, label, (x, y)) in enumerate(zip(names, labels, embedding.T)) {lead}
Add a label to each node. The challenge here is that we want to
position the labels to avoid overlap with other labels
