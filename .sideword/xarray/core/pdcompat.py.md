---
style: plain
---

## <module> {lead~1}
The remove_unused_levels defined here was copied based on the source code
defined in pandas.core.indexes.muli.py

## <module> {lead~2}
For reference, here is a copy of the pandas copyright notice:

## <module> {lead~3}
(c) 2011-2012, Lambda Foundry, Inc. and PyData Development Team
All rights reserved.

## <module> {lead~4}
Copyright (c) 2008-2011 AQR Capital Management, LLC
All rights reserved.

## <module> {lead~5}
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

## <module>#import:distutils.version {lead~1}
    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

## <module>#import:distutils.version {lead~2}
    * Redistributions in binary form must reproduce the above
       copyright notice, this list of conditions and the following
       disclaimer in the documentation and/or other materials provided
       with the distribution.

## <module>#import:distutils.version {lead~3}
    * Neither the name of the copyright holder nor the names of any
       contributors may be used to endorse or promote products derived
       from this software without specific prior written permission.

## <module>#import:distutils.version {lead~4}
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDER AND CONTRIBUTORS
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

## <module>#if:LooseVersion(pd.__version__) < "0.25.0" {lead}
allow ourselves to type checks for Panel even after it's removed

## count_not_none {doc}
Compute the number of non-None arguments.

    Copied from pandas.core.common.count_not_none (not part of the public API)
    
