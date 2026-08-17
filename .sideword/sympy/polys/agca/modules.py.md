---
style: plain
---

## <module> {doc}

Computations with modules over polynomial rings.

This module implements various classes that encapsulate groebner basis
computations for modules. Most of them should not be instantiated by hand.
Instead, use the constructing routines on objects you already have.

For example, to construct a free module over ``QQ[x, y]``, call
``QQ[x, y].free_module(rank)`` instead of the ``FreeModule`` constructor.
In fact ``FreeModule`` is an abstract base class that should not be
instantiated, the ``free_module`` method instead returns the implementing class
``FreeModulePolyRing``.

In general, the abstract base classes implement most functionality in terms of
a few non-implemented methods. The concrete base classes supply only these
non-implemented methods. They may also supply new implementations of the
convenience methods, for example if there are faster algorithms available.


## Module {lead~1}
TODO
- module saturation
- module quotient/intersection for quotient rings
- free resoltutions / syzygies
- finding small/minimal generating sets
- ...

## Module {lead~2}
\#########################################################################
\# Abstract base classes #################################################
\#########################################################################

## Module.convert {doc}

        Convert ``elem`` into internal representation of this module.

        If ``M`` is not None, it should be a module containing it.
        

## Module.submodule {doc}
Generate a submodule.

## Module.quotient_module {doc}
Generate a quotient module.

## Module.contains {doc}
Return True if ``elem`` is an element of this module.

## Module.is_zero {doc}
Returns True if ``self`` is a zero module.

## Module.is_submodule {doc}
Returns True if ``other`` is a submodule of ``self``.

## Module.multiply_ideal {doc}

        Multiply ``self`` by the ideal ``other``.
        

## Module.identity_hom {doc}
Return the identity homomorphism on ``self``.

## ModuleElement {doc}

    Base class for module element wrappers.

    Use this class to wrap primitive data types as module elements. It stores
    a reference to the containing module, and implements all the arithmetic
    operators.

    Attributes:

    - module - containing module
    - data - internal data

    Methods that likely need change in subclasses:

    - add
    - mul
    - div
    - eq
    

## ModuleElement.add {doc}
Add data ``d1`` and ``d2``.

## ModuleElement.mul {doc}
Multiply module data ``m`` by coefficient d.

## ModuleElement.div {doc}
Divide module data ``m`` by coefficient d.

## ModuleElement.eq {doc}
Return true if d1 and d2 represent the same element.

## FreeModuleElement {lead}
\#########################################################################
\# Free Modules ##########################################################
\#########################################################################

## FreeModuleElement {doc}
Element of a free module. Data stored as a tuple.

## FreeModule {doc}

    Abstract base class for free modules.

    Additional attributes:

    - rank - rank of the free module

    Non-implemented methods:

    - submodule
    

## SubModule {lead}
\#########################################################################
\# Submodules and subquotients ###########################################
\#########################################################################

## SubModule {doc}

    Base class for submodules.

    Attributes:

    - container - containing module
    - gens - generators (subset of containing module)
    - rank - rank of containing module

    Non-implemented methods:

    - _contains
    - _syzygies
    - _in_terms_of_generators
    - _intersect
    - _module_quotient

    Methods that likely need change in subclasses:

    - reduce_element
    

## SubModule._contains {doc}
Implementation of containment.
           Other is guaranteed to be FreeModuleElement.

## SubModule._syzygies {doc}
Implementation of syzygy computation wrt self generators.

## SubModule._in_terms_of_generators {doc}
Implementation of expression in terms of generators.

## SubModule._intersect {doc}
Implementation of intersection.
           Other is guaranteed to be a submodule of same free module.

## SubModule._module_quotient {doc}
Implementation of quotient.
           Other is guaranteed to be a submodule of same free module.

## SubModule.syzygy_module#return {lead}
NOTE we filter out zero syzygies. This is for convenience of the
_syzygies function and not meant to replace any real "generating set
reduction" algorithm

## SubModule.reduce_element {doc}

        Reduce the element ``x`` of our ring modulo the ideal ``self``.

        Here "reduce" has no specific meaning, it could return a unique normal
        form, simplify the expression a bit, or just do nothing.
        

