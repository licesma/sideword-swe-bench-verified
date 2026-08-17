---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## PyreverseConfig {lead}
This class could and should be replaced with a simple dataclass when support for Python < 3.7 is dropped.
A NamedTuple is not possible as some tests need to modify attributes during the test.

## PyreverseConfig {doc}
Holds the configuration options for Pyreverse.

    The default values correspond to the defaults of the options' parser.
    

## FunctionalPyreverseTestfile {doc}
Named tuple containing the test file and the expected output.

## get_functional_test_files {doc}
Get all functional test files from the given directory.
