---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

The following are private functions, included here **FOR REFERENCE ONLY** since
the io registry cannot be displayed. These functions are registered into
:meth:`~astropy.cosmology.Cosmology.to_format` and
:meth:`~astropy.cosmology.Cosmology.from_format` and should only be accessed
via these methods.


## __all__ {trail}
nothing is publicly scoped

## from_mapping#assign:params/arg:map {trail}
so we are guaranteed to have a poppable map

## from_mapping#if:cosmology is None {lead}
get cosmology
1st from argument. Allows for override of the cosmology, if on file.
2nd from params. This MUST have the cosmology if 'kwargs' did not.

## from_mapping#if:cosmology is None/else/call:params.pop/arg:"cosmology" {trail}
pop, but don't use

## from_mapping#if:isinstance(cosmology, str) {lead}
if string, parse to class

## from_mapping#assign:ba {lead}
select arguments from mapping that are in the cosmo's signature.

## from_mapping#assign:ba {trail}
blank set of args

## from_mapping#call:ba.apply_defaults {trail}
fill in the defaults

## from_mapping#for:k in cosmology._init_signature.parameters.keys()/if:k in params {trail}
transfer argument, if in params

## from_mapping#assign:lastp {lead}
deal with remaining params. If there is a **kwargs use that, else
allow to transfer to metadata. Raise TypeError if can't.

## from_mapping#if:lastp.kind == 4 {trail}
variable keyword-only

## from_mapping#if:lastp.kind == 4/elif:move_to_meta {trail}
prefers current meta, which was explicitly set

## from_mapping#if:lastp.kind == 4/elif:move_to_meta/assign:meta {trail}
(None -> dict)

## from_mapping#if:lastp.kind == 4/elif:params {post}
else: pass  # no kwargs, no move-to-meta, and all the params are used

## to_mapping#assign:m["cosmology"] {lead}
start with the cosmology class & name

## to_mapping#assign:m["name"] {trail}
here only for dict ordering

## to_mapping#assign:meta/arg:cosmology.meta {trail}
metadata (mutable)

## to_mapping#if:move_from_meta/call:meta.pop~1 {lead}
Merge the mutable metadata. Since params are added later they will
be preferred in cases of overlapping keys. Likewise, need to pop
cosmology and name from meta.

## to_mapping#call:m.update {lead}
Add all the immutable inputs

## to_mapping#if:not move_from_meta {lead}
Lastly, add the metadata, if haven't already (above)

## to_mapping#if:not move_from_meta/assign:m["meta"] {trail}
TODO? should meta be type(cls)

## mapping_identify {doc}
Identify if object uses the mapping format.

    Returns
    -------
    bool
    

## <module>#call:convert_registry.register_reader {lead}
===================================================================
Register
