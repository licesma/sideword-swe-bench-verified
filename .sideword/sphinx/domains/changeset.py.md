---
style: plain
---

## <module> {doc}

    sphinx.domains.changeset
    ~~~~~~~~~~~~~~~~~~~~~~~~

    The changeset domain.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## ChangeSet {lead}
TODO: move to typing.NamedTuple after dropping py35 support (see #5958)

## VersionChange {doc}

    Directive to describe a change/addition/deprecation in a specific version.
    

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
