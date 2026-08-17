---
style: plain
---

## <module> {doc}

Graph utilities and algorithms

Graphs are represented with their adjacency matrices, preferably using
sparse matrices.


## <module>#import:scipy {lead}
Authors: Aric Hagberg <hagberg@lanl.gov>
         Gael Varoquaux <gael.varoquaux@normalesup.org>
         Jake Vanderplas <vanderplas@astro.washington.edu>
License: BSD 3 clause

## single_source_shortest_path_length {lead}
\##############################################################################
Path and connected component analysis.
Code adapted from networkx

## single_source_shortest_path_length#assign:seen {trail}
level (number of hops) when seen in BFS

## single_source_shortest_path_length#assign:level {trail}
the current level

## single_source_shortest_path_length#assign:next_level/item:source {trail}
dict of nodes to check at next level

## single_source_shortest_path_length#while:next_level/assign:this_level {trail}
advance to next level

## single_source_shortest_path_length#while:next_level/assign:next_level {trail}
and start a new list (fringe)

## single_source_shortest_path_length#while:next_level/for:v in this_level/if:v not in seen/assign:seen[v] {trail}
set the level of vertex v

## single_source_shortest_path_length#return {trail}
return all path lengths as dictionary
