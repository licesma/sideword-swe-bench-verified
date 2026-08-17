---
style: numpy
---

## <module> {lead~1}
For reference, here is a copy of the scikit-learn copyright notice:

## <module> {lead~2}
BSD 3-Clause License

## <module> {lead~3}
Copyright (c) 2007-2021 The scikit-learn developers.
All rights reserved.

## <module> {lead~4}
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

## <module> {lead~5}
* Redistributions of source code must retain the above copyright notice, this
  list of conditions and the following disclaimer.

## <module>#import:inspect {lead~1}
* Redistributions in binary form must reproduce the above copyright notice,
  this list of conditions and the following disclaimer in the documentation
  and/or other materials provided with the distribution.

## <module>#import:inspect {lead~2}
* Neither the name of the copyright holder nor the names of its
  contributors may be used to endorse or promote products derived from
  this software without specific prior written permission.

## <module>#import:inspect {lead~3}
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE

## _deprecate_positional_args {doc}
Decorator for methods that issues warnings for positional arguments

    Using the keyword-only argument syntax in pep 3102, arguments after the
    ``*`` will issue a warning when passed as a positional argument.

    Parameters
    ----------
    version : str
        version of the library when the positional arguments were deprecated

    Examples
    --------
    Deprecate passing `b` as positional argument:

    def func(a, b=1):
        pass

    @_deprecate_positional_args("v0.1.0")
    def func(a, *, b=2):
        pass

    func(1, 2)

    Notes
    -----
    This function is adapted from scikit-learn under the terms of its license. See
    licences/SCIKIT_LEARN_LICENSE
    

## _deprecate_positional_args._decorator#for:name, param in signature.parameters.items()/if:param.kind in (POSITIONAL_OR_KEYWORD, POSITIONAL_ONLY)/elif:param.kind == KEYWORD_ONLY/if:param.default is EMPTY/raise:TypeError {lead}
IMHO `def f(a, *, b):` does not make sense -> disallow it
if removing this constraint -> need to add these to kwargs as well
