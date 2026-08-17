---
style: plain
---

## _check_lazy_references {doc}

    Ensure all lazy (i.e. string) model references have been resolved.

    Lazy references are used in various places throughout Django, primarily in
    related fields and model signals. Identify those common cases and provide
    more helpful error messages for them.

    The ignore parameter is used by StateApps to exclude swappable models from
    this check.
    

## _check_lazy_references#if:not pending_models {lead}
Short circuit if there aren't any errors.

## _check_lazy_references.extract_operation {doc}

        Take a callable found in Apps._pending_operations and identify the
        original callable passed to Apps.lazy_model_operation(). If that
        callable was a partial, return the inner, non-partial function and
        any arguments and keyword arguments that were supplied with it.

        obj is a callback defined locally in Apps.lazy_model_operation() and
        annotated there with a `func` attribute so as to imitate a partial.
        

## _check_lazy_references.extract_operation#while:hasattr(operation, 'func')/call:args.extend {lead}
The or clauses are redundant but work around a bug (#25945) in
functools.partial in Python 3 <= 3.5.1 and Python 2 <= 2.7.11.

## _check_lazy_references.field_error {lead}
Here are several functions which return CheckMessage instances for the
most common usages of lazy operations throughout Django. These functions
take the model that was being waited on as an (app_label, modelname)
pair, the original lazy function, and its positional and keyword args as
determined by extract_operation().

## _check_lazy_references.signal_connect_error#if:isinstance(receiver, types.FunctionType) {lead}
The receiver is either a function or an instance of class
defining a `__call__` method.

## _check_lazy_references#assign:known_lazy {lead}
Maps common uses of lazy operations to corresponding error functions
defined above. If a key maps to None, no error will be produced.
default_error() will be used for usages that don't appear in this dict.
