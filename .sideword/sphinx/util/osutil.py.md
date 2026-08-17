---
style: plain
---

## <module> {doc}

    sphinx.util.osutil
    ~~~~~~~~~~~~~~~~~~

    Operating system-related utility functions for Sphinx.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#try/import:sphinx.testing.path {lead}
for ALT Linux (#6712)

## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## EEXIST {lead}
Errnos that we need.

## EEXIST#arg:errno {trail}
RemovedInSphinx40Warning

## ENOENT#arg:errno {trail}
RemovedInSphinx40Warning

## EPIPE#arg:errno {trail}
RemovedInSphinx40Warning

## EINVAL#arg:errno {trail}
RemovedInSphinx40Warning

## SEP {lead}
SEP separates path elements in the canonical file names

Define SEP as a manifest constant, not so much because we expect it to change
in the future as to avoid the suspicion that a stray "/" in the code is a
hangover from more *nix-oriented origins.

## canon_path {doc}
Return path in OS-independent form

## relative_uri {doc}
Return a relative URL from ``base`` to ``to``.

## relative_uri#for:x, y in zip(b2[:-1], t2[:-1]) {lead}
remove common segments (except the last segment)

## relative_uri#if:b2 == t2/return {lead}
Special case: relative_uri('f/index.html','f/index.html')
returns '', not 'index.html'

## relative_uri#if:len(b2) == 1 and t2 == ['']/return {lead}
Special case: relative_uri('f/index.html','f/') should
return './', not ''

## ensuredir {doc}
Ensure that a path exists.

## movefile {doc}
Move a file, removing the destination if it exists.

## copytimes {doc}
Copy a file's modification times.

## copyfile {doc}
Copy a file and its modification times, if possible.

    Note: ``copyfile`` skips copying if the file has not been changed

## copyfile#if:not path.exists(dest) or not filecmp.cmp(source, dest)/try/call:copytimes {lead}
don't do full copystat because the source may be read-only

## relpath {doc}
Return a relative filepath to *path* either from the current directory or
    from an optional *start* directory.

    This is an alternative of ``os.path.relpath()``.  This returns original path
    if *path* and *start* are on different drives (for Windows platform).
    

## safe_relpath {trail}
for compatibility

## FileAvoidWrite {doc}
File-like object that buffers output and only writes if content changed.

    Use this class like when writing to a file to avoid touching the original
    file if the content hasn't changed. This is useful in scenarios where file
    mtime is used to invalidate caches or trigger new behavior.

    When writing to this file handle, all writes are buffered until the object
    is closed.

    Objects can be used as context managers.
    

## FileAvoidWrite.close {doc}
Stop accepting writes and write file, if needed.

## FileAvoidWrite.__getattr__#if:not self._io {lead}
Proxy to _io instance.
