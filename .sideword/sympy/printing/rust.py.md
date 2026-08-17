---
style: plain
---

## <module> {doc}

Rust code printer

The `RustCodePrinter` converts SymPy expressions into Rust expressions.

A complete code generator, which uses `rust_code` extensively, can be found
in `sympy.utilities.codegen`. The `codegen` module can be used to generate
complete source code files.



## <module>#import:typing {lead}
Possible Improvement

* make sure we follow Rust Style Guidelines_
* make use of pattern matching
* better support for reference
* generate generic code and use trait to make sure they have specific methods
* use crates_ to get more math support
    - num_
        + BigInt_, BigUint_
        + Complex_
        + Rational64_, Rational32_, BigRational_

.. _crates: https://crates.io/
.. _Guidelines: https://github.com/rust-lang/rust/tree/master/src/doc/style
.. _num: http://rust-num.github.io/num/num/
.. _BigInt: http://rust-num.github.io/num/num/bigint/struct.BigInt.html
.. _BigUint: http://rust-num.github.io/num/num/bigint/struct.BigUint.html
.. _Complex: http://rust-num.github.io/num/num/complex/struct.Complex.html
.. _Rational32: http://rust-num.github.io/num/num/rational/type.Rational32.html
.. _Rational64: http://rust-num.github.io/num/num/rational/type.Rational64.html
.. _BigRational: http://rust-num.github.io/num/num/rational/type.BigRational.html

## known_functions {lead~1}
Rust's methods for integer and float can be found at here :

* `Rust - Primitive Type f64 <https://doc.rust-lang.org/std/primitive.f64.html>`_
* `Rust - Primitive Type i64 <https://doc.rust-lang.org/std/primitive.i64.html>`_

Function Style :

1. args[0].func(args[1:]), method with arguments
2. args[0].func(), method without arguments
3. args[1].func(), method without arguments (e.g. (e, x) => x.exp())
4. func(args), function with arguments

## known_functions {lead~2}
dictionary mapping SymPy function to (argument_conditions, Rust_function).
Used in RustCodePrinter._print_Function(self)

## known_functions {lead~3}
f64 method in Rust

## known_functions#key:floor {lead}
"": "is_nan",
"": "is_infinite",
"": "is_finite",
"": "is_normal",
"": "classify",

## known_functions#key:Abs {lead}
"": "round",
"": "trunc",
"": "fract",

## known_functions#key:Pow {lead}
"": "is_sign_positive",
"": "is_sign_negative",
"": "mul_add",

## known_functions#key:Pow/item:(lambda base, exp: exp == -S.One, "recip", 2)/item:lambda base, exp: exp == -S.One {trail}
1.0/x

## known_functions#key:Pow/item:(lambda base, exp: exp == S.Half, "sqrt", 2)/item:lambda base, exp: exp == S.Half {trail}
x ** 0.5

## known_functions#key:Pow/item:(lambda base, exp: exp == -S.Half, "sqrt().recip", 2)/item:lambda base, exp: exp == -S.Half {trail}
1/(x ** 0.5)

## known_functions#key:Pow/item:(lambda base, exp: exp == Rational(1, 3), "cbrt", 2)/item:lambda base, exp: exp == Rational(1, 3) {trail}
x ** (1/3)

## known_functions#key:Pow/item:(lambda base, exp: base == S.One*2, "exp2", 3)/item:lambda base, exp: base == S.One*2 {trail}
2 ** x

## known_functions#key:Pow/item:(lambda base, exp: exp.is_integer, "powi", 1)/item:lambda base, exp: exp.is_integer {trail}
x ** y, for i32

## known_functions#key:Pow/item:(lambda base, exp: not exp.is_integer, "powf", 1)/item:lambda base, exp: not exp.is_integer {trail}
x ** y, for f64

## known_functions#key:exp/item:(lambda exp: True, "exp", 2)/item:lambda exp: True {trail}
e ** x

## known_functions#key:Max {lead}
"": "log",          # number.log(base)
"": "log2",
"": "log10",
"": "to_degrees",
"": "to_radians",

