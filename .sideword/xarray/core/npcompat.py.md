---
style: plain
---

## <module> {lead~1}
Copyright (c) 2005-2011, NumPy Developers.
All rights reserved.

## <module> {lead~2}
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

## <module> {lead~3}
    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

## <module>#import:builtins {lead~1}
    * Redistributions in binary form must reproduce the above
       copyright notice, this list of conditions and the following
       disclaimer in the documentation and/or other materials provided
       with the distribution.

## <module>#import:builtins {lead~2}
    * Neither the name of the NumPy Developers nor the names of any
       contributors may be used to endorse or promote products derived
       from this software without specific prior written permission.

## <module>#import:builtins {lead~3}
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

## _validate_axis {lead}
Vendored from NumPy 1.12; we need a version that support duck typing, even
on dask arrays with __array_function__ enabled.

## moveaxis#try/assign:transpose {lead}
allow duck-array types if they define transpose

## DTypeLike {lead}
Type annotations stubs. See also / to be replaced by:
https://github.com/numpy/numpy/issues/7370
https://github.com/numpy/numpy-stubs/

## _is_nep18_active {lead}
from dask/array/utils.py
