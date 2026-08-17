---
style: plain
---

## CloudpickledObjectWrapper.__getattr__#if:attr not in ['_obj', '_keep_wrapper'] {lead}
Ensure that the wrapped object can be used seemlessly as the
previous object.

## CallableObjectWrapper {lead}
Make sure the wrapped object conserves the callable property

## _wrap_objects_when_needed#if:not cloudpickle {lead}
Function to introspect an object and decide if it should be wrapped or
not.

## _wrap_objects_when_needed#if:callable(obj)/assign:func_code {lead}
Need wrap if the object is a function defined in a local scope of
another function.

## _wrap_objects_when_needed#if:callable(obj)/assign:func_name {lead}
Need wrap if the obj is a lambda expression

## wrap_non_picklable_objects {doc}
Wrapper for non-picklable object to use cloudpickle to serialize them.

    Note that this wrapper tends to slow down the serialization process as it
    is done with cloudpickle which is typically slower compared to pickle. The
    proper way to solve serialization issues is to avoid defining functions and
    objects in the main scripts and to implement __reduce__ functions for
    complex classes.
    

## wrap_non_picklable_objects#if:inspect.isclass(obj) {lead}
If obj is a  class, create a CloudpickledClassWrapper which instantiates
the object internally and wrap it directly in a CloudpickledObjectWrapper

## wrap_non_picklable_objects#return {lead}
If obj is an instance of a class, just wrap it in a regular
CloudpickledObjectWrapper
