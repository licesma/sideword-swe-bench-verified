---
style: plain
---

## <module> {doc}

================================================================
Biclustering documents with the Spectral Co-clustering algorithm
================================================================

This example demonstrates the Spectral Co-clustering algorithm on the
twenty newsgroups dataset. The 'comp.os.ms-windows.misc' category is
excluded because it contains many posts containing nothing but data.

The TF-IDF vectorized posts form a word frequency matrix, which is
then biclustered using Dhillon's Spectral Co-Clustering algorithm. The
resulting document-word biclusters indicate subsets words used more
often in those subsets documents.

For a few of the best biclusters, its most common document categories
and its ten most important words get printed. The best biclusters are
determined by their normalized cut. The best words are determined by
comparing their sums inside and outside the bicluster.

For comparison, the documents are also clustered using
MiniBatchKMeans. The document clusters derived from the biclusters
achieve a better V-measure than clusters found by MiniBatchKMeans.



## number_normalizer {doc}
 Map all numeric tokens to a placeholder.

    For many applications, tokens that begin with a number are not directly
    useful, but the fact that such a token exists can be relevant.  By applying
    this form of dimensionality reduction, some methods may perform better.
    

## categories {lead}
exclude 'comp.os.ms-windows.misc'

## bicluster_ncut#assign:weight {lead}
Note: the following is identical to X[rows[:, np.newaxis],
cols].sum() but much faster in scipy <= 0.16

## most_common {doc}
Items of a defaultdict(int) with the highest values.

    Like Counter.most_common in Python >=2.7.
    

## counter {lead}
categories

## out_of_cluster_docs {lead}
words
