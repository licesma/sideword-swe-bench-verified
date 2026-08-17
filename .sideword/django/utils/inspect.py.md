---
style: plain
---

## get_func_full_args {doc}

    Return a list of (argument name, default value) tuples. If the argument
    does not have a default value, omit it in the tuple. Arguments such as
    *args and **kwargs are also included.
    

## get_func_full_args#for:param in params/if:name == 'self' {lead}
Ignore 'self'

## func_accepts_kwargs {doc}
Return True if function 'func' accepts keyword arguments **kwargs.

## func_accepts_var_args {doc}

    Return True if function 'func' accepts positional arguments *args.
    

## method_has_no_args {doc}
Return True if a method only accepts 'self'.
