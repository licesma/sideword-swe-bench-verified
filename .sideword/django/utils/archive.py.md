---
style: plain
---

## <module> {doc}

Based on "python-archive" -- https://pypi.org/project/python-archive/

Copyright (c) 2010 Gary Wilson Jr. <gary.wilson@gmail.com> and contributors.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.


## ArchiveException {doc}

    Base exception class for all archive errors.
    

## UnrecognizedArchiveFormat {doc}

    Error raised when passed file is not a recognized archive format.
    

## extract {doc}

    Unpack the tar or zip file at the specified path to the directory
    specified by to_path.
    

## Archive {doc}

    The external API class that encapsulates an archive implementation.
    

## BaseArchive {doc}

    Base Archive class.  Implementations should inherit this class.
    

## BaseArchive._copy_permissions {doc}

        If the file in the archive has some permissions (this assumes a file
        won't be writable/executable without being readable), apply those
        permissions to the unarchived file.
        

## BaseArchive.has_leading_dir {doc}

        Return True if all the paths have the same leading path name
        (i.e., everything is in one subdirectory in an archive).
        

## TarArchive.extract#for:member in members/if:member.isdir()/else/try/except:(KeyError, AttributeError)/call:print {lead}
Some corrupt tar files seem to produce this
(specifically bad symlinks)

## ZipArchive.extract#for:name in namelist/if:name.endswith(('/', '\\'))/call:os.makedirs {lead}
A directory

## ZipArchive.extract#for:name in namelist/if:name.endswith(('/', '\\'))/else/assign:mode {lead}
Convert ZipInfo.external_attr to mode
