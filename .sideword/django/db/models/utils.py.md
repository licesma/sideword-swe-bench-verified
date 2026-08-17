---
style: plain
---

## make_model_tuple {doc}

    Take a model or a string of the form "app_label.ModelName" and return a
    corresponding ("app_label", "modelname") tuple. If a tuple is passed in,
    assume it's a valid model tuple already and return it unchanged.
    

## resolve_callables {doc}

    Generate key/value pairs for the given mapping where the values are
    evaluated if they're callable.
    

## create_namedtuple_class.__reduce__ {lead}
Cache type() with @lru_cache() since it's too slow to be called for every
QuerySet evaluation.
