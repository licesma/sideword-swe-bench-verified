---
style: numpy
---

## <module> {doc}
Vendoered from
https://github.com/pypa/packaging/blob/main/packaging/version.py


## <module> {lead~1}
Copyright (c) Donald Stufft and individual contributors.
All rights reserved.

## <module> {lead~2}
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

## <module> {lead~3}
    1. Redistributions of source code must retain the above copyright notice,
       this list of conditions and the following disclaimer.

## <module>#import:collections {lead~1}
    2. Redistributions in binary form must reproduce the above copyright
       notice, this list of conditions and the following disclaimer in the
       documentation and/or other materials provided with the distribution.

## <module>#import:collections {lead~2}
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

## parse {doc}
Parse the given version from a string to an appropriate class.

    Parameters
    ----------
    version : str
        Version in a string format, eg. "0.9.1" or "1.2.dev0".

    Returns
    -------
    version : :class:`Version` object or a :class:`LegacyVersion` object
        Returned class depends on the given version: if is a valid
        PEP 440 version or a legacy version.
    

## InvalidVersion {doc}

    An invalid version was found, users should refer to PEP 440.
    

## _BaseVersion.__lt__ {lead}
Please keep the duplicated `isinstance` check
in the six comparisons hereunder
unless you find a way to avoid adding overhead function calls.

## _parse_version_parts#for:part in _legacy_version_component_re.split(s)/if:part[:1] in "0123456789"/yield {lead}
pad for numeric comparison

## _parse_version_parts#yield {lead}
ensure that alpha/beta/candidate are before final

## _legacy_cmpkey#assign:epoch {lead}
We hardcode an epoch of -1 here. A PEP 440 version can only have a epoch
greater than or equal to 0. This will effectively put the LegacyVersion,
which uses the defacto standard originally implemented by setuptools,
as before all PEP 440 versions.

## _legacy_cmpkey#assign:parts {lead}
This scheme is taken from pkg_resources.parse_version setuptools prior to
it's adoption of the packaging library.

## _legacy_cmpkey#for:part in _parse_version_parts(version.lower())/if:part.startswith("*")/if:part < "*final" {lead}
remove "-" before a prerelease tag

## _legacy_cmpkey#for:part in _parse_version_parts(version.lower())/if:part.startswith("*")/while:parts and parts[-1] == "00000000" {lead}
remove trailing zeros from each series of numeric parts

## VERSION_PATTERN {lead}
Deliberately not anchored to the start and end of the string, to make it
easier for 3rd party code to reuse

## Version.__init__#assign:match {lead}
Validate the version and parse it into pieces

## Version._version {lead}
Store the parsed out pieces of the version

## Version._key {lead}
Generate a key which will be used for sorting

## Version.__str__#if:self.epoch != 0 {lead}
Epoch

## Version.__str__#call:parts.append {lead}
Release segment

## Version.__str__#if:self.pre is not None {lead}
Pre-release

## Version.__str__#if:self.post is not None {lead}
Post-release

## Version.__str__#if:self.dev is not None {lead}
Development release

## Version.__str__#if:self.local is not None {lead}
Local version segment

## Version.base_version#if:self.epoch != 0 {lead}
Epoch

## Version.base_version#call:parts.append {lead}
Release segment

## _parse_letter_version#if:letter/if:number is None {lead}
We consider there to be an implicit 0 in a pre-release if there is
not a numeral associated with it.

## _parse_letter_version#if:letter/assign:letter {lead}
We normalize any letters to their lower case form

## _parse_letter_version#if:letter/if:letter == "alpha" {lead}
We consider some words to be alternate spellings of other words and
in those cases we want to normalize the spellings to our preferred
spelling.

## _parse_letter_version#if:not letter and number/assign:letter {lead}
We assume if we are given a number, but we are not given a letter
then this is using the implicit post release syntax (e.g. 1.0-1)

## _parse_local_version {doc}

    Takes a string like abc.1.twelve and turns it into ("abc", 1, "twelve").
    

## _cmpkey#assign:_release {lead}
When we compare a release version, we want to compare it with all of the
trailing zeros removed. So we'll use a reverse the list, drop all the now
leading zeros until we come to something non zero, then take the rest
re-reverse it back into the correct order and make it a tuple and use
that for our sorting key.

## _cmpkey#if:pre is None and post is None and dev is not None {lead}
We need to "trick" the sorting algorithm to put 1.0.dev0 before 1.0a0.
We'll do this by abusing the pre segment, but we _only_ want to do this
if there is not a pre or a post segment. If we have one of those then
the normal sorting rules will handle this case correctly.

## _cmpkey#if:pre is None and post is None and dev is not None/elif:pre is None {lead}
Versions without a pre-release (except as noted above) should sort after
those with one.

## _cmpkey#if:post is None {lead}
Versions without a post segment should sort before those with one.

## _cmpkey#if:dev is None {lead}
Versions without a development segment should sort after those with one.

## _cmpkey#if:local is None/assign:_local {lead}
Versions without a local segment should sort before those with one.

## _cmpkey#if:local is None/else/assign:_local {lead}
Versions with a local segment need that segment parsed to implement
the sorting rules in PEP440.
- Alpha numeric segments sort before numeric segments
- Alpha numeric segments sort lexicographically
- Numeric segments sort numerically
- Shorter versions sort before longer versions when the prefixes
  match exactly
