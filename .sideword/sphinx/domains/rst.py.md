---
style: plain
---

## <module> {doc}
The reStructuredText domain.

## ReSTMarkup {doc}

    Description of generic reST markup.
    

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
