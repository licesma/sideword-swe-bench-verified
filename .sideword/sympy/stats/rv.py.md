---
style: plain
---

## <module> {doc}

Main Random Variables Module

Defines abstract random variable type.
Contains interfaces for probability space object (PSpace) as well as standard
operators, P, E, sample, density, where

See Also
========

sympy.stats.crv
sympy.stats.frv
sympy.stats.rv_interface


## RandomDomain {doc}

    Represents a set of variables and the values which they can take

    See Also
    ========

    sympy.stats.crv.ContinuousDomain
    sympy.stats.frv.FiniteDomain
    

## SingleDomain {doc}

    A single variable and its domain

    See Also
    ========

    sympy.stats.crv.SingleContinuousDomain
    sympy.stats.frv.SingleFiniteDomain
    

## ConditionalDomain {doc}

    A RandomDomain with an attached condition

    See Also
    ========

    sympy.stats.crv.ConditionalContinuousDomain
    sympy.stats.frv.ConditionalFiniteDomain
    

## PSpace {doc}

    A Probability Space

    Probability Spaces encode processes that equal different values
    probabilistically. These underly Random Symbols which occur in SymPy
    expressions and contain the mechanics to evaluate statistical statements.

    See Also
    ========

    sympy.stats.crv.ContinuousPSpace
    sympy.stats.frv.FinitePSpace
    

## SinglePSpace {doc}

    Represents the probabilities of a set of random events that can be
    attributed to a single variable/symbol.
    

## RandomSymbol {doc}

    Random Symbols represent ProbabilitySpaces in SymPy Expressions
    In principle they can take on any value that their symbol can take on
    within the associated PSpace with probability determined by the PSpace
    Density.

    Random Symbols contain pspace and symbol properties.
    The pspace property points to the represented Probability Space
    The symbol is a standard SymPy Symbol that is used in that probability space
    for example in defining a density.

    You can form normal SymPy expressions using RandomSymbols and operate on
    those expressions with the Functions

    E - Expectation of a random expression
    P - Probability of a condition
    density - Probability Density of an expression
    given - A new random expression (with new random symbols) given a condition

    An object of the RandomSymbol type should almost never be created by the
    user. They tend to be created instead by the PSpace class's value method.
    Traditionally a user doesn't even do this but instead calls one of the
    convenience functions Normal, Exponential, Coin, Die, FiniteRV, etc....
    

## RandomSymbol.__new__#if:pspace is None/assign:pspace {lead}
Allow single arg, representing pspace == PSpace()

## ProductPSpace {doc}

    Abstract class for representing probability spaces with multiple random
    variables.

    See Also
    ========

    sympy.stats.rv.IndependentProductPSpace
    sympy.stats.joint_rv.JointPSpace
    

## IndependentProductPSpace {doc}

    A probability space resulting from the merger of two independent probability
    spaces.

    Often created using the function, pspace
    

## IndependentProductPSpace.__new__#import:sympy.stats.joint_rv {lead}
Overlapping symbols

## IndependentProductPSpace.probability#if:any([pspace(rv).is_Continuous for rv in rvs])/if:expr in self.values/assign:randomsymbols {lead}
Marginalize all other random symbols out of the density

## ProductDomain {doc}

    A domain resulting from the merger of two independent domains

    See Also
    ========
    sympy.stats.crv.ProductContinuousDomain
    sympy.stats.frv.ProductFiniteDomain
    

## ProductDomain.__new__#assign:domains2~1 {lead}
Flatten any product of products

## ProductDomain.__contains__#for:domain in self.domains {lead}
Split event into each subdomain

## ProductDomain.__contains__#for:domain in self.domains/assign:elem {lead}
Collect the parts of this event which associate to this domain

## ProductDomain.__contains__#for:domain in self.domains/if:elem not in domain {lead}
Test this sub-event

## ProductDomain.__contains__#return {lead}
All subevents passed

## random_symbols {doc}

    Returns all RandomSymbols within a SymPy Expression.
    

## pspace#if:all(rv.pspace == rvs[0].pspace for rv in rvs) {lead}
If only one space present

## pspace#return {lead}
Otherwise make a product space

## sumsets {doc}

    Union of sets
    

