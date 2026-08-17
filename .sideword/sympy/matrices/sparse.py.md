---
style: plain
---

## SparseRepMatrix._handle_creation_inputs#if:len(args) == 2 and args[0] is None {lead}
autosizing

## SparseRepMatrix._handle_creation_inputs.update#if:v {lead}
update smat and make sure there are no collisions

## SparseRepMatrix._handle_creation_inputs#if:len(args) == 3/if:isinstance(args[2], Callable)/elif:isinstance(args[2], (dict, Dict))/for:(r, c), v in args[2].items() {lead}
manual copy, copy.deepcopy() doesn't work

## SparseRepMatrix._handle_creation_inputs#if:len(args) == 3/if:rows is None {trail}
autosizing

## SparseRepMatrix._handle_creation_inputs#if:len(args) == 3/elif:len(args) == 1 and isinstance(args[0], (list, tuple))/assign:v {lead}
list of values or lists

## SparseRepMatrix._handle_creation_inputs#if:len(args) == 3/else/assign:rows, cols, mat {lead}
handle full matrix forms with _handle_creation_inputs

## SparseRepMatrix.applyfunc#assign:dok {lead}
XXX: This only applies the function to the nonzero elements of the
matrix so is inconsistent with DenseMatrix.applyfunc e.g.
  zeros(2, 2).applyfunc(lambda x: x + 1)

## SparseRepMatrix.as_immutable {doc}
Returns an Immutable version of this Matrix.

## SparseRepMatrix.nnz {doc}
Returns the number of non-zero elements in Matrix.

## SparseRepMatrix.scalar_multiply {doc}
Scalar element-wise multiplication

## SparseRepMatrix.solve {doc}
Return solution to self*soln = rhs using given inversion method.

        For a list of possible inversion methods, see the .inv() docstring.
        
