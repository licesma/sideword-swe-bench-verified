---
style: plain
---

## Class {doc}

    The base class for any kind of class in the set-theoretic sense.

    Explanation
    ===========

    In axiomatic set theories, everything is a class.  A class which
    can be a member of another class is a set.  A class which is not a
    member of another class is a proper class.  The class `\{1, 2\}`
    is a set; the class of all sets is a proper class.

    This class is essentially a synonym for :class:`sympy.core.Set`.
    The goal of this class is to assure easier migration to the
    eventual proper implementation of set theory.
    

## Object {doc}

    The base class for any kind of object in an abstract category.

    Explanation
    ===========

    While technically any instance of :class:`~.Basic` will do, this
    class is the recommended way to create abstract objects in
    abstract categories.
    

## Morphism {doc}

    The base class for any morphism in an abstract category.

    Explanation
    ===========

    In abstract categories, a morphism is an arrow between two
    category objects.  The object where the arrow starts is called the
    domain, while the object where the arrow ends is called the
    codomain.

    Two morphisms between the same pair of objects are considered to
    be the same morphisms.  To distinguish between morphisms between
    the same objects use :class:`NamedMorphism`.

    It is prohibited to instantiate this class.  Use one of the
    derived classes instead.

    See Also
    ========

    IdentityMorphism, NamedMorphism, CompositeMorphism
    

## Morphism.__mul__ {doc}

        Composes self with the supplied morphism.

        The semantics of this operation is given by the following
        equation: ``g * f == g.compose(f)`` for composable morphisms
        ``g`` and ``f``.

        See Also
        ========

        compose
        

## CompositeMorphism._add_morphism {doc}

        Intelligently adds ``morphism`` to tuple ``t``.

        Explanation
        ===========

        If ``morphism`` is a composite morphism, its components are
        added to the tuple.  If ``morphism`` is an identity, nothing
        is added to the tuple.

        No composability checks are performed.
        

## CompositeMorphism._add_morphism#if:isinstance(morphism, CompositeMorphism)/return {lead}
``morphism`` is a composite morphism; we have to
denest its components.

## CompositeMorphism._add_morphism#if:isinstance(morphism, CompositeMorphism)/elif:isinstance(morphism, IdentityMorphism)/return {lead}
``morphism`` is an identity.  Nothing happens.

## CompositeMorphism.__new__#if:components and not isinstance(components[0], Morphism)/return {lead}
Maybe the user has explicitly supplied a list of
morphisms.

## CompositeMorphism.__new__#assign:normalised_components~2 {lead}
We haven't added the last morphism to the list of normalised
components.  Add it now.

## CompositeMorphism.__new__#if:not normalised_components/return {lead}
If ``normalised_components`` is empty, only identities
were supplied.  Since they all were composable, they are
all the same identities.

## CompositeMorphism.__new__#if:not normalised_components/elif:len(normalised_components) == 1/return {lead}
No sense to construct a whole CompositeMorphism.

## Diagram._set_dict_union {doc}

        If ``key`` is in ``dictionary``, set the new value of ``key``
        to be the union between the old value and ``value``.
        Otherwise, set the value of ``key`` to ``value.

        Returns ``True`` if the key already was in the dictionary and
        ``False`` otherwise.
        

## Diagram._add_morphism_closure {doc}

        Adds a morphism and its attributes to the supplied dictionary
        ``morphisms``.  If ``add_identities`` is True, also adds the
        identity morphisms for the domain and the codomain of
        ``morphism``.
        

## Diagram._add_morphism_closure#param:recurse_composites {post}
We have just added a new morphism.

## Diagram._add_morphism_closure#if:not Diagram._set_dict_union(morphisms, morphism, props)/if:isinstance(morphism, IdentityMorphism)/if:props/raise:ValueError {lead}
Properties for identity morphisms don't really
make sense, because very much is known about
identity morphisms already, so much that they
are trivial.  Having properties for identity
morphisms would only be confusing.

## Diagram._add_morphism_closure#if:not Diagram._set_dict_union(morphisms, morphism, props)/if:isinstance(morphism, CompositeMorphism) and recurse_composites/assign:empty {lead}
This is a composite morphism, add its components as
well.

## Diagram.__new__#assign:objects {lead}
Here we will keep track of the objects which appear in the
premises.

## Diagram.__new__#if:len(args) >= 1/assign:premises_arg {lead}
We've got some premises in the arguments.

## Diagram.__new__#if:len(args) >= 1/if:isinstance(premises_arg, list)/assign:empty {lead}
The user has supplied a list of morphisms, none of
which have any attributes.

## Diagram.__new__#if:len(args) >= 1/if:isinstance(premises_arg, list)/elif:isinstance(premises_arg, dict) or isinstance(premises_arg, Dict)/for:morphism, props in premises_arg.items() {lead}
The user has supplied a dictionary of morphisms and
their properties.

## Diagram.__new__#if:len(args) >= 2/assign:conclusions_arg {lead}
We also have some conclusions.

## Diagram.__new__#if:len(args) >= 2/if:isinstance(conclusions_arg, list)/assign:empty {lead}
The user has supplied a list of morphisms, none of
which have any attributes.

## Diagram.__new__#if:len(args) >= 2/if:isinstance(conclusions_arg, list)/for:morphism in conclusions_arg/if:(sympify(objects.contains(morphism.domain)) is S.true) and (sympify(objects.contains(morphism.codomain)) is S.true) {lead}
Check that no new objects appear in conclusions.

## Diagram.__new__#if:len(args) >= 2/if:isinstance(conclusions_arg, list)/for:morphism in conclusions_arg/if:(sympify(objects.contains(morphism.domain)) is S.true) and (sympify(objects.contains(morphism.codomain)) is S.true)/call:Diagram._add_morphism_closure {lead}
No need to add identities and recurse
composites this time.

## Diagram.__new__#if:len(args) >= 2/if:isinstance(conclusions_arg, list)/elif:isinstance(conclusions_arg, dict) or isinstance(conclusions_arg, Dict)/for:morphism, props in conclusions_arg.items() {lead}
The user has supplied a dictionary of morphisms and
their properties.

## Diagram.__new__#if:len(args) >= 2/if:isinstance(conclusions_arg, list)/elif:isinstance(conclusions_arg, dict) or isinstance(conclusions_arg, Dict)/for:morphism, props in conclusions_arg.items()/if:(morphism.domain in objects) and (morphism.codomain in objects) {lead}
Check that no new objects appear in conclusions.

## Diagram.__new__#if:len(args) >= 2/if:isinstance(conclusions_arg, list)/elif:isinstance(conclusions_arg, dict) or isinstance(conclusions_arg, Dict)/for:morphism, props in conclusions_arg.items()/if:(morphism.domain in objects) and (morphism.codomain in objects)/call:Diagram._add_morphism_closure {lead}
No need to add identities and recurse
composites this time.

## Diagram.is_subdiagram#return {lead}
Premises is surely ``True`` here.