## SubQuotientModule.base {lead}
XXX it is important for some code below that the generators of base
    are in this particular order!

## SubQuotientModule._syzygies#return {lead}
let N = self.killed_module be generated by e_1, ..., e_r
let F = self.base be generated by f_1, ..., f_s and e_1, ..., e_r
Then self = F/N.
Let phi: R**s --> self be the evident surjection.
Similarly psi: R**(s + r) --> F.
We need to find generators for ker(phi). Let chi: R**s --> F be the
evident lift of phi. For X in R**s, phi(X) = 0 iff chi(X) is
contained in N, iff there exists Y in R**r such that
psi(X, Y) = 0.
Hence if alpha: R**(s + r) --> R**s is the projection map, then
ker(phi) = alpha ker(psi).

## ModuleOrder {doc}
A product monomial order with a zeroth term as module index.

## SubModulePolyRing.__init__ {lead}
self._gb - cached groebner basis
self._gbe - cached groebner basis relations

## SubModulePolyRing._groebner {doc}
Returns a standard basis in sdm form.

## SubModulePolyRing._groebner_vec {doc}
Returns a standard basis in element form.

## SubModulePolyRing._syzygies {doc}
Compute syzygies. See [SCA, algorithm 2.5.4].

## SubModulePolyRing._syzygies#import:sympy.matrices {lead}
NOTE if self.gens is a standard basis, this can be done more
     efficiently using Schreyer's theorem

## SubModulePolyRing._syzygies#assign:k {lead}
First bullet point

## SubModulePolyRing._syzygies#assign:F {lead}
Note: we need *descending* order on module index, and TOP=False to
      get an eliminetaion order

## SubModulePolyRing._syzygies#assign:G {lead}
Second bullet point: standard basis of F

## SubModulePolyRing._syzygies#assign:G0 {lead}
Third bullet point: G0 = G intersect the new k components

## SubModulePolyRing._syzygies#return {lead}
Fourth and fifth bullet points: we are done

## SubModulePolyRing._in_terms_of_generators {doc}
Expression in terms of generators. See [SCA, 2.8.1].

## SubModulePolyRing._in_terms_of_generators#assign:M {lead}
NOTE: if gens is a standard basis, this can be done more efficiently

## SubModulePolyRing._in_terms_of_generators#assign:S/arg:order {trail}
We want decreasing order!

## SubModulePolyRing._in_terms_of_generators#assign:e {lead}
This list cannot not be empty since e is an element

## SubModulePolyRing.reduce_element {doc}

        Reduce the element ``x`` of our container modulo ``self``.

        This applies the normal form ``NF`` to ``x``. If ``NF`` is passed
        as none, the default Mora normal form is used (which is not unique!).
        

## SubModulePolyRing._intersect#assign:fi {lead}
See: [SCA, section 2.8.2]

## SubModulePolyRing._module_quotient#if:relations and len(other.gens) != 1 {lead}
See: [SCA, section 2.8.4]

## SubModulePolyRing._module_quotient#if:len(other.gens) == 0/elif:len(other.gens) == 1/assign:g1 {lead}
We do some trickery. Let f be the (vector!) generating ``other``
and f1, .., fn be the (vectors) generating self.
Consider the submodule of R^{r+1} generated by (f, 1) and
{(fi, 0) | i}. Then the intersection with the last module
component yields the quotient.

## SubModulePolyRing._module_quotient#if:len(other.gens) == 0/elif:len(other.gens) == 1/assign:M {lead}
NOTE: We *need* to use an elimination order

## SubModulePolyRing._module_quotient#return {lead}
For more generators, we use I : <h1, .., hn> = intersection of
                                   {I : <hi> | i}
TODO this can be done more efficiently

## QuotientModuleElement {lead}
\#########################################################################
\# Quotient Modules ######################################################
\#########################################################################

## QuotientModuleElement {doc}
Element of a quotient module.

## QuotientModuleElement.eq {doc}
Equality comparison.

## QuotientModule {doc}

    Class for quotient modules.

    Do not instantiate this directly. For subquotients, see the
    SubQuotientModule class.

    Attributes:

    - base - the base module we are a quotient of
    - killed_module - the submodule used to form the quotient
    - rank of the base
    
