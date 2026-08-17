---
style: plain
---

## <module> {doc}

    sphinx.domains.rst
    ~~~~~~~~~~~~~~~~~~

    The reStructuredText domain.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## ReSTMarkup {doc}

    Description of generic reST markup.
    

## ReSTMarkup.add_target_and_index#assign:old_node_id {lead}
Assign old styled node_id not to break old hyperlinks (if possible)
Note: Will be removed in Sphinx-5.0 (RemovedInSphinx50Warning)

## ReSTMarkup.make_old_id {doc}
Generate old styled node_id for reST markups.

        .. note:: Old Styled node_id was used until Sphinx-3.0.
                  This will be removed in Sphinx-5.0.
        

## parse_directive {doc}
Parse a directive signature.

    Returns (directive, arguments) string tuple.  If no arguments are given,
    returns (directive, '').
    

## parse_directive#if:not dir.startswith('.')/return {lead}
Assume it is a directive without syntax

## ReSTDirective {doc}

    Description of a reST directive.
    

## ReSTDirectiveOption {doc}

    Description of an option for reST directive.
    

## ReSTDirectiveOption.add_target_and_index#assign:old_node_id {lead}
Assign old styled node_id not to break old hyperlinks (if possible)
Note: Will be removed in Sphinx-5.0 (RemovedInSphinx50Warning)

## ReSTDirectiveOption.make_old_id {doc}
Generate old styled node_id for directive options.

        .. note:: Old Styled node_id was used until Sphinx-3.0.
                  This will be removed in Sphinx-5.0.
        

## ReSTRole {doc}

    Description of a reST role.
    

## ReSTDomain {doc}
ReStructuredText domain.

## ReSTDomain.initial_data#key:objects {trail}
fullname -> docname, objtype

## ReSTDomain.objects#return/arg:'objects' {trail}
(objtype, fullname) -> (docname, node_id)

## ReSTDomain.merge_domaindata#for:(typ, name), (doc, node_id) in otherdata['objects'].items() {lead}
XXX check duplicates
