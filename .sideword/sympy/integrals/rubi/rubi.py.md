---
style: plain
---

## rubi_object {doc}

        Returns rubi ManyToOneReplacer by adding all rules form different modules.

        Uncomment the lines to add integration capabilities of that module.

        Currently, there are parsing issues with special_function,
        derivative nad miscellaneous_integration. Hence they are commented.
        

## rubi_object#import:sympy.integrals.rubi.rules.piecewise_linear {lead}
from sympy.integrals.rubi.rules.special_function import special_function
from sympy.integrals.rubi.rules.derivative import derivative

## rubi_object#import:sympy.integrals.rubi.rules.piecewise_linear/item:piecewise_linear {post}
from sympy.integrals.rubi.rules.miscellaneous_integration import miscellaneous_integration

## rubi_object#assign:rubi~2 {lead}
rubi = integrand_simplification(rubi)

## rubi_object#assign:rubi~4/arg:rubi {post}
rubi = trinomial_products(rubi)
rubi = miscellaneous_algebraic(rubi)
rubi = exponential(rubi)
rubi = logarithms(rubi)
rubi = sine(rubi)
rubi = tangent(rubi)
rubi = secant(rubi)
rubi = miscellaneous_trig(rubi)
rubi = inverse_trig(rubi)
rubi = hyperbolic(rubi)
rubi = inverse_hyperbolic(rubi)
rubi = piecewise_linear(rubi)
rubi = miscellaneous_integration(rubi)

## rubi_integrate {doc}

    Rule based algorithm for integration. Integrates the expression by appling
    transformation rules to the expression.

    Returns `Integrate` if an expression cannot be integrated.

    Parameters
    ==========
    expr : intergand expression
    var : variable of integration

    Returns Integral object if unable to integrate.
    

## get_matching_rule_definition {doc}

    Returns the list or rules which match to `expr`.

    Parameters
    ==========
    expr : intergand expression
    var : variable of integration
    
