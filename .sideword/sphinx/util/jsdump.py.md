---
style: plain
---

## <module> {doc}

    sphinx.util.jsdump
    ~~~~~~~~~~~~~~~~~~

    This module implements a simple JavaScript serializer.
    Uses the basestring encode function from simplejson by Bob Ippolito.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## ESCAPE_ASCII {lead}
escape \, ", control characters and everything outside ASCII

## encode_string.replace#try/except:KeyError/if:n < 0x10000/else/assign:n {lead}
surrogate pair

## dumps#if:key/if:_nameonly_re.match(obj) and obj not in reswords/return {trail}
return it as a bare word

## loads {doc}
Loader that can read the JS subset the indexer produces.

## loads#while:i < n/if:c == '{'/elif:c in '}]'/if:key/assign:key {lead}
empty dict