## known_functions#key:sin {lead}
"": "hypot",        # (x**2 + y**2) ** 0.5

## known_functions#key:sinh {lead}
"": "sin_cos",
"": "exp_m1",       # e ** x - 1
"": "ln_1p",        # ln(1 + x)

## known_functions#key:sqrt {trail}
To enable automatic rewrites

## reserved_words {lead~1}
i64 method in Rust
known_functions_i64 = {
    "": "min_value",
    "": "max_value",
    "": "from_str_radix",
    "": "count_ones",
    "": "count_zeros",
    "": "leading_zeros",
    "": "trainling_zeros",
    "": "rotate_left",
    "": "rotate_right",
    "": "swap_bytes",
    "": "from_be",
    "": "from_le",
    "": "to_be",    # to big endian
    "": "to_le",    # to little endian
    "": "checked_add",
    "": "checked_sub",
    "": "checked_mul",
    "": "checked_div",
    "": "checked_rem",
    "": "checked_neg",
    "": "checked_shl",
    "": "checked_shr",
    "": "checked_abs",
    "": "saturating_add",
    "": "saturating_sub",
    "": "saturating_mul",
    "": "wrapping_add",
    "": "wrapping_sub",
    "": "wrapping_mul",
    "": "wrapping_div",
    "": "wrapping_rem",
    "": "wrapping_neg",
    "": "wrapping_shl",
    "": "wrapping_shr",
    "": "wrapping_abs",
    "": "overflowing_add",
    "": "overflowing_sub",
    "": "overflowing_mul",
    "": "overflowing_div",
    "": "overflowing_rem",
    "": "overflowing_neg",
    "": "overflowing_shl",
    "": "overflowing_shr",
    "": "overflowing_abs",
    "Pow": "pow",
    "Abs": "abs",
    "sign": "signum",
    "": "is_positive",
    "": "is_negnative",
}

## reserved_words {lead~2}
These are the core reserved words in the Rust language. Taken from:
http://doc.rust-lang.org/grammar.html#keywords

## RustCodePrinter {doc}
A printer to convert SymPy expressions to strings of Rust code

## RustCodePrinter._get_loop_opening_ending#for:i in indices/call:open_lines.append {lead}
Rust arrays start at 0 and end at dimension-1

## RustCodePrinter._print_caller_var#if:len(expr.args) > 1/return {lead}
for something like `sin(x + y + z)`,
make sure we can get '(x + y + z).sin()'
instead of 'x + y + z.sin()'

## RustCodePrinter._print_Function {doc}

        basic function for printing `Function`

        Function Style :

        1. args[0].func(args[1:]), method with arguments
        2. args[0].func(), method without arguments
        3. args[1].func(), method without arguments (e.g. (e, x) => x.exp())
        4. func(args), function with arguments
        

## RustCodePrinter._print_Function#if:expr.func.__name__ in self.known_functions/elif:hasattr(expr, '_imp_') and isinstance(expr._imp_, Lambda)/return {lead}
inlined function

## RustCodePrinter._print_Function#if:expr.func.__name__ in self.known_functions/elif:expr.func.__name__ in self._rewriteable_functions/assign:target_f, required_fs {lead}
Simple rewrite to supported function possible

## RustCodePrinter._print_Indexed#assign:dims {lead}
calculate index for 1d array

## RustCodePrinter._print_Piecewise#if:expr.args[-1].cond != True/raise:ValueError {lead}
We need the last conditional to be a True, otherwise the resulting
function may not return a result.

## RustCodePrinter._print_SparseRepMatrix#return {lead}
do not allow sparse matrices to be made dense

## RustCodePrinter._print_Assignment#if:self._settings["contract"] and (lhs.has(IndexedBase) or rhs.has(IndexedBase))/return {lead}
Here we check if there is looping to be done, and if so
print the required loops.

## RustCodePrinter.indent_code {doc}
Accepts a string of code or a list of code lines

## print_rust_code {doc}
Prints Rust representation of the given expression.
