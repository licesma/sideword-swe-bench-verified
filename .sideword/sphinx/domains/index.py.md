---
style: plain
---

## <module> {doc}

    sphinx.domains.index
    ~~~~~~~~~~~~~~~~~~~~

    The index domain.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## IndexDomain {doc}
Mathematics domain.

## IndexDomain.process_doc {doc}
Process a document after it is read by the environment.

## IndexDirective {doc}

    Directive to add entries to the index.
    

## IndexRole.run#if:self.has_explicit_title/assign:title {lead}
if an explicit target is given, process it as a full entry

## IndexRole.run#if:self.has_explicit_title/else/if:self.target.startswith('!') {lead}
otherwise we just create a single entry
