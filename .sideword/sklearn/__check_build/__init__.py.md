---
style: plain
---

## <module> {doc}
 Module to give helpful messages to the user that did not
compile scikit-learn properly.


## raise_build_error#assign:local_dir {lead}
Raise a comprehensible error and list the contents of the
directory to help debugging on the mailing list.

## raise_build_error#if:local_dir == "sklearn/__check_build"/assign:msg {lead}
Picking up the local install: this will work only if the
install is an 'inplace build'
