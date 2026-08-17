---
style: numpy
---

## <module> {doc}

=======================================
Visualizing the stock market structure
=======================================

This example employs several unsupervised learning techniques to extract
the stock market structure from variations in historical quotes.

The quantity that we use is the daily variation in quote price: quotes
that are linked tend to cofluctuate during a day.

.. _stock_market:

Learning a graph structure
--------------------------

We use sparse inverse covariance estimation to find which quotes are
correlated conditionally on the others. Specifically, sparse inverse
covariance gives us a graph, that is a list of connection. For each
symbol, the symbols that it is connected too are those useful to explain
its fluctuations.

Clustering
----------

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

Embedding in 2D space
---------------------

For visualization purposes, we need to lay out the different symbols on a
2D canvas. For this we use :ref:`manifold` techniques to retrieve 2D
embedding.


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


## <module>#import:sys {lead}
Author: Gael Varoquaux gael.varoquaux@normalesup.org
License: BSD 3 clause

## retry {doc}
Wrapper function to retry function calls in case of exceptions

## quotes_historical_google {doc}
Get the historical data from Google finance.

    Parameters
    ----------
    symbol : str
        Ticker symbol to query for, for example ``"DELL"``.
    start_date : datetime.datetime
        Start date.
    end_date : datetime.datetime
        End date.

    Returns
    -------
    X : array
        The columns are ``date`` -- date, ``open``, ``high``,
        ``low``, ``close`` and ``volume`` of type float.
    

## start_date {lead~1}
\#############################################################################
Retrieve the data from Internet

## start_date {lead~2}
Choose a time period reasonably calm (not too long ago so that we get
high-tech firms, and before the 2008 crash)

## quotes {lead}
retry is used because quotes_historical_google can temporarily fail
for various reasons (e.g. empty result from Google API).

## variation {lead}
The daily variations of the quotes are what carry most information

## edge_model {lead}
\#############################################################################
Learn a graphical structure from the correlations

## X {lead}
standardize the time series: using correlations rather than covariance
is more efficient for structure recovery

## <module>#assign:_, labels {lead}
\#############################################################################
Cluster using affinity propagation

## node_position_model {lead~1}
\#############################################################################
Find a low-dimension embedding for visualization: find the best position of
the nodes (the stocks) on a 2D plane

## node_position_model {lead~2}
We use a dense eigen_solver to achieve reproducibility (arpack is
initiated with random vectors that we don't control). In addition, we
use a large number of neighbors to capture the large-scale structure.

## <module>#call:plt.figure {lead}
\#############################################################################
Visualization

## partial_correlations {lead}
Display a graph of the partial correlations

## <module>#call:plt.scatter {lead}
Plot the nodes using the coordinates of our embedding

## <module>#assign:start_idx, end_idx {lead}
Plot the edges

## segments {lead}
a sequence of (*line0*, *line1*, *line2*), where::
           linen = (x0, y0), (x1, y1), ... (xm, ym)

## <module>#for:index, (name, label, (x, y)) in enumerate( zip(names, labels, embedding.T)) {lead}
Add a label to each node. The challenge here is that we want to
position the labels to avoid overlap with other labels
