---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## get_functional_test_files_from_directory {doc}
Get all functional tests in the input_dir.

## _check_functional_tests_structure {doc}
Check if test directories follow correct file/folder structure.

## _check_functional_tests_structure#if:Path(directory).stem.startswith("_") {lead}
Ignore underscored directories

## _check_functional_tests_structure#for:file_or_dir in directory.iterdir() {lead}
Collect all sub-directories and files in directory

## _check_functional_tests_structure#for:file in files/if:not len(file.parent.stem) == 1 and file.parent.stem not in IGNORED_PARENT_DIRS and file.parent.parent.stem not in IGNORED_PARENT_PARENT_DIRS {lead~1}
Exclude some directories as they follow a different structure

## _check_functional_tests_structure#for:file in files/if:not len(file.parent.stem) == 1 and file.parent.stem not in IGNORED_PARENT_DIRS and file.parent.parent.stem not in IGNORED_PARENT_PARENT_DIRS {lead~2}
First letter sub-directories
