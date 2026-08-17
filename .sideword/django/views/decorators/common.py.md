---
style: plain
---

## no_append_slash {doc}

    Mark a view function as excluded from CommonMiddleware's APPEND_SLASH
    redirection.
    

## no_append_slash.wrapped_view {lead}
view_func.should_append_slash = False would also work, but decorators are
nicer if they don't have side effects, so return a new function.
