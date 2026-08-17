---
style: plain
---

## <module> {doc}
Handlers for additional ReST directives.

## nl_escape_re {lead}
RE to strip backslash escapes

## optional_int {doc}

    Check for an integer argument or None value; raise ``ValueError`` if not.
    

## ObjectDescription {doc}

    Directive to describe a class, function or similar object.  Not used
    directly, but subclassed (in domain-specific directives) to add custom
    behavior.
    

## ObjectDescription.doc_field_types {lead}
types of doc fields that this directive handles, see sphinx.util.docfields

## ObjectDescription.objtype {trail}
set when `run` method is called

## ObjectDescription._doc_field_type_map {lead}
Warning: this might be removed in future version. Don't touch this from extensions.

## ObjectDescription.get_signatures {doc}

        Retrieve the signatures to document from the directive arguments.  By
        default, signatures are given as arguments, one per line.
        

## ObjectDescription.get_signatures#if:self.config.strip_signature_backslash/return {lead}
remove backslashes to support (dummy) escapes; helps Vim highlighting

## ObjectDescription.handle_signature {doc}

        Parse the signature *sig* into individual nodes and append them to
        *signode*. If ValueError is raised, parsing is aborted and the whole
        *sig* is put into a single desc_name node.

        The return value should be a value that identifies the object.  It is
        passed to :meth:`add_target_and_index()` unchanged, and otherwise only
        used to skip duplicates.
        

## ObjectDescription.add_target_and_index {doc}

        Add cross-reference IDs and entries to self.indexnode, if applicable.

        *name* is whatever :meth:`handle_signature()` returned.
        

## ObjectDescription.add_target_and_index#return {trail}
do nothing by default

## ObjectDescription.before_content {doc}

        Called before parsing content. Used to set information about the current
        directive context on the build environment.
        

## ObjectDescription.transform_content {doc}

        Called after creating the content through nested parsing,
        but before the ``object-description-transform`` event is emitted,
        and before the info-fields are transformed.
        Can be used to manipulate the content.
        

## ObjectDescription.after_content {doc}

        Called after parsing content. Used to reset information about the
        current directive context on the build environment.
        

## ObjectDescription._object_hierarchy_parts {doc}

        Returns a tuple of strings, one entry for each part of the object's
        hierarchy (e.g. ``('module', 'submodule', 'Class', 'method')``). The
        returned tuple is used to properly nest children within parents in the
        table of contents, and can also be used within the
        :py:meth:`_toc_entry_name` method.

        This method must not be used outwith table of contents generation.
        

## ObjectDescription._toc_entry_name {doc}

        Returns the text of the table of contents entry for the object.

        This function is called once, in :py:meth:`run`, to set the name for the
        table of contents entry (a special attribute ``_toc_name`` is set on the
        object node, later used in
        ``environment.collectors.toctree.TocTreeCollector.process_doc().build_toc()``
        when the table of contents entries are collected).

        To support table of contents entries for their objects, domains must
        override this method, also respecting the configuration setting
        ``toc_object_entries_show_parents``. Domains must also override
        :py:meth:`_object_hierarchy_parts`, with one (string) entry for each part of the
        object's hierarchy. The result of this method is set on the signature
        node, and can be accessed as ``sig_node['_toc_parts']`` for use within
        this method. The resulting tuple is also used to properly nest children
        within parents in the table of contents.

        An example implementations of this method is within the python domain
        (:meth:`!PyObject._toc_entry_name`). The python domain sets the
        ``_toc_parts`` attribute within the :py:meth:`handle_signature()`
        method.
        

## ObjectDescription.run {doc}

        Main directive entry function, called by docutils upon encountering the
        directive.

        This directive is meant to be quite easily subclassable, so it delegates
        to several additional methods.  What it does:

        * find out if called as a domain-specific directive, set self.domain
        * create a `desc` node to fit all description inside
        * parse standard options, currently `noindex`
        * create an index node if needed as self.indexnode
        * parse all given signatures (as returned by self.get_signatures())
          using self.handle_signature(), which should either return a name
          or raise ValueError
        * add index entries using self.add_target_and_index()
        * parse the content and handle doc fields in it
        

## ObjectDescription.run#if:line is not None {lead}
If any options were specified to the directive,
self.state.document.current_line will at this point be set to
None.  To ensure nodes created as part of the signature have a line
number set, set the document's line number correctly.

Note that we need to subtract one from the line number since
note_source uses 0-based line numbers.

## ObjectDescription.run#assign:node['objtype'] {lead}
'desctype' is a backwards compatible attribute

## ObjectDescription.run#for:sig in signatures/assign:signode {lead}
add a signature node for each signature in the current unit
and add a reference target for it

## ObjectDescription.run#for:sig in signatures/try/assign:name {lead}
name can also be a tuple, e.g. (classname, objname);
this is strictly domain-specific (i.e. no assumptions may
be made in this base class)

## ObjectDescription.run#for:sig in signatures/try/except:ValueError/call:signode.clear {lead}
signature parsing failed

## ObjectDescription.run#for:sig in signatures/try/except:ValueError/continue {trail}
we don't want an index entry here

## ObjectDescription.run#for:sig in signatures/try/finally/if:self.env.app.config.toc_object_entries {lead}
Private attributes for ToC generation. Will be modified or removed
without notice.

## ObjectDescription.run#for:sig in signatures/if:name not in self.names/if:not noindex/call:self.add_target_and_index {lead}
only add target and index entry if this is the first
description of the object with this name in this desc block

## ObjectDescription.run#if:self.names/assign:self.env.temp_data['object'] {lead}
needed for association of version{added,changed} directives

## DefaultRole {doc}

    Set the default interpreted text role.  Overridden from docutils.
    

## DefaultDomain {doc}

    Directive to (re-)set the default domain for this source file.
    

## DefaultDomain.run#assign:self.env.temp_data['default_domain'] {lead}
if domain_name not in env.domains:
    # try searching by label
    for domain in env.domains.values():
        if domain.label.lower() == domain_name:
            domain_name = domain.name
            break

## setup#call:directives.register_directive~4 {lead}
new, more consistent, name
