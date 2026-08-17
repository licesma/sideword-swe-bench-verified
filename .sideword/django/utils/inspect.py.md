---
style: plain
---

## get_func_args#if:six.PY2/return {trail}
ignore 'self'

## get_func_full_args {doc}

    Return a list of (argument name, default value) tuples. If the argument
    does not have a default value, omit it in the tuple. Arguments such as
    *args and **kwargs are also included.
    

## get_func_full_args#if:six.PY2/assign:args~1 {trail}
ignore 'self'

## get_func_full_args#if:six.PY2/assign:no_default {lead}
Split args into two lists depending on whether they have default value

## get_func_full_args#if:six.PY2/assign:args~2 {lead}
Join the two lists and combine it with default values

## get_func_full_args#if:six.PY2/assign:varargs {lead}
Add possible *args and **kwargs and prepend them with '*' or '**'

## get_func_full_args#for:arg_name, param in sig.parameters.items()/if:name == 'self' {lead}
Ignore 'self'

## func_accepts_kwargs#if:six.PY2/try {lead}
Not all callables are inspectable with getargspec, so we'll
try a couple different ways but in the end fall back on assuming
it is -- we don't want to prevent registration of valid but weird
callables.

## func_accepts_var_args {doc}

    Return True if function 'func' accepts positional arguments *args.
    
