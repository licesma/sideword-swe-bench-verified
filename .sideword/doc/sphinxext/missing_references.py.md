---
style: plain
---

## <module> {doc}

This is a sphinx extension to freeze your broken reference problems
when using ``nitpicky = True``.

The basic operation is:

1. Add this extension to your ``conf.py`` extensions.
2. Add ``missing_references_write_json = True`` to your ``conf.py``
3. Run sphinx-build. It will generate ``missing-references.json``
    next to your ``conf.py``.
4. Remove ``missing_references_write_json = True`` from your
    ``conf.py`` (or set it to ``False``)
5. Run sphinx-build again, and ``nitpick_ignore`` will
    contain all of the previously failed references.



## MissingReferenceFilter {doc}

    A logging filter designed to record missing reference warning messages
    for use by this extension
    

## record_missing_reference_handler {doc}

    When the sphinx app notices a missing reference, it emits an
    event which calls this function. This function records the missing
    references for analysis at the end of the sphinx build.
    

## record_missing_reference_handler#if:not app.config.missing_references_enabled/return {lead}
no-op when we are disabled.

## get_location {doc}

    Given a docutils node and a sphinx application, return a string
    representation of the source location of this node.

    Usually, this will be of the form "path/to/file:linenumber". Two
    special values can be emitted, "<external>" for paths which are
    not contained in this source tree (e.g. docstrings included from
    other modules) or "<unknown>", indicating that the sphinx application
    cannot locate the original source file (usually because an extension
    has injected text into the sphinx parsing engine).
    

## get_location#if:source/assign:path, *post {lead}
'source' can have the form '/some/path:docstring of some.api' but the
colons are forbidden on windows, but on posix just passes through.

## get_location#if:source/assign:basepath {lead}
We locate references relative to the parent of the doc
directory, which for matplotlib, will be the root of the
matplotlib repo. When matplotlib is not an editable install
weird things will happen, but we can't totally recover from
that.

## get_location#if:source/try/except:ValueError/assign:path {lead}
Sometimes docs directly contain e.g. docstrings
from installed modules, and we record those as
<external> so as to be independent of where the
module was installed

## get_location#if:source/assign:path {lead}
Ensure that all reported paths are POSIX so that docs
on windows result in the same warnings in the JSON file.

## _truncate_location {doc}

    Cuts off anything after the first colon in location strings.

    This allows for easy comparison even when line numbers change
    (as they do regularly).
    

## _warn_unused_missing_references#assign:basepath {lead}
We can only warn if we are building from a source install
otherwise, we just have to skip this step.

## _warn_unused_missing_references#assign:references_ignored {lead}
This is a dictionary of {(domain_type, target): locations}

## _warn_unused_missing_references#for:(domain_type, target), locations in references_ignored.items() {lead}
Warn about any reference which is no longer missing.

## _warn_unused_missing_references#for:(domain_type, target), locations in references_ignored.items()/for:ignored_reference_location in locations {lead}
For each ignored reference location, ensure a missing reference
was observed. If it wasn't observed, issue a warning.

## save_missing_references_handler {doc}

    At the end of the sphinx build, check that all lines of the existing JSON
    file are still necessary.

    If the configuration value ``missing_references_write_json`` is set
    then write a new JSON file containing missing references.
    

## save_missing_references_handler#if:not app.config.missing_references_enabled/return {lead}
no-op when we are disabled.

## _write_missing_references_json {doc}

    Convert ignored references to a format which we can write as JSON

    Convert from ``{(domain_type, target): locations}`` to
    ``{domain_type: {target: locations}}`` since JSON can't serialize tuples.
    

## _write_missing_references_json#assign:transformed_records {lead}
Sorting records and keys avoids needlessly big diffs when
missing_references.json is regenerated.

## _read_missing_references_json {doc}

    Convert from the JSON file to the form used internally by this
    extension.

    The JSON file is stored as ``{domain_type: {target: [locations,]}}``
    since JSON can't store dictionary keys which are tuples. We convert
    this back to ``{(domain_type, target):[locations]}`` for internal use.

    

## prepare_missing_references_handler {doc}

    Handler called to initialize this extension once the configuration
    is ready.

    Reads the missing references file and populates ``nitpick_ignore`` if
    appropriate.
    

## prepare_missing_references_handler#if:not app.config.missing_references_enabled/return {lead}
no-op when we are disabled.

## prepare_missing_references_handler#for:handler in sphinx_logger.handlers/if:isinstance(handler, sphinx_logging.WarningStreamHandler) and missing_reference_filter not in handler.filters/call:handler.filters.insert {lead}
This *must* be the first filter, because subsequent filters
throw away the node information and then we can't identify
the reference uniquely.

## prepare_missing_references_handler#if:not app.config.missing_references_write_json {lead}
If we are going to re-write the JSON file, then don't suppress missing
reference warnings. We want to record a full list of missing references
for use later. Otherwise, add all known missing references to
``nitpick_ignore```
