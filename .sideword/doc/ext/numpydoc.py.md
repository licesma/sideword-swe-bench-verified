---
style: plain
---

## <module> {doc}

========
numpydoc
========

Sphinx extension that handles docstrings in the Numpy standard format. [1]

It will:

- Convert Parameters etc. sections to field lists.
- Convert See Also section to a See also entry.
- Renumber references.
- Extract the signature from the docstring, if it can't be determined
  otherwise.

.. [1] https://github.com/numpy/numpy/blob/master/doc/HOWTO_DOCUMENT.rst.txt



## <module>#try/except:ImportError {trail}
Python 2

## mangle_docstrings#if:what == 'module'/assign:pattern {lead}
Strip top title

## mangle_docstrings#assign:references {lead}
replace reference numbers so that there are no duplicates

## mangle_docstrings#call:references.sort {lead}
start renaming from the longest string, to avoid overwriting parts

## mangle_signature#if:inspect.isclass(obj) and (not hasattr(obj, '__init__') or 'initializes x; see ' in pydoc.getdoc(obj.__init__)) {lead}
Do not try to inspect classes that don't define `__init__`

## setup#if:not hasattr(app, 'add_config_value')/return {trail}
probably called by nose, better bail out

## setup#call:app.add_domain~1 {lead}
Extra mangling domains

## <module>#import:docutils.statemachine {lead}
------------------------------------------------------------------------------
Docstring-mangling domains
------------------------------------------------------------------------------
