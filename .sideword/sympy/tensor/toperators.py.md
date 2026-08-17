---
style: plain
---

## PartialDerivative.__new__#if:isinstance(expr, PartialDerivative) {lead}
Flatten:

## PartialDerivative._expand_partial_derivative#if:not args[0].free_symbols/elif:isinstance(obj.expr, TensAdd)/assign:result {lead}
take care of sums of multi PDs

## PartialDerivative._expand_partial_derivative#if:not args[0].free_symbols/elif:isinstance(obj.expr, TensMul)/if:len(obj.variables) == 1 {lead}
take care of products of multi PDs

## PartialDerivative._expand_partial_derivative#if:not args[0].free_symbols/elif:isinstance(obj.expr, TensMul)/if:len(obj.variables) == 1/assign:terms {lead}
derivative with respect to single variable

## PartialDerivative._expand_partial_derivative#if:not args[0].free_symbols/elif:isinstance(obj.expr, TensMul)/if:len(obj.variables) == 1/for:ind in range(len(mulargs))/if:not isinstance(sympify(mulargs[ind]), Number)/assign:d {lead}
a number coefficient is not considered for
expansion of PartialDerivative

## PartialDerivative._expand_partial_derivative#if:not args[0].free_symbols/elif:isinstance(obj.expr, TensMul)/if:len(obj.variables) == 1/else/assign:result {lead}
derivative with respect to multiple variables
decompose:
partial(expr, (u, v))
= partial(partial(expr, u).doit(), v).doit()

## PartialDerivative._expand_partial_derivative#if:not args[0].free_symbols/elif:isinstance(obj.expr, TensMul)/if:len(obj.variables) == 1/else/assign:result {trail}
init with expr

## PartialDerivative._expand_partial_derivative#if:not args[0].free_symbols/elif:isinstance(obj.expr, TensMul)/if:len(obj.variables) == 1/else/for:v in obj.variables/assign:result/arg:result {post}
then throw PD on it

## PartialDerivative._extract_data#for:variable in self.variables/assign:coeff_index {lead}
Remove coefficients of base vector:
