---
style: plain
---

## <module> {lead}
Authors: Mathew Kallada, Andreas Mueller
License: BSD 3 clause

## <module> {doc}

=========================================
Plot Hierarchical Clustering Dendrogram
=========================================
This example plots the corresponding dendrogram of a hierarchical clustering
using AgglomerativeClustering and the dendrogram method available in scipy.



## plot_dendrogram#param:model {post}
Create linkage matrix and then plot the dendrogram

## plot_dendrogram#assign:counts {lead}
create the counts of samples under each node

## plot_dendrogram#for:i, merge in enumerate(model.children_)/for:child_idx in merge/if:child_idx < n_samples/assign:current_count {trail}
leaf node

## plot_dendrogram#call:dendrogram {lead}
Plot the corresponding dendrogram

## model {lead}
setting distance_threshold=0 ensures we compute the full tree.

## <module>#call:plot_dendrogram {lead}
plot the top three levels of the dendrogram
