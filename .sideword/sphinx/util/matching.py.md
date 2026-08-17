---
style: plain
---

## <module> {doc}

    sphinx.util.matching
    ~~~~~~~~~~~~~~~~~~~~

    Pattern-matching utility functions for Sphinx.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## _translate_pattern {doc}
Translate a shell-style glob pattern to a regular expression.

    Adapted from the fnmatch module, but enhanced so that single stars don't
    match slashes.
    

## _translate_pattern#while:i < n/if:c == '*'/if:i < n and pat[i] == '*'/assign:i {lead}
double star matches slashes too

## _translate_pattern#while:i < n/if:c == '*'/if:i < n and pat[i] == '*'/else/assign:res {lead}
single star doesn't match slashes

## _translate_pattern#while:i < n/if:c == '*'/elif:c == '?'/assign:res {lead}
question mark doesn't match slashes too

## _translate_pattern#while:i < n/if:c == '*'/elif:c == '['/if:j >= n/else/if:stuff[0] == '!'/assign:stuff {lead}
negative pattern mustn't match slashes too

## Matcher {doc}
A pattern matcher for Multiple shell-style glob patterns.

    Note: this modifies the patterns to work with copy_asset().
          For example, "**/index.rst" matches with "index.rst"
    

## patmatch {doc}
Return if name matches pat.  Adapted from fnmatch module.

## patfilter {doc}
Return the subset of the list NAMES that match PAT.

    Adapted from fnmatch module.
    