## rs_swap {doc}

    Build a dictionary to swap RandomSymbols based on their underlying symbol.

    i.e.
    if    ``X = ('x', pspace1)``
    and   ``Y = ('x', pspace2)``
    then ``X`` and ``Y`` match and the key, value pair
    ``{X:Y}`` will appear in the result

    Inputs: collections a and b of random variables which share common symbols
    Output: dict mapping RVs in a to RVs in b
    

## given#assign:fullspace {lead}
Get full probability space of both the expression and the condition

## given#assign:space {lead}
Build new space given the condition

## given#assign:swapdict {lead}
Dictionary to swap out RandomSymbols in expr with new RandomSymbols
That point to the new conditional space

## given#assign:expr {lead}
Swap random variables in the expression

## expectation#if:not random_symbols(expr) {trail}
expr isn't random?

## expectation#if:numsamples {trail}
Computing by monte carlo sampling?

## expectation#if:condition is not None {lead}
Create new expr and recompute E

## expectation#if:condition is not None {trail}
If there is a condition

## expectation#if:expr.is_Add {lead}
A few known statements for efficiency

## expectation#if:expr.is_Add {trail}
We know that E is Linear

## expectation#assign:result {lead}
Otherwise case is simple, pass work off to the ProbabilitySpace

## probability#if:given_condition is not None {trail}
If there is a condition

## probability#if:given_condition is not None/return {lead}
Recompute on new conditional expr

## probability#assign:result {lead}
Otherwise pass work off to the ProbabilitySpace

## Density.doit#if:condition is not None/assign:expr {lead}
Recompute on new conditional expr

## cdf#if:condition is not None {trail}
If there is a condition

## cdf#if:condition is not None/return {lead}
Recompute on new conditional expr

## cdf#assign:result {lead}
Otherwise pass work off to the ProbabilitySpace

## where#if:given_condition is not None {trail}
If there is a condition

## where#if:given_condition is not None/return {lead}
Recompute on new conditional expr

## where#return {lead}
Otherwise pass work off to the ProbabilitySpace

## sample_iter#try {lead}
lambdify is much faster but not as robust

## sample_iter#try/except:TypeError {lead}
use subs when lambdify fails

## sample_iter_lambdify {doc}

    See sample_iter

    Uses lambdify for computation. This is fast but does not always work.
    

## sample_iter_lambdify#try {lead}
Check that lambdify can handle the expression
Some operations like Sum can prove difficult

## sample_iter_lambdify#try/assign:d {trail}
a dictionary that maps RVs to values

## sample_iter_lambdify.return_generator#while:count < numsamples/assign:d {trail}
a dictionary that maps RVs to values

## sample_iter_lambdify.return_generator#while:count < numsamples/if:condition {trail}
Check that these values satisfy the condition

## sample_iter_lambdify.return_generator#while:count < numsamples/if:condition/if:not gd {trail}
If the values don't satisfy then try again

## sample_iter_subs {doc}

    See sample_iter

    Uses subs for computation. This is slow but almost always works.
    

## sample_iter_subs#while:count < numsamples/assign:d {trail}
a dictionary that maps RVs to values

## sample_iter_subs#while:count < numsamples/if:condition is not None {trail}
Check that these values satisfy the condition

## sample_iter_subs#while:count < numsamples/if:condition is not None/if:not gd {trail}
If the values don't satisfy then try again

## sampling_P {doc}

    Sampling version of P

    See Also
    ========

    P
    sampling_E
    sampling_density

    

## sampling_E {doc}

    Sampling version of E

    See Also
    ========

    P
    sampling_P
    sampling_density
    

## sampling_density {doc}

    Sampling version of density

    See Also
    ========
    density
    sampling_P
    sampling_E
    

## dependent#return {lead}
Dependent if density is unchanged when one is given information about
the other

## pspace_independent {doc}

    Tests for independence between a and b by checking if their PSpaces have
    overlapping symbols. This is a sufficient but not necessary condition for
    independence and is intended to be used internally.

    Notes
    =====

    pspace_independent(a, b) implies independent(a, b)
    independent(a, b) does not imply pspace_independent(a, b)
    

## rv_subs {doc}

    Given a random expression replace all random variables with their symbols.

    If symbols keyword is given restrict the swap to only the symbols listed.
    

## _value_check {doc}

    Check a condition on input value.

    Raises ValueError with message if condition is not True
    
