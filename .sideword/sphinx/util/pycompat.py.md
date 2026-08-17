---
style: plain
---

## <module> {doc}

    sphinx.util.pycompat
    ~~~~~~~~~~~~~~~~~~~~

    Stuff for Python version compatibility.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## convert_with_2to3 {lead~1}
------------------------------------------------------------------------------
Python 2/3 compatibility

## convert_with_2to3 {lead~2}
convert_with_2to3():
support for running 2to3 over config files

## convert_with_2to3#try~1/except:ImportError/raise:SyntaxError {lead}
python 3.9.0a6+ emits PendingDeprecationWarning for lib2to3.
Additionally, removal of the module is still discussed at PEP-594.
To support future python, this catches ImportError for lib2to3.

## convert_with_2to3#try~2/except:ParseError/assign:lineno, offset {lead}
do not propagate lib2to3 exceptions

## convert_with_2to3#try~2/except:ParseError/assign:lineno, offset {post}
try to match ParseError details with SyntaxError details

## UnicodeMixin {doc}
Mixin class to handle defining the proper __str__/__unicode__
    methods in Python 2 or 3.

    .. deprecated:: 2.0
    

## execfile_#assign:filepath_enc {lead}
compile to a code object, handle syntax errors

## execfile_#try/except:SyntaxError/assign:source {lead}
maybe the file uses 2.x syntax; try to refactor to
3.x syntax using 2to3

## execfile_#try/except:SyntaxError/call:logger.warning {lead}
TODO: When support for evaluating Python 2 syntax is removed,
deprecate convert_with_2to3().
