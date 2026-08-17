---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Script used to generate the extensions file before building the actual documentation.

## builder_inited {doc}
Output full documentation in ReST format for all extension modules.

## builder_inited#assign:base_path {lead}
PACKAGE/docs/exts/pylint_extensions.py --> PACKAGE/

## builder_inited#assign:ext_path {lead}
PACKAGE/ --> PACKAGE/pylint/extensions

## builder_inited#with:open(extensions_doc, "w", encoding="utf-8")/assign:by_checker {lead}
Print checker documentation to stream

## get_plugins_info#for:checker in linter.get_checkers()/if:re.match("pylint.checkers", module) {lead}
Plugins only - skip over core checkers

## get_plugins_info#for:checker in linter.get_checkers()/assign:doc {lead}
Find any .rst documentation associated with this plugin
