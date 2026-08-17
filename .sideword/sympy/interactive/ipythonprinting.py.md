---
style: plain
---

## <module> {doc}

A print function that pretty prints SymPy objects.

:moduleauthor: Brian Granger

Usage
=====

To use this extension, execute:

    %load_ext sympy.interactive.ipythonprinting

Once the extension is loaded, SymPy Basic objects are automatically
pretty-printed in the terminal and rendered in LaTeX in the Qt console and
notebook.



## <module> {lead}
-----------------------------------------------------------------------------
 Copyright (C) 2008  The IPython Development Team

 Distributed under the terms of the BSD License.  The full license is in
 the file COPYING, distributed as part of this software.
-----------------------------------------------------------------------------

## <module>#import:__future__ {lead}
-----------------------------------------------------------------------------
Imports
-----------------------------------------------------------------------------

## load_ipython_extension {lead}
-----------------------------------------------------------------------------
Definitions of special display functions for use with IPython
-----------------------------------------------------------------------------

## load_ipython_extension {doc}
Load the extension in IPython.

## load_ipython_extension#call:warnings.simplefilter {lead}
Since Python filters deprecation warnings by default,
we add a filter to make sure this message will be shown.
