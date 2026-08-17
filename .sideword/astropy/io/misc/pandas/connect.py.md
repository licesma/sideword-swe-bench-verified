---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst
This file connects the readers/writers to the astropy.table.Table class

## PANDAS_FMTS {lead}
Astropy users normally expect to not have an index, so default to turn
off writing the index.  This structure allows for astropy-specific
customization of all options.

## PANDAS_FMTS#key:fwf/key:read {trail}
No writer

## _IMPORTS {lead}
Imports for reading HTML

## import_html_libs {doc}
Try importing dependencies for reading HTML.

    This is copied from pandas.io.html
    

## import_html_libs#returns {post}
import things we need
but make this done on a first use basis

## _pandas_read {doc}
Provide io Table connector to read table using pandas.

    

## _pandas_read#assign:pandas_fmt {trail}
chop the 'pandas.' in front

## _pandas_read#assign:read_kwargs {lead}
Get defaults and then override with user-supplied values

## _pandas_read#if:pandas_fmt == 'html' and 'flavor' not in kwargs {lead}
Special case: pandas defaults to HTML lxml for reading, but does not attempt
to fall back to bs4 + html5lib.  So do that now for convenience if user has
not specifically selected a flavor.  If things go wrong the pandas exception
with instruction to install a library will come up.

## _pandas_read#if:pandas_fmt == 'html' {lead}
Special case for HTML

## _pandas_write {doc}
Provide io Table connector to write table using pandas.

    

## _pandas_write#assign:pandas_fmt {trail}
chop the 'pandas.' in front

## _pandas_write#assign:write_kwargs {lead}
Get defaults and then override with user-supplied values

## _pandas_write#if:not overwrite/try {trail}
filespec is not always a path-like

## _pandas_write#if:not overwrite/try/except:TypeError {trail}
skip invalid arguments

## _pandas_write#if:not overwrite/try/else/if:exists {trail}
only error if file already exists

## fmt {trail}
Full format specifier
