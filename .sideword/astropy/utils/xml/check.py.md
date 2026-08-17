---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

A collection of functions for checking various XML-related strings for
standards compliance.


## check_id {doc}

    Returns `True` if *ID* is a valid XML ID.
    

## fix_id {doc}

    Given an arbitrary string, create one that can be used as an xml
    id.  This is rather simplistic at the moment, since it just
    replaces non-valid characters with underscores.
    

## check_token {doc}

    Returns `True` if *token* is a valid XML token, as defined by XML
    Schema Part 2.
    

## check_mime_content_type {doc}

    Returns `True` if *content_type* is a valid MIME content type
    (syntactically at least), as defined by RFC 2045.
    

## check_anyuri {doc}

    Returns `True` if *uri* is a valid URI as defined in RFC 2396.
    
