---
style: plain
---

## matches_patterns {doc}

    Return True or False depending on whether the ``path`` should be
    ignored (if it matches any pattern in ``ignore_patterns``).
    

## get_files {doc}

    Recursively walk the storage directories yielding the paths
    of all files that should be copied.
    

## get_files#for:fn in files/if:matches_patterns(fn, ignore_patterns) {lead}
Match only the basename.

## get_files#for:fn in files/if:location/if:matches_patterns(fn, ignore_patterns) {lead}
Match the full file path.

## check_settings {doc}

    Check if the staticfiles settings have sane values.
    
