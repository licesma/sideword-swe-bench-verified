---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Small script to fix various issues with the documentation. Used by pre-commit.

## fix_inline_code_blocks {doc}
Use double quotes for code blocks. RST style.

    Example:
        `hello-world` -> ``hello-world``
    

## changelog_insert_empty_lines {doc}
Insert up to two empty lines before `What's New` entry in ChangeLog.

## main#for:file_name in args.filenames/assign:content~2 {lead}
Modify files

## main#for:file_name in args.filenames/if:original_content != content {lead}
If modified, write changes and eventually return 1
