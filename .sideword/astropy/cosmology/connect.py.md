---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## readwrite_registry {lead}
==============================================================================
Read / Write

## CosmologyRead.__call__#if:self._cls is not Cosmology {lead}
so subclasses can override, also pass the class as a kwarg.
allows for `FlatLambdaCDM.read` and
`Cosmology.read(..., cosmology=FlatLambdaCDM)`

## CosmologyRead.__call__#if:self._cls is not Cosmology/call:kwargs.setdefault/arg:"cosmology" {trail}
set, if not present

## CosmologyRead.__call__#if:self._cls is not Cosmology/assign:valid {lead}
check that it is the correct cosmology, can be wrong if user
passes in e.g. `w0wzCDM.read(..., cosmology=FlatLambdaCDM)`

## convert_registry {lead}
==============================================================================
Format Interchange
for transforming instances, e.g. Cosmology <-> dict

## CosmologyFromFormat.__call__#if:self._cls is not Cosmology {lead}
so subclasses can override, also pass the class as a kwarg.
allows for `FlatLambdaCDM.read` and
`Cosmology.read(..., cosmology=FlatLambdaCDM)`

## CosmologyFromFormat.__call__#if:self._cls is not Cosmology/call:kwargs.setdefault/arg:"cosmology" {trail}
set, if not present

## CosmologyFromFormat.__call__#if:self._cls is not Cosmology/assign:valid {lead}
check that it is the correct cosmology, can be wrong if user
passes in e.g. `w0wzCDM.read(..., cosmology=FlatLambdaCDM)`
