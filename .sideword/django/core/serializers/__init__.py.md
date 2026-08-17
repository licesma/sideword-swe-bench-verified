---
style: plain
---

## <module> {doc}

Interfaces for serializing Django objects.

Usage::

    from django.core import serializers
    json = serializers.serialize("json", some_queryset)
    objects = list(serializers.deserialize("json", json))

To add your own serializers, use the SERIALIZATION_MODULES setting::

    SERIALIZATION_MODULES = {
        "csv": "path.to.csv.serializer",
        "txt": "path.to.txt.serializer",
    }



## BUILTIN_SERIALIZERS {lead}
Built-in serializers

## BadSerializer {doc}

    Stub serializer to hold exception raised during registration

    This allows the serializer registration to cache serializers and if there
    is an error raised in the process of creating a serializer it will be
    raised and passed along to the caller when the serializer is used.
    

## register_serializer {doc}
Register a new serializer.

    ``serializer_module`` should be the fully qualified module name
    for the serializer.

    If ``serializers`` is provided, the registration will be added
    to the provided dictionary.

    If ``serializers`` is not provided, the registration will be made
    directly into the global register of serializers. Adding serializers
    directly is not a thread-safe operation.
    

## unregister_serializer {doc}
Unregister a given serializer. This is not a thread-safe operation.

## serialize {doc}

    Serialize a queryset (or any iterator that returns database objects) using
    a certain serializer.
    

## deserialize {doc}

    Deserialize a stream or a string. Return an iterator that yields ``(obj,
    m2m_relation_dict)``, where ``obj`` is an instantiated -- but *unsaved* --
    object, and ``m2m_relation_dict`` is a dictionary of ``{m2m_field_name :
    list_of_related_objects}``.
    

## _load_serializers {doc}

    Register built-in and settings-defined serializers. This is done lazily so
    that user code has a chance to (e.g.) set up custom settings without
    needing to be careful of import order.
    

## sort_dependencies {doc}
Sort a list of (app_config, models) pairs into a single list of models.

    The single list of models is sorted so that any model with a natural key
    is serialized before a normal model, and any model with a natural key
    dependency has it's dependencies serialized first.

    If allow_cycles is True, return the best-effort ordering that will respect
    most of dependencies but ignore some of them to break the cycles.
    

## sort_dependencies#assign:model_dependencies {lead}
Process the list of models, and get the list of dependencies

## sort_dependencies#for:app_config, model_list in app_list/for:model in model_list/if:hasattr(model, 'natural_key') {lead}
Add any explicitly defined dependencies

## sort_dependencies#for:app_config, model_list in app_list/for:model in model_list/for:field in model._meta.fields {lead}
Now add a dependency for any FK relation with a model that
defines a natural key

## sort_dependencies#for:app_config, model_list in app_list/for:model in model_list/for:field in model._meta.many_to_many {lead}
Also add a dependency for any simple M2M relation with a model
that defines a natural key.  M2M relations with explicit through
models don't count as dependencies.

## sort_dependencies#assign:model_list {lead}
Now sort the models to ensure that dependencies are met. This
is done by repeatedly iterating over the input list of models.
If all the dependencies of a given model are in the final list,
that model is promoted to the end of the final list. This process
continues until the input list is empty, or we do a full iteration
over the input models without promoting a model to the final list.
If we do a full iteration without a promotion, that means there are
circular dependencies in the list.

## sort_dependencies#while:model_dependencies/while:model_dependencies/if:all(d not in models or d in model_list for d in deps) {lead}
If all of the models in the dependency list are either already
on the final model list, or not on the original serialization list,
then we've found another model with all it's dependencies satisfied.

## sort_dependencies#while:model_dependencies/if:not changed/if:allow_cycles/assign:model, _ {lead}
If cycles are allowed, add the last skipped model and ignore
its dependencies. This could be improved by some graph
analysis to ignore as few dependencies as possible.
