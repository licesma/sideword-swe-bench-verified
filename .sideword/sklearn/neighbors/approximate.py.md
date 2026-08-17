---
style: numpy
---

## <module> {doc}
Approximate nearest neighbor search

## <module> {lead}
Author: Maheshakya Wijewardena <maheshakya.10@cse.mrt.ac.lk>
        Joel Nothman <joel.nothman@gmail.com>

## _find_matching_indices {doc}
Finds indices in sorted array of integers.

    Most significant h bits in the binary representations of the
    integers are matched with the items' most significant h bits.
    

## _find_longest_prefix_match {doc}
Find the longest prefix match in tree for each query in bin_X

    Most significant bits are considered as the prefix.
    

## _find_longest_prefix_match#assign:kept {trail}
indices remaining in bin_X mask

## ProjectionToHashMixin {doc}
Turn a transformed real-valued array into a hash

## ProjectionToHashMixin._to_hash#assign:out {lead}
XXX: perhaps non-copying operation better

## GaussianRandomProjectionHash {doc}
Use GaussianRandomProjection to produce a cosine LSH fingerprint

## _array_of_arrays {doc}
Creates an array of array from list of arrays.

## LSHForest._compute_distances {doc}
Computes the cosine distance.

        Distance is from the query to points in the candidates array.
        Returns argsort of distances in the candidates
        array and sorted distances.
        

## LSHForest._compute_distances#if:candidates.shape == (0,)/return {lead}
needed since _fit_X[np.array([])] doesn't work if _fit_X sparse

## LSHForest._generate_masks {doc}
Creates left and right masks for all hash lengths.

## LSHForest._generate_masks#assign:left_mask {lead}
Called once on fitting, output is independent of hashes

## LSHForest._get_candidates {doc}
Performs the Synchronous ascending phase.

        Returns an array of candidates, their distance ranks and
        distances.
        

## LSHForest._get_candidates#assign:n_candidates {lead}
Number of candidates considered including duplicates
XXX: not sure whether this is being calculated correctly wrt
     duplicates from different iterations through a single tree

## LSHForest._get_candidates#if:candidates.shape[0] < n_neighbors {lead}
For insufficient candidates, candidates are filled.
Candidates are filled from unselected indices uniformly.

## LSHForest._get_radius_neighbors {doc}
Finds radius neighbors from the candidates obtained.

        Their distances from query are smaller than radius.
        Returns radius neighbors and distances.
        

## LSHForest.fit {doc}
Fit the LSH forest on the data.

        This creates binary hashes of input data points by getting the
        dot product of input points and hash_function then
        transforming the projection into a binary string array based
        on the sign (positive/negative) of the projection.
        A sorted array of binary hashes is created.

        Parameters
        ----------
        X : array_like or sparse (CSR) matrix, shape (n_samples, n_features)
            List of n_features-dimensional data points. Each row
            corresponds to a single data point.

        Returns
        -------
        self : object
        

## LSHForest.hash_functions_ {lead}
Creates a g(p,x) for each tree

## LSHForest.fit#for:i in range(self.n_estimators)/assign:hasher {lead}
This is g(p,x) for a particular tree.
Builds a single tree. Hashing is done on an array of data points.
`GaussianRandomProjection` is used for hashing.
`n_components=hash size and n_features=n_dim.

## LSHForest._query {doc}
Performs descending phase to find maximum depth.

## LSHForest._query#assign:bin_queries~1 {lead}
Calculate hashes of shape (n_samples, n_estimators, [hash_size])

## LSHForest._query#assign:depths {lead}
descend phase

## LSHForest.kneighbors {doc}
Returns n_neighbors of approximate nearest neighbors.

        Parameters
        ----------
        X : array_like or sparse (CSR) matrix, shape (n_samples, n_features)
            List of n_features-dimensional data points.  Each row
            corresponds to a single query.

        n_neighbors : int, optional (default = None)
            Number of neighbors required. If not provided, this will
            return the number specified at the initialization.

        return_distance : boolean, optional (default = True)
            Returns the distances of neighbors if set to True.

        Returns
        -------
        dist : array, shape (n_samples, n_neighbors)
            Array representing the cosine distances to each point,
            only present if return_distance=True.

        ind : array, shape (n_samples, n_neighbors)
            Indices of the approximate nearest points in the population
            matrix.
        

## LSHForest.radius_neighbors {doc}
Finds the neighbors within a given radius of a point or points.

        Return the indices and distances of some points from the dataset
        lying in a ball with size ``radius`` around the points of the query
        array. Points lying on the boundary are included in the results.

        The result points are *not* necessarily sorted by distance to their
        query point.

        LSH Forest being an approximate method, some true neighbors from the
        indexed dataset might be missing from the results.

        Parameters
        ----------
        X : array_like or sparse (CSR) matrix, shape (n_samples, n_features)
            List of n_features-dimensional data points. Each row
            corresponds to a single query.

        radius : float
            Limiting distance of neighbors to return.
            (default is the value passed to the constructor).

        return_distance : boolean, optional (default = False)
            Returns the distances of neighbors if set to True.

        Returns
        -------
        dist : array, shape (n_samples,) of arrays
            Each element is an array representing the cosine distances
            to some points found within ``radius`` of the respective query.
            Only present if ``return_distance=True``.

        ind : array, shape (n_samples,) of arrays
            Each element is an array of indices for neighbors within ``radius``
            of the respective query.
        

## LSHForest.partial_fit {doc}

        Inserts new data into the already fitted LSH Forest.
        Cost is proportional to new total size, so additions
        should be batched.

        Parameters
        ----------
        X : array_like or sparse (CSR) matrix, shape (n_samples, n_features)
            New data point to be inserted into the LSH Forest.
        

## LSHForest.partial_fit#for:i in range(self.n_estimators)/assign:positions {lead}
gets the position to be added in the tree.

## LSHForest.partial_fit#for:i in range(self.n_estimators)/assign:self.trees_[i] {lead}
adds the hashed value into the tree.

## LSHForest.partial_fit#for:i in range(self.n_estimators)/assign:self.original_indices_[i] {lead}
add the entry into the original_indices_.

## LSHForest.partial_fit#if:sparse.issparse(X) or sparse.issparse(self._fit_X) {lead}
adds the entry into the input_array.
