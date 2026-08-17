---
style: plain
---

## <module> {doc}

    sphinx.util
    ~~~~~~~~~~~

    Utility functions for Sphinx.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#import:sphinx.util.osutil {lead}
import other utilities; partly for backwards compatibility, so don't
prune unused ones indiscriminately

## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## ws_re {lead}
Generally useful regular expressions.

## docname_join {lead}
High-level utility functions.

## path_stabilize {doc}
normalize path separater and unicode string

## get_matching_files {doc}
Get all file names in a directory, recursively.

    Exclude files and dirs matching some matcher in *exclude_matchers*.
    

## get_matching_files#assign:dirname {lead}
dirname is a normalized absolute path.

## get_matching_files#assign:dirlen {trail}
exclude final os.path.sep

## get_matching_docs {doc}
Get all file names (without suffixes) matching a suffix in a directory,
    recursively.

    Exclude files and dirs matching a pattern in *exclude_patterns*.
    

## get_filetype#for:suffix, filetype in source_suffix.items()/if:filename.endswith(suffix)/return {lead}
If default filetype (None), considered as restructuredtext.

## FilenameUniqDict {doc}

    A dictionary that automatically generates unique names for its keys,
    interpreted as filenames, and keeps track of a set of docnames they
    appear in.  Used for images and downloadable files in the environment.
    

## md5 {doc}
Wrapper around hashlib.md5

    Attempt call with 'usedforsecurity=False' if we get a ValueError, which happens when
    OpenSSL FIPS mode is enabled:
    ValueError: error:060800A3:digital envelope routines:EVP_DigestInit_ex:disabled for fips

    See: https://github.com/sphinx-doc/sphinx/issues/7611
    

## sha1 {doc}
Wrapper around hashlib.sha1

    Attempt call with 'usedforsecurity=False' if we get a ValueError

    See: https://github.com/sphinx-doc/sphinx/issues/7611
    

## DownloadFiles {doc}
A special dictionary for download files.

    .. important:: This class would be refactored in nearly future.
                   Hence don't hack this directly.
    

## save_traceback {doc}
Save the current exception's traceback in a temporary file.

## get_module_source {doc}
Try to find the source code for a module.

    Can return ('file', 'filename') in which case the source is in the given
    file, or ('string', 'source') which which case the source is the string.
    

## get_full_modname#if:modname is None/return {lead}
Prevents a TypeError: if the last getattr() call will return None
then it's better to return it directly

## get_full_modname#assign:value {lead}
Allow an attribute to have multiple parts and incidentally allow
repeated .s in the attribute.

## _coding_re {lead}
a regex to recognize coding cookies

## detect_encoding {doc}
Like tokenize.detect_encoding() from Py3k, but a bit simplified.

## detect_encoding.get_normal_name {doc}
Imitates get_normal_name in tokenizer.c.

## detect_encoding.get_normal_name#assign:enc {lead}
Only care about the first 12 characters.

## UnicodeDecodeErrorHandler {doc}
Custom error handler for open() that warns and replaces.

## Tee {lead}
Low-level utility functions and classes.

## Tee {doc}

    File-like object writing to two streams.
    

## parselinenos {doc}
Parse a line number spec (such as "1,2,4-6") and return a list of
    wanted line numbers.
    

## parselinenos#for:part in parts/try/if:['', ''] == begend/elif:len(begend) == 2/assign:start/arg:begend[0] or 1 {trail}
left half open (cf. -10)

## parselinenos#for:part in parts/try/if:['', ''] == begend/elif:len(begend) == 2/assign:end/arg:begend[1] or max(start, total) {trail}
right half open (cf. 10-)

## parselinenos#for:part in parts/try/if:['', ''] == begend/elif:len(begend) == 2/if:start > end {trail}
invalid range (cf. 10-1)

## force_decode {doc}
Forcibly get a unicode string out of a bytestring.

## force_decode#if:isinstance(string, bytes)/try/if:encoding/else/assign:string {lead}
try decoding with utf-8, should only work for real UTF-8

## force_decode#if:isinstance(string, bytes)/try/except:UnicodeError/assign:string {lead}
last resort -- can't fail

## rpartition {doc}
Similar to str.rpartition from 2.5, but doesn't return the separator.

## split_into {doc}
Split an index entry into a given number of parts at semicolons.

## split_index_msg#if:type == 'single' {lead}
new entry types must be listed in directives/other.py!

## format_exception_cut_frames {doc}
Format an exception with traceback, but only the last x frames.

## format_exception_cut_frames#assign:res~1 {lead}
res = ['Traceback (most recent call last):\n']

## PeekableIterator {doc}

    An iterator which wraps any iterable and makes it possible to peek to see
    what's the next item.
    

## PeekableIterator.__next__ {doc}
Return the next item from the iterator.

## PeekableIterator.next {trail}
Python 2 compatibility

## PeekableIterator.push {doc}
Push the `item` on the internal stack, it will be returned on the
        next :meth:`next` call.
        

## PeekableIterator.peek {doc}
Return the next item without changing the state of the iterator.

## import_object {doc}
Import python object by qualname.

## split_full_qualified_name {doc}
Split full qualified name to a pair of modname and qualname.

    A qualname is an abbreviation for "Qualified name" introduced at PEP-3155
    (https://www.python.org/dev/peps/pep-3155/).  It is a dotted path name
    from the module top-level.

    A "full" qualified name means a string containing both module name and
    qualified name.

    .. note:: This function imports module actually to check the exisitence.
              Therefore you need to mock 3rd party modules if needed before
              calling this function.
    

## status_iterator {lead}
new version with progress info

## epoch_to_rfc1123 {doc}
Convert datetime format epoch to RFC1123.

## xmlname_checker#assign:name_start_chars {lead}
https://www.w3.org/TR/REC-xml/#NT-Name
