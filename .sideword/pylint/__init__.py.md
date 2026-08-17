---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## run_pylint {doc}
Run pylint.

    argv can be a sequence of strings normally supplied as arguments on the command line
    

## run_epylint {doc}
Run epylint.

    argv can be a list of strings normally supplied as arguments on the command line
    

## run_pyreverse {doc}
Run pyreverse.

    argv can be a sequence of strings normally supplied as arguments on the command line
    

## run_symilar {doc}
Run symilar.

    argv can be a sequence of strings normally supplied as arguments on the command line
    

## modify_sys_path {doc}
Modify sys path for execution as Python module.

    Strip out the current working directory from sys.path.
    Having the working directory in `sys.path` means that `pylint` might
    inadvertently import user code from modules having the same name as
    stdlib or pylint's own modules.
    CPython issue: https://bugs.python.org/issue33053

    - Remove the first entry. This will always be either "" or the working directory
    - Remove the working directory from the second and third entries
      if PYTHONPATH includes a ":" at the beginning or the end.
      https://github.com/PyCQA/pylint/issues/3636
      Don't remove it if PYTHONPATH contains the cwd or '.' as the entry will
      only be added once.
    - Don't remove the working directory from the rest. It will be included
      if pylint is installed in an editable configuration (as the last item).
      https://github.com/PyCQA/pylint/issues/4161
    
