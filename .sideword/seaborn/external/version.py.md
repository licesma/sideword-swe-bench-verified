---
style: plain
---

## <module> {doc}
Extract reference documentation from the pypa/packaging source tree.

In the process of copying, some unused methods / classes were removed.
These include:

- parse()
- anything involving LegacyVersion

This software is made available under the terms of *either* of the licenses
found in LICENSE.APACHE or LICENSE.BSD. Contributions to this software is made
under the terms of *both* these licenses.

Vendored from:
- https://github.com/pypa/packaging/
- commit ba07d8287b4554754ac7178d177033ea3f75d489 (09/09/2021)


## <module>#import:collections {lead}
This file is dual licensed under the terms of the Apache License, Version
2.0, and the BSD License. See the LICENSE file in the root of this repository
for complete details.

## InfinityType {lead}
Vendored from https://github.com/pypa/packaging/blob/main/packaging/_structures.py

## InfiniteTypes {lead}
Vendored from https://github.com/pypa/packaging/blob/main/packaging/version.py

## InvalidVersion {doc}

    An invalid version was found, users should refer to PEP 440.
    

## _BaseVersion.__lt__ {lead}
Please keep the duplicated `isinstance` check
in the six comparisons hereunder
unless you find a way to avoid adding overhead function calls.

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
