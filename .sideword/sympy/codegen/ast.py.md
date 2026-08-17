---
style: plain
---

## <module> {doc}

Types used to represent a full function/module as an Abstract Syntax Tree.

Most types are small, and are merely used as tokens in the AST. A tree diagram
has been included below to illustrate the relationships between the AST types.


AST Type Tree
-------------
::

  *Basic*
       |--->Assignment
       |             |--->AugmentedAssignment
       |                                    |--->AddAugmentedAssignment
       |                                    |--->SubAugmentedAssignment
       |                                    |--->MulAugmentedAssignment
       |                                    |--->DivAugmentedAssignment
       |                                    |--->ModAugmentedAssignment
       |
       |--->CodeBlock
       |
       |--->For
       |
       |--->Token
       |        |--->Attribute
       |        |--->Type
       |                |--->IntBaseType
       |                |              |--->_SizedIntType
       |                |                               |--->SignedIntType
       |                |                               |--->UnsignedIntType
       |                |--->FloatType
       |                             |--->ComplexType
       |
       |--->Variable
       |           |---> Pointer
       |
       |--->Declaration



Predefined types
----------------
A number of ``Type`` instances are provided in the ``sympy.codegen.ast`` module
for convenience. Perhaps the two most common ones for code-generation (of numeric
codes) are ``float32`` and ``float64`` (known as single and double precision respectively).
There are also precision generic versions of Types (for which the codeprinters selects the
underlying data type at time of printing): ``real``, ``integer``, ``complex_``, ``bool_``.

The other ``Type`` instances defined are:

- ``intc``: Integer type used by C's "int".
- ``intp``: Integer type used by C's "unsigned".
- ``int8``, ``int16``, ``int32``, ``int64``: n-bit integers.
- ``uint8``, ``uint16``, ``uint32``, ``uint64``: n-bit unsigned integers.
- ``float80``: known as "extended precision" on modern x86/amd64 hardware.
- ``complex64``: Complex number represented by two ``float32`` numbers
- ``complex128``: Complex number represented by two ``float64`` numbers



## Assignment.__new__#assign:assignable {lead}
Tuple of things that can be on the lhs of an assignment

## Assignment.__new__#assign:lhs_is_mat {lead}
Indexed types implement shape, but don't define it until later. This
causes issues in assignment validation. For now, matrices are defined
as anything with a shape that is not an Indexed

## Assignment.__new__#if:lhs_is_mat {lead}
If lhs and rhs have same structure, then this assignment is ok

## <module>#assign:Relational.ValidRelationOperator[':='] {lead}
XXX: This should be handled better

## AugmentedAssignment {doc}

    Base class for augmented assignments
    

## CodeBlock.topological_sort#import:sympy.utilities.iterables/item:topological_sort {post}
Create a graph where the nodes are assignments and there is a directed edge
between nodes that use a variable and nodes that assign that
variable, like

## CodeBlock.topological_sort#assign:A {lead~1}
[(x := 1, y := x + 1), (x := 1, z := y + z), (y := x + 1, z := y + z)]

## CodeBlock.topological_sort#assign:A {lead~2}
If we then topologically sort these nodes, they will be in
assignment order, like

## CodeBlock.topological_sort#assign:A {lead~3}
x := 1
y := x + 1
z := y + z

## CodeBlock.topological_sort#assign:A {lead~4}
A = The nodes

enumerate keeps nodes in the same order they are already in if
possible. It will also allow us to handle duplicate assignments to
the same variable when those are implemented.

## CodeBlock.topological_sort#assign:var_map {lead}
var_map = {variable: [assignments using variable]}
like {x: [y := x + 1, z := y + x], ...}

## CodeBlock.topological_sort#assign:E {lead}
E = Edges in the graph

## CodeBlock.topological_sort#for:i in A~2/for:x in i[1].rhs.free_symbols/if:x not in var_map/raise:ValueError {lead}
XXX: Allow this case?

## CodeBlock.topological_sort#return {lead}
De-enumerate the result

## CodeBlock.cse#import:sympy.simplify.cse_main {lead}
TODO: Check that the symbols are new

## CodeBlock.cse#if:not all(isinstance(i, Assignment) for i in self.args)/raise:NotImplementedError {lead}
Will support more things later

## For.__new__#if:isinstance(iter, list)/assign:iter {lead}
_sympify errors on lists because they are mutable

## For.target {doc}

        Return the symbol (target) from the for-loop representation.
        This object changes each iteration.
        Target must be a symbol.
        

## For.iterable {doc}

        Return the iterable from the for-loop representation.
        This is the object that target takes values from.
        Must be an iterable object.
        

## For.body {doc}

        Return the sympy expression (body) from the for-loop representation.
        This is run for each value of target.
        Must be an iterable object or CodeBlock.
        

## Token {doc}
 Similar to Symbol, but takes no assumptions.

    Defining fields are set in __slots__.
    

## Type.cast_check#if:abs(delta) > tol(val) {trail}
rounding, e.g. int(3.5) != 3.5

## IntBaseType {doc}
 Integer base type, contains no size information. 

## FloatType.max_exponent {doc}
 The largest positive number n, such that 2**(n - 1) is a representable finite value. 

## FloatType.max_exponent#return {lead}
cf. C++'s ``std::numeric_limits::max_exponent``

## FloatType.min_exponent {doc}
 The lowest negative number n, such that 2**(n - 1) is a valid normalized number. 

## FloatType.min_exponent#return {lead}
cf. C++'s ``std::numeric_limits::min_exponent``

## FloatType.max {doc}
 Maximum value representable. 

## FloatType.tiny {doc}
 The minimum positive normalized value. 

## FloatType.tiny#return {lead}
See C macros: FLT_MIN, DBL_MIN, LDBL_MIN
or C++'s ``std::numeric_limits::min``
or numpy.finfo(dtype).tiny

## FloatType.eps {doc}
 Difference between 1.0 and the next representable value. 

## FloatType.dig {doc}
 Number of decimal digits that are guaranteed to be preserved in text.

        When converting text -> float -> text, you are guaranteed that at least ``dig``
        number of digits are preserved with respect to rounding or overflow.
        

## FloatType.decimal_dig {doc}
 Number of digits needed to store & load without loss.

        Number of decimal digits needed to guarantee that two consecutive conversions
        (float -> text -> float) to be idempotent. This is useful when one do not want
        to loose precision due to rounding errors when storing a floating point value
        as text.
        

## ComplexType {doc}
 Represents a complex floating point number. 

## intc {lead}
NumPy types:

## float16#arg:'float16' {trail}
IEEE 754 binary16, Half precision

## float32#arg:'float32' {trail}
IEEE 754 binary32, Single precision

## float64#arg:'float64' {trail}
IEEE 754 binary64, Double precision

## float80#arg:'float80' {trail}
x86 extended precision (1 integer part bit), "long double"

## float128#arg:'float128' {trail}
IEEE 754 binary128, Quadruple precision

## float256#arg:'float256' {trail}
IEEE 754 binary256, Octuple precision

## real {lead}
Generic types (precision may be chosen by code printers):

## Attribute {doc}
 Variable attribute 

## Variable.nargs#item:2 {trail}
type is optional

## Variable.value_const {doc}
 Boolean value describing whether the value is constant. 

## Pointer {doc}
 Represents a pointer 

## Pointer.pointer_const {doc}
 Boolean value describing whether the pointer address is constant. 

## Declaration.variable {doc}
 Variable of the declaration 

## Declaration.value {doc}
 Initialization value of the declaration 
