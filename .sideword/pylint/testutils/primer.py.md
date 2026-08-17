---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## PackageToLint {doc}
Represents data about a package to be tested during primer tests.

## PackageToLint.clone_directory {doc}
Directory to clone repository into.

## PackageToLint.paths_to_lint {doc}
The paths we need to lint.

## PackageToLint.pylint_args#if:self.pylintrc is not None/assign:options {lead}
There is an error if rcfile is given but does not exist

## PackageToLint.lazy_clone {doc}
Concatenates the target directory and clones the file.

        Not expected to be tested as the primer won't work if it doesn't.
        It's tested in the continuous integration primers, only the coverage
        is not calculated on everything. If lazy clone breaks for local use
        we'll probably notice because we'll have a fatal when launching the
        primer locally.
        
