---
style: plain
---

## <module> {doc}
Useful utilities for higher level polynomial classes. 

## _nsort {doc}
Sort the numerical roots putting the real roots first, then sorting
    according to real and imaginary parts. If ``separated`` is True, then
    the real and imaginary roots will be returned in two lists, respectively.

    This routine tries to avoid issue 6137 by separating the roots into real
    and imaginary parts before evaluation. In addition, the sorting will raise
    an error if any computation cannot be done with precision.
    

## _nsort#assign:key~1 {lead}
see issue 6137:
get the real part of the evaluated real and imaginary parts of each root

## _nsort#if:len(roots) > 1 and any(i._prec == 1 for k in key for i in k) {lead}
make sure the parts were computed with precision

## _nsort#assign:key~2 {lead}
insert a key to indicate if the root has an imaginary part

## _nsort#if:separated {lead}
return the real and imaginary roots separately if desired

## _sort_gens {doc}
Sort generators in a reasonably intelligent way. 

## _unify_gens {doc}
Unify generators in a reasonably intelligent way. 

## _analyze_gens {doc}
Support for passing generators as `*gens` and `[gens]`. 

## _sort_factors {doc}
Sort low-level factors in increasing 'complexity' order. 

## _not_a_coeff {doc}
Do not treat NaN and infinities as valid polynomial coefficients. 

## _not_a_coeff#if:isinstance(expr, float) and float(expr) != expr/return {trail}
nan

## _not_a_coeff#return {trail}
could be

## _parallel_dict_from_expr_if_gens {doc}
Transform expressions into a multinomial form given generators. 

## _parallel_dict_from_expr_no_gens {doc}
Transform expressions into a multinomial form and figure out generators. 

## _dict_from_expr_if_gens {doc}
Transform an expression into a multinomial form given generators. 

## _dict_from_expr_no_gens {doc}
Transform an expression into a multinomial form and figure out generators. 

## parallel_dict_from_expr {doc}
Transform expressions into a multinomial form. 

## _parallel_dict_from_expr {doc}
Transform expressions into a multinomial form. 

## dict_from_expr {doc}
Transform an expression into a multinomial form. 

## _dict_from_expr {doc}
Transform an expression into a multinomial form. 

## _dict_from_expr#if:opt.expand is not False/while:any(_is_expandable_pow(i) or i.is_Mul and any(_is_expandable_pow(j) for j in i.args) for i in Add.make_args(expr)) {lead}
TODO: Integrate this into expand() itself

## expr_from_dict {doc}
Convert a multinomial form into an expression. 

## _dict_reorder {doc}
Reorder levels using dict representation. 

## PicklableWithSlots.__getstate__#if:cls is None/assign:cls {lead}
This is the case for the instance that gets pickled

## PicklableWithSlots.__getstate__#for:c in cls.__bases__ {lead}
Get all data that should be stored from super classes

## PicklableWithSlots.__getstate__#for:c in cls.__bases__/assign:getstate {lead}
XXX: Python 3.11 defines object.__getstate__ and it does not
accept any arguments so we need to make sure not to call it with
an argument here. To be compatible with Python < 3.11 we need to
be careful not to assume that c or object has a __getstate__
method though.

## PicklableWithSlots.__getstate__#for:name in cls.__slots__ {lead}
Get all information that should be stored from cls and return the dict

## PicklableWithSlots.__setstate__#for:name, value in d.items() {lead}
All values that were pickled are now assigned to a fresh instance

## PicklableWithSlots.__setstate__#for:name, value in d.items()/try/except:AttributeError {trail}
This is needed in cases like Rational :> Half

## IntegerPowerable {doc}

    Mixin class for classes that define a `__mul__` method, and want to be
    raised to integer powers in the natural way that follows. Implements
    powering via binary expansion, for efficiency.

    By default, only integer powers $\geq 2$ are supported. To support the
    first, zeroth, or negative powers, override the corresponding methods,
    `_first_power`, `_zeroth_power`, `_negative_power`, below.
    

## IntegerPowerable._negative_power {doc}

        Compute inverse of self, then raise that to the abs(e) power.
        For example, if the class has an `inv()` method,
            return self.inv() ** abs(e) % modulo
        

## IntegerPowerable._zeroth_power {doc}
Return unity element of algebraic struct to which self belongs.

## IntegerPowerable._first_power {doc}
Return a copy of self.
