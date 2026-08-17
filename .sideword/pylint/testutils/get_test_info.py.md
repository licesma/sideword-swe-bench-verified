---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _get_tests_info {doc}
Get python input examples and output messages.

    We use following conventions for input files and messages:
    for different inputs:
        test for python  >= x.y    ->  input   =  <name>_pyxy.py
        test for python  <  x.y    ->  input   =  <name>_py_xy.py
    for one input and different messages:
        message for python >=  x.y ->  message =  <name>_pyxy.txt
        lower versions             ->  message with highest num
    

## _get_tests_info#for:fname in glob(join(input_dir, prefix + "*" + suffix))/assign:pyrestr {lead}
filter input files :

## _get_tests_info#for:fname in glob(join(input_dir, prefix + "*" + suffix))/assign:pyrestr/arg:"_py" {trail}
like _26 or 26

## _get_tests_info#for:fname in glob(join(input_dir, prefix + "*" + suffix))/if:pyrestr.isdigit() {trail}
'24', '25'...

## _get_tests_info#for:fname in glob(join(input_dir, prefix + "*" + suffix))/if:pyrestr.startswith("_") and pyrestr[1:].isdigit()/if:pyrestr[1:].isdigit() and int(SYS_VERS_STR) >= int(pyrestr[1:]) {lead}
skip test for higher python versions

## _get_tests_info#for:fname in glob(join(input_dir, prefix + "*" + suffix))/if:messages {lead}
the last one will be without ext, i.e. for all or upper versions:

## _get_tests_info#for:fname in glob(join(input_dir, prefix + "*" + suffix))/if:messages/else/assign:outfile {lead}
This will provide an error message indicating the missing filename.
