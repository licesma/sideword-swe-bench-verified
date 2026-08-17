---
style: plain
---

## ExpectationMatrix.expand#if:isinstance(expand_expr, Add)/elif:isinstance(expr, (Mul, MatMul))/if:len(nonrv) == 0 {lead}
In order to avoid infinite-looping (MatMul may call .doit() again),
do not rebuild

## VarianceMatrix.expand#if:isinstance(arg, RandomSymbol)/elif:isinstance(arg, (Mul, MatMul))/if:len(nonrv) == 0 {lead}
Avoid possible infinite loops with MatMul:

## VarianceMatrix.expand#if:isinstance(arg, RandomSymbol)/elif:isinstance(arg, (Mul, MatMul))/if:len(rv) > 1 {lead}
Variance of many multiple matrix products is not implemented:

## VarianceMatrix.expand#return {lead}
this expression contains a RandomSymbol somehow:

## CrossCovarianceMatrix._expand_single_argument#if:isinstance(expr, RandomSymbol) {lead}
return (coefficient, random_symbol) pairs:
