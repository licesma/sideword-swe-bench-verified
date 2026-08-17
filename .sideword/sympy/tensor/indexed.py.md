---
style: plain
---

## <module>#import:collections.abc {lead}
  TODO:  (some ideas for improvement)

  o test and guarantee numpy compatibility
     - implement full support for broadcasting
     - strided arrays

  o more functions to analyze indexed expressions
     - identify standard constructs, e.g matrix-vector product in a subexpression

  o functions to generate component based arrays (numpy and sympy.Matrix)
     - generate a single array directly from Indexed
     - convert simple sub-expressions

  o sophisticated indexing (possibly in subclasses to preserve simplicity)
     - Idx with range smaller than dimension of Indexed
     - Idx with stepsize != 1
     - Idx with step determined by function call

## Indexed._diff_wrt {doc}
Allow derivatives with respect to an ``Indexed`` object.

## IndexedBase._set_assumptions {doc}
Set assumptions on obj, making sure to apply consistent values.

## IndexedBase._set_assumptions#assign:obj._assumptions._generator {trail}
Issue #8873

## IndexedBase.__getitem__#if:is_sequence(indices)/if:self.shape and len(self.shape) != len(indices) {lead}
Special case needed because M[*my_tuple] is a syntax error.

## IndexedBase.strides {doc}
Returns the strided scheme for the ``IndexedBase`` object.

        Normally this is a tuple denoting the number of
        steps to take in the respective dimension when traversing
        an array. For code generation purposes strides='C' and
        strides='F' can also be used.

        strides='C' would mean that code printer would unroll
        in row-major order and 'F' means unroll in column major
        order.

        
