---
style: plain
---

## <module> {doc}

    sphinx.directives
    ~~~~~~~~~~~~~~~~~

    Handlers for additional ReST directives.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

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
        

## ObjectDescription.run#assign:node['objtype'] {lead}
'desctype' is a backwards compatible attribute

## ObjectDescription.run#for:i, sig in enumerate(signatures)/assign:signode {lead}
add a signature node for each signature in the current unit
and add a reference target for it

## ObjectDescription.run#for:i, sig in enumerate(signatures)/try/assign:name {lead}
name can also be a tuple, e.g. (classname, objname);
this is strictly domain-specific (i.e. no assumptions may
be made in this base class)

## ObjectDescription.run#for:i, sig in enumerate(signatures)/try/except:ValueError/call:signode.clear {lead}
signature parsing failed

## ObjectDescription.run#for:i, sig in enumerate(signatures)/try/except:ValueError/continue {trail}
we don't want an index entry here

## ObjectDescription.run#for:i, sig in enumerate(signatures)/if:name not in self.names/if:not noindex/call:self.add_target_and_index {lead}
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
