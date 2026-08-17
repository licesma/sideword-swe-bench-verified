---
style: numpy
---

## <module> {doc}

Solve the unique lowest-cost assignment problem using the
Hungarian algorithm (also known as Munkres algorithm).



## <module> {lead}
Based on original code by Brain Clapper, adapted to NumPy by Gael Varoquaux.
Heavily refactored by Lars Buitinck.

TODO: a version of this algorithm has been incorporated in SciPy; use that
when SciPy 0.17 is released.

## <module>#import:numpy {lead}
Copyright (c) 2008 Brian M. Clapper <bmc@clapper.org>, Gael Varoquaux
Author: Brian M. Clapper, Gael Varoquaux
LICENSE: BSD

## linear_assignment {doc}
Solve the linear assignment problem using the Hungarian algorithm.

    The problem is also known as maximum weight matching in bipartite graphs.
    The method is also known as the Munkres or Kuhn-Munkres algorithm.

    Parameters
    ----------
    X : array
        The cost matrix of the bipartite graph

    Returns
    -------
    indices : array
        The pairs of (row, col) indices in the original array giving
        the original ordering.

    References
    ----------

    1. http://www.public.iastate.edu/~ddoty/HungarianAlgorithm.html

    2. Harold W. Kuhn. The Hungarian Method for the assignment problem.
       *Naval Research Logistics Quarterly*, 2:83-97, 1955.

    3. Harold W. Kuhn. Variants of the Hungarian method for assignment
       problems. *Naval Research Logistics Quarterly*, 3: 253-258, 1956.

    4. Munkres, J. Algorithms for the Assignment and Transportation Problems.
       *Journal of the Society of Industrial and Applied Mathematics*,
       5(1):32-38, March, 1957.

    5. https://en.wikipedia.org/wiki/Hungarian_algorithm
    

## linear_assignment#assign:indices~2 {lead}
Re-force dtype to ints in case of empty list

## linear_assignment#assign:indices.shape {lead}
Make sure the array is 2D with 2 columns.
This is needed when dealing with an empty list

## _HungarianState {doc}
State of one execution of the Hungarian algorithm.

    Parameters
    ----------
    cost_matrix : 2D matrix
        The cost matrix. Does not have to be square.
    

## _HungarianState.__init__#assign:transposed {lead}
If there are more rows (n) than columns (m), then the algorithm
will not be able to work correctly. Therefore, we
transpose the cost function when needed. Just have to
remember to swap the result columns back later.

## _HungarianState.__init__#assign:n, m {lead}
At this point, m >= n.

## _HungarianState._find_prime_in_row {doc}

        Find the first prime element in the specified row. Returns
        the column index, or -1 if no starred element was found.
        

## _HungarianState._clear_covers {doc}
Clear all covered matrix cells

## _hungarian {doc}
The Hungarian algorithm.

    Calculate the Munkres solution to the classical assignment problem and
    return the indices for the lowest-cost pairings.

    Parameters
    ----------
    cost_matrix : 2D matrix
        The cost matrix. Does not have to be square.

    Returns
    -------
    indices : 2D array of indices
        The pairs of (row, col) indices in the original array giving
        the original ordering.
    

## _hungarian#assign:step {lead}
No need to bother with assignments if one of the dimensions
of the cost matrix is zero-length.

## _hungarian#assign:results {lead}
Look for the starred columns

## _hungarian#if:state.transposed {lead}
We need to swap the columns because we originally
did a transpose on the input cost matrix.

## _step1 {lead}
Individual steps of the algorithm follow, as a state machine: they return
the next step to be taken (function to be called), if any.

## _step1 {doc}
Steps 1 and 2 in the Wikipedia page.

## _step1#assign:state.C {lead}
Step1: For each row of the matrix, find the smallest element and
subtract it from every element in its row.

## _step1#for:i, j in zip(*np.where(state.C == 0)) {lead}
Step2: Find a zero (Z) in the resulting matrix. If there is no
starred zero in its row or column, star Z. Repeat for each element
in the matrix.

## _step3 {doc}

    Cover each column containing a starred zero. If n columns are covered,
    the starred zeros describe a complete set of unique assignments.
    In this case, Go to DONE, otherwise, Go to Step 4.
    

## _step4 {doc}

    Find a noncovered zero and prime it. If there is no starred zero
    in the row containing this primed zero, Go to Step 5. Otherwise,
    cover this row and uncover the column containing the starred
    zero. Continue in this manner until there are no uncovered zeros
    left. Save the smallest uncovered value and Go to Step 6.
    

## _step4#assign:C {lead}
We convert to int as numpy operations are faster on int

## _step4#while:True/assign:row, col {lead}
Find an uncovered zero

## _step4#while:True/if:covered_C[row, col] == 0/else/assign:star_col {lead}
Find the first starred element in the row

## _step4#while:True/if:covered_C[row, col] == 0/else/if:not state.marked[row, star_col] == 1/assign:state.Z0_r {lead}
Could not find one

## _step5 {doc}

    Construct a series of alternating primed and starred zeros as follows.
    Let Z0 represent the uncovered primed zero found in Step 4.
    Let Z1 denote the starred zero in the column of Z0 (if any).
    Let Z2 denote the primed zero in the row of Z1 (there will always be one).
    Continue until the series terminates at a primed zero that has no starred
    zero in its column. Unstar each starred zero of the series, star each
    primed zero of the series, erase all primes and uncover every line in the
    matrix. Return to Step 3
    

## _step5#while:True/assign:row {lead}
Find the first starred element in the col defined by
the path.

## _step5#while:True/if:not state.marked[row, path[count, 1]] == 1/break {lead}
Could not find one

## _step5#while:True/assign:col {lead}
Find the first prime element in the row defined by the
first path step

## _step5#for:i in range(count + 1) {lead}
Convert paths

## _step5#assign:state.marked[state.marked == 2] {lead}
Erase all prime markings

## _step6 {doc}

    Add the value found in Step 4 to every element of each covered row,
    and subtract it from every element of each uncovered column.
    Return to Step 4 without altering any stars, primes, or covered lines.
    

## _step6#if:np.any(state.row_uncovered) and np.any(state.col_uncovered) {lead}
the smallest uncovered value in the matrix
