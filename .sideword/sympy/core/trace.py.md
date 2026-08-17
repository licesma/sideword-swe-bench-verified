---
style: plain
---

## _is_scalar {doc}
 Helper method used in Tr

## _is_scalar#assign:e {lead}
sympify to set proper attributes

## _cycle_permute {doc}
 Cyclic permutations based on canonical ordering

    Explanation
    ===========

    This method does the sort based ascii values while
    a better approach would be to used lexicographic sort.

    TODO: Handle condition such as symbols have subscripts/superscripts
    in case of lexicographic sort

    

## _cycle_permute#call:le.extend/arg:l {trail}
duplicate and extend string for easy processing

## _cycle_permute#call:indices.append {lead}
adding the first min_item index back for easier looping

## _cycle_permute#assign:sublist {lead}
create sublist of items with first item as min_item and last_item
in each of the sublist is item just before the next occurrence of
minitem in the cycle formed.

## _cycle_permute#assign:idx {lead}
we do comparison of strings by comparing elements
in each sublist

## _rearrange_args {doc}
 this just moves the last arg to first position
     to enable expansion of args
     A,B,A ==> A**2,B
    

## Tr.__new__ {doc}
 Construct a Trace object.

        Parameters
        ==========
        args = sympy expression
        indices = tuple/list if indices, optional

        

## Tr.__new__#if:len(args) == 2 {lead}
expect no indices,int or a tuple/list/Tuple

## Tr.__new__#if:isinstance(expr, Matrix)/elif:hasattr(expr, 'trace') and callable(expr.trace)/return {lead}
for any objects that have trace() defined e.g numpy

## Tr.__new__#if:isinstance(expr, Matrix)/elif:isinstance(expr, Mul)/if:len(nc_part) == 0/else/return {lead}
this check is needed to prevent cached instances
being returned even if len(c_part)==0

## Tr.is_number#return {lead}
TODO : improve this implementation

## Tr.permute {lead}
TODO: Review if the permute method is needed
and if it needs to return a new instance
