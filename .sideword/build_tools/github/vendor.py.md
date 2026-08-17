---
style: plain
---

## <module> {doc}
Embed vcomp140.dll and msvcp140.dll.

## make_distributor_init_64_bits {doc}
Create a _distributor_init.py file for 64-bit architectures.

    This file is imported first when importing the sklearn package
    so as to pre-load the vendored vcomp140.dll and msvcp140.dll.
    

## main {doc}
Embed vcomp140.dll and msvcp140.dll.

## main#if:not op.exists(target_folder) {lead}
Create the "sklearn/.libs" subfolder

## main#call:print~3 {lead}
Generate the _distributor_init file in the source tree
