---
style: plain
---

## <module> {doc}
Utility function to construct a loky.ReusableExecutor with custom pickler.

This module provides efficient ways of working with data stored in
shared memory with numpy.memmap arrays without inducing any memory
copy between the parent and child processes.


## <module> {lead}
Author: Thomas Moreau <thomas.moreau.2010@gmail.com>
Copyright: 2017, Thomas Moreau
License: BSD 3 clause

## get_memmapping_executor {doc}
Factory for ReusableExecutor with automatic memmapping for large numpy
    arrays.
    

## get_memmapping_executor#if:not hasattr(_executor, "_temp_folder") {lead}
If executor doesn't have a _temp_folder, it means it is a new executor
and the reducers have been used. Else, the previous reducers are used
and we should not change this attibute.

## _TestingMemmappingExecutor {doc}
Wrapper around ReusableExecutor to ease memmapping testing with Pool
    and Executor. This is only for testing purposes.
    

## _TestingMemmappingExecutor.apply_async {doc}
Schedule a func to be run
