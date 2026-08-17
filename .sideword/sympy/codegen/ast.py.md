---
style: plain
---

## _mk_Tuple {doc}

    Create a SymPy Tuple object from an iterable, converting Python strings to
    AST strings.

    Parameters
    ==========

    args: iterable
        Arguments to :class:`sympy.Tuple`.

    Returns
    =======

    sympy.Tuple
    

## Token {doc}
 Base class for the AST types.

    Explanation
    ===========

    Defining fields are set in ``__slots__``. Attributes (defined in __slots__)
    are only allowed to contain instances of Basic (unless atomic, see
    ``String``). The arguments to ``__new__()`` correspond to the attributes in
    the order defined in ``__slots__`. The ``defaults`` class attribute is a
    dictionary mapping attribute names to their default values.

    Subclasses should not need to override the ``__new__()`` method. They may
    define a class or static method named ``_construct_<attr>`` for each
    attribute to process the value passed to ``__new__()``. Attributes listed
    in the class attribute ``not_in_args`` are not passed to :class:`~.Basic`.
    

## Token._get_constructor {doc}
 Get the constructor function for an attribute by name. 

## Token._construct {doc}
 Construct an attribute value from argument passed to ``__new__()``. 

## Token._construct#if:arg == None {lead}
arg may be ``NoneToken()``, so comparation is done using == instead of ``is`` operator

## Token._construct#if:arg == None/else/if:isinstance(arg, Dummy) {trail}
SymPy's replace uses Dummy instances

## Token.__new__#if:len(args) == 1 and not kwargs and isinstance(args[0], cls) {lead}
Pass through existing instances when given as sole argument

## Token.__new__#for:attrname, argval in zip(cls.__slots__, args) {lead}
Process positional arguments

## Token.__new__#for:attrname in cls.__slots__[len(args):] {lead}
Process keyword arguments

## Token.__new__#assign:basic_args {lead}
Parent constructor

## Token.__new__#for:attr, arg in zip(cls.__slots__, attrvals) {lead}
Set attributes

## Token._sympyrepr#for:i, (attr, value) in enumerate(zip(self.__slots__, values))/if:attr in self.defaults and value == self.defaults[attr] {lead}
Skip attributes which have the default value

## Token.__repr__ {trail}
sympy.core.Basic.__repr__ uses sstr

## Token.kwargs {doc}
 Get instance's attributes as dict of keyword arguments.

        Parameters
        ==========

        exclude : collection of str
            Collection of keywords to exclude.

        apply : callable, optional
            Function to apply to all values.
        

## AssignmentBase {doc}
 Abstract base class for Assignment and AugmentedAssignment.

    Attributes:
    ===========

    op : str
        Symbol for assignment operator, e.g. "=", "+=", etc.
    

## AssignmentBase._check_args {doc}
 Check arguments to __new__ and raise exception if any problems found.

        Derived classes may wish to override this.
        

## AssignmentBase._check_args#assign:assignable {lead}
Tuple of things that can be on the lhs of an assignment

## AssignmentBase._check_args#assign:lhs_is_mat {lead}
Indexed types implement shape, but don't define it until later. This
causes issues in assignment validation. For now, matrices are defined
as anything with a shape that is not an Indexed

## AssignmentBase._check_args#if:lhs_is_mat {lead}
If lhs and rhs have same structure, then this assignment is ok

## AugmentedAssignment {doc}

    Base class for augmented assignments.

    Attributes:
    ===========

    binop : str
       Symbol for binary operation being applied in the assignment, such as "+",
       "*", etc.
    

## augassign_classes {lead}
Mapping from binary op strings to AugmentedAssignment subclasses

## CodeBlock.topological_sort#if:not all(isinstance(i, Assignment) for i in assignments)/raise:NotImplementedError {lead}
Will support more things later

## CodeBlock.topological_sort#assign:A {lead~1}
Create a graph where the nodes are assignments and there is a directed edge
between nodes that use a variable and nodes that assign that
variable, like

## CodeBlock.topological_sort#assign:A {lead~2}
[(x := 1, y := x + 1), (x := 1, z := y + z), (y := x + 1, z := y + z)]

## CodeBlock.topological_sort#assign:A {lead~3}
If we then topologically sort these nodes, they will be in
assignment order, like

## CodeBlock.topological_sort#assign:A {lead~4}
x := 1
y := x + 1
z := y + z

## CodeBlock.topological_sort#assign:A {lead~5}
A = The nodes

enumerate keeps nodes in the same order they are already in if
possible. It will also allow us to handle duplicate assignments to
the same variable when those are implemented.

## CodeBlock.topological_sort#assign:var_map {lead}
var_map = {variable: [nodes for which this variable is assigned to]}
like {x: [(1, x := y + z), (4, x := 2 * w)], ...}

## CodeBlock.topological_sort#assign:E {lead}
E = Edges in the graph

## CodeBlock.topological_sort#return {lead}
De-enumerate the result

## CodeBlock.cse#if:not all(isinstance(i, Assignment) for i in self.args) {lead}
Check that the CodeBlock only contains assignments to unique variables

## CodeBlock.cse#if:not all(isinstance(i, Assignment) for i in self.args)/raise:NotImplementedError {lead}
Will support more things later

## CodeBlock.cse#assign:existing_symbols {lead}
Ensure new symbols for subexpressions do not conflict with existing

## For._construct_iterable#if:isinstance(itr, list) {trail}
_sympify errors on lists because they are mutable

## String.func#decorator:property {lead}
to be removed when Atom is given a suitable func

## QuotedString {doc}
 Represents a string which should be printed with quotes. 

## Comment {doc}
 Represents a comment. 

## Node.attr_params {doc}
 Returns the parameters of the Attribute with name ``looking_for`` in self.attrs 

## Type.cast_check#if:abs(delta) > tol(val) {trail}
rounding, e.g. int(3.5) != 3.5

## IntBaseType {doc}
 Integer base type, contains no size information. 

## SignedIntType {doc}
 Represents a signed integer type. 

## UnsignedIntType {doc}
 Represents an unsigned integer type. 

## FloatBaseType {doc}
 Represents a floating point number type. 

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

        Explanation
        ===========

        Number of decimal digits needed to guarantee that two consecutive conversions
        (float -> text -> float) to be idempotent. This is useful when one do not want
        to loose precision due to rounding errors when storing a floating point value
        as text.
        

## FloatType.cast_nocheck {doc}
 Casts without checking if out of bounds or subnormal. 

## FloatType.cast_nocheck#if:value == oo {trail}
float(oo) or oo

## FloatType.cast_nocheck#if:value == oo/elif:value == -oo {trail}
float(-oo) or -oo

## ComplexBaseType.cast_nocheck {doc}
 Casts without checking if out of bounds or subnormal. 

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

## untyped {lead}
Generic types (precision may be chosen by code printers):

## Scope {doc}
 Represents a scope in the code.

    Parameters
    ==========

    body : CodeBlock or iterable
        When passed an iterable it is used to instantiate a CodeBlock.

    
