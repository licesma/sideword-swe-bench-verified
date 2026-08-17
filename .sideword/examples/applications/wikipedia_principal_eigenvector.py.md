---
style: plain
---

## <module> {doc}

===============================
Wikipedia principal eigenvector
===============================

A classical way to assert the relative importance of vertices in a
graph is to compute the principal eigenvector of the adjacency matrix
so as to assign to each vertex the values of the components of the first
eigenvector as a centrality score:

    https://en.wikipedia.org/wiki/Eigenvector_centrality

On the graph of webpages and links those values are called the PageRank
scores by Google.

The goal of this example is to analyze the graph of links inside
wikipedia articles to rank articles by relative importance according to
this eigenvector centrality.

The traditional way to compute the principal eigenvector is to use the
power iteration method:

    https://en.wikipedia.org/wiki/Power_iteration

Here the computation is achieved thanks to Martinsson's Randomized SVD
algorithm implemented in scikit-learn.

The graph data is fetched from the DBpedia dumps. DBpedia is an extraction
of the latent structured data of the Wikipedia content.



## <module>#import:bz2 {lead}
Author: Olivier Grisel <olivier.grisel@ensta.org>
License: BSD 3 clause

## redirects_url {lead}
Download data, if not already on disk
-------------------------------------

## index {lead}
Loading the redirect files
--------------------------

## index {doc}
Find the index of an article name after redirect resolution

## short_name {doc}
Remove the < and > URI markers and the common URI prefix

## get_redirects {doc}
Parse the redirections and build a transitively closed map out of it

## get_redirects#call:print~2 {lead}
compute the transitive closure

## get_adjacency_matrix {lead}
Computing the Adjacency matrix
------------------------------

## get_adjacency_matrix {doc}
Extract the adjacency graph as a scipy sparse matrix

    Redirects are resolved first.

    Returns X, the scipy sparse adjacency matrix, redirects as python
    dict from article names to article names and index_map a python dict
    from article names to python int (article indexes).
    

## <module>#assign:X, redirects, index_map {lead}
stop after 5M links to make it possible to work in RAM

## <module>#call:print~1 {lead}
Computing Principal Singular Vector using Randomized SVD
--------------------------------------------------------

## <module>#call:print~3 {lead}
print the names of the wikipedia related strongest components of the
principal singular vector which should be similar to the highest eigenvector

## centrality_scores {lead}
Computing Centrality scores
---------------------------

## centrality_scores {doc}
Power iteration computation of the principal eigenvector

    This method is also known as Google PageRank and the implementation
    is based on the one from the NetworkX project (BSD licensed too)
    with copyrights by:

      Aric Hagberg <hagberg@lanl.gov>
      Dan Schult <dschult@colgate.edu>
      Pieter Swart <swart@lanl.gov>
    

## centrality_scores#assign:scores/arg:n {trail}
initial guess

## centrality_scores#for:i in range(max_iter)/assign:scores_max {lead}
check convergence: normalized l_inf norm
