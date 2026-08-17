---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## get_python_path {doc}
TODO This get the python path with the (bad) assumption that there is always
    an __init__.py.

    This is not true since python 3.3 and is causing problem.
    

## _is_in_ignore_list_re {doc}
Determines if the element is matched in a regex ignore-list.

## expand_modules {doc}
Take a list of files/modules/packages and return the list of tuple
    (file, module name) which have to be actually checked.
    

## expand_modules#for:something in files_or_modules/if:os.path.exists(something)/try {lead}
this is a file or a directory

## expand_modules#for:something in files_or_modules/if:os.path.exists(something)/else/assign:modname {lead}
suppose it's a module or package

## expand_modules#for:something in files_or_modules/if:os.path.exists(something)/else/try/except:(ImportError, SyntaxError)/call:errors.append {lead}
The SyntaxError is a Python bug and should be
removed once we move away from imp.find_module: https://bugs.python.org/issue10588

## expand_modules#for:something in files_or_modules/try/except:ImportError/assign:is_namespace {lead}
Might not be acceptable, don't crash.
