---
style: plain
---

## <module> {doc}
The changeset domain.

## VersionChange {doc}

    Directive to describe a change/addition/deprecation in a specific version.
    

## VersionChange.run#if:len(node) > 0 and isinstance(node[0], nodes.paragraph)/if:node[0].rawsource {lead}
the contents start with a paragraph

## VersionChange.run#if:len(node) > 0 and isinstance(node[0], nodes.paragraph)/if:node[0].rawsource/assign:content~1 {lead}
make the first paragraph translatable

## VersionChange.run#if:len(node) > 0 and isinstance(node[0], nodes.paragraph)/elif:len(node) > 0/assign:para {lead}
the contents do not starts with a paragraph

## VersionChange.run#if:len(node) > 0 and isinstance(node[0], nodes.paragraph)/else/assign:para {lead}
the contents are empty

## ChangeSetDomain {doc}
Domain for changesets.

## ChangeSetDomain.initial_data#key:changes {trail}
version -> list of ChangeSet

## ChangeSetDomain.changesets#return/arg:'changes' {trail}
version -> list of ChangeSet

## ChangeSetDomain.merge_domaindata#for:version, otherchanges in otherdata['changes'].items() {lead}
XXX duplicates?

## ChangeSetDomain.process_doc#pass {trail}
nothing to do here. All changesets are registered on calling directive.
