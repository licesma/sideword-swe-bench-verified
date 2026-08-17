---
style: numpy
---

## <module> {doc}
A cache for storing small matrices in multiple formats.

## MatrixCache {doc}
A cache for small matrices in different formats.

    This class takes small matrices in the standard ``sympy.Matrix`` format,
    and then converts these to both ``numpy.matrix`` and
    ``scipy.sparse.csr_matrix`` matrices. These matrices are then stored for
    future recovery.
    

## MatrixCache.cache_matrix {doc}
Cache a matrix by its name.

        Parameters
        ----------
        name : str
            A descriptive name for the matrix, like "identity2".
        m : list of lists
            The raw matrix data as a sympy Matrix.
        

## MatrixCache.get_matrix {doc}
Get a cached matrix by name and format.

        Parameters
        ----------
        name : str
            A descriptive name for the matrix, like "identity2".
        format : str
            The format desired ('sympy', 'numpy', 'scipy.sparse')
        

## MatrixCache._scipy_sparse_matrix#assign:m {lead}
TODO: explore different sparse formats. But sparse.kron will use
coo in most cases, so we use that here.

## matrix_cache {lead}
Save the common matrices that we will need

## <module>#call:matrix_cache.cache_matrix~2/arg:Matrix([[0, 0], [0, 1]])/arg:[[0, 0], [0, 1]]/item:[0, 0]/item:0~1 {trail}
|1><1|

## <module>#call:matrix_cache.cache_matrix~3/arg:Matrix([[1, 0], [0, 0]])/arg:[[1, 0], [0, 0]]/item:[1, 0]/item:1 {trail}
|0><0|

## <module>#call:matrix_cache.cache_matrix~4/arg:Matrix([[0, 0], [1, 0]])/arg:[[0, 0], [1, 0]]/item:[0, 0]/item:0~1 {trail}
|1><0|

## <module>#call:matrix_cache.cache_matrix~5/arg:Matrix([[0, 1], [0, 0]])/arg:[[0, 1], [0, 0]]/item:[0, 1]/item:0 {trail}
|0><1|
