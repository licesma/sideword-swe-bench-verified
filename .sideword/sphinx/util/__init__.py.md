---
style: plain
---

## <module> {doc}
Utility functions for Sphinx.

## <module>#import:sphinx.util.osutil {lead}
import other utilities; partly for backwards compatibility, so don't
prune unused ones indiscriminately

## ws_re {lead}
Generally useful regular expressions.

## docname_join {lead}
High-level utility functions.

## get_filetype#for:suffix, filetype in source_suffix.items()/if:filename.endswith(suffix)/return {lead}
If default filetype (None), considered as restructuredtext.

## FilenameUniqDict {doc}

    A dictionary that automatically generates unique names for its keys,
    interpreted as filenames, and keeps track of a set of docnames they
    appear in.  Used for images and downloadable files in the environment.
    

## md5 {doc}
Wrapper around hashlib.md5

    Attempt call with 'usedforsecurity=False' if supported.
    

## sha1 {doc}
Wrapper around hashlib.sha1

    Attempt call with 'usedforsecurity=False' if supported.
    

## DownloadFiles {doc}
A special dictionary for download files.

    .. important:: This class would be refactored in nearly future.
                   Hence don't hack this directly.
    

## get_full_modname#if:modname is None/return {lead}
Prevents a TypeError: if the last getattr() call will return None
then it's better to return it directly

## get_full_modname#assign:value {lead}
Allow an attribute to have multiple parts and incidentally allow
repeated .s in the attribute.

## _coding_re {lead}
a regex to recognize coding cookies

## UnicodeDecodeErrorHandler {doc}
Custom error handler for open() that warns and replaces.

## Tee {lead}
Low-level utility functions and classes.

## Tee {doc}

    File-like object writing to two streams.
    

## parselinenos {doc}
Parse a line number spec (such as "1,2,4-6") and return a list of
    wanted line numbers.
    

## parselinenos#for:part in parts/try/if:len(begend) == 1/elif:len(begend) == 2/assign:start/arg:begend[0] or 1 {trail}
left half open (cf. -10)

## parselinenos#for:part in parts/try/if:len(begend) == 1/elif:len(begend) == 2/assign:end/arg:begend[1] or max(start, total) {trail}
right half open (cf. 10-)

## parselinenos#for:part in parts/try/if:len(begend) == 1/elif:len(begend) == 2/if:start > end {trail}
invalid range (cf. 10-1)

## split_into {doc}
Split an index entry into a given number of parts at semicolons.

## split_index_msg#if:type == 'single' {lead}
new entry types must be listed in directives/other.py!

## import_object {doc}
Import python object by qualname.

## split_full_qualified_name {doc}
Split full qualified name to a pair of modname and qualname.

    A qualname is an abbreviation for "Qualified name" introduced at PEP-3155
    (https://peps.python.org/pep-3155/).  It is a dotted path name
    from the module top-level.

    A "full" qualified name means a string containing both module name and
    qualified name.

    .. note:: This function actually imports the module to check its existence.
              Therefore you need to mock 3rd party modules if needed before
              calling this function.
    

## isurl {doc}
Check *url* is URL or not.

## _xml_name_checker#import:sphinx.builders.epub3 {lead}
to prevent import cycles

## _DEPRECATED_OBJECTS {lead}
deprecated name -> (object to return, canonical path or empty string)
