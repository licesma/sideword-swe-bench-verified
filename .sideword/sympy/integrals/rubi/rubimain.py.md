---
style: plain
---

## get_rubi_object {doc}

        Returns rubi ManyToOneReplacer by adding all rules from different modules.

        Uncomment the lines to add integration capabilities of that module.

        Currently, there are parsing issues with special_function,
        derivative and miscellaneous_integration. Hence they are commented.
        

## get_rubi_object#import:sympy.integrals.rubi.rules.miscellaneous_integration {lead}
from sympy.integrals.rubi.rules.derivative import derivative
from sympy.integrals.rubi.rules.piecewise_linear import piecewise_linear

## get_rubi_object#assign:rules~18 {lead}
rubi = piecewise_linear(rubi)

## LoadRubiReplacer {doc}

    Class trick to load RUBI only once.
    

## rubi_integrate {doc}

    Rule based algorithm for integration. Integrates the expression by applying
    transformation rules to the expression.

    Returns `Integrate` if an expression cannot be integrated.

    Parameters
    ==========
    expr : integrand expression
    var : variable of integration

    Returns Integral object if unable to integrate.
    

## get_matching_rule_definition {doc}

    Prints the list or rules which match to `expr`.

    Parameters
    ==========
    expr : integrand expression
    var : variable of integration
    
