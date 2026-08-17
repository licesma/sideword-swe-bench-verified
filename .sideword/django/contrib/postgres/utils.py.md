---
style: plain
---

## prefix_validation_error {doc}

    Prefix a validation error message while maintaining the existing
    validation data structure.
    

## prefix_validation_error#if:error.error_list == [error]/return/arg:message {lead}
We can't simply concatenate messages since they might require
their associated parameters to be expressed correctly which
is not something `format_lazy` does. For example, proxied
ungettext calls require a count parameter and are converted
to an empty string if they are missing it.
