---
style: plain
---

## <module> {doc}

    sphinx.domains.math
    ~~~~~~~~~~~~~~~~~~~

    The math domain.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## MathDomain {doc}
Mathematics domain.

## MathDomain.initial_data#key:objects {trail}
labelid -> (docname, eqno)

## MathDomain.initial_data#key:has_equations {trail}
docname -> bool

## MathDomain.enumerable_nodes {lead}
node_class -> (figtype, title_getter)

## MathDomain.equations#return/arg:'objects' {trail}
labelid -> (docname, eqno)

## MathDomain.resolve_xref#if:docname/assign:node_id {lead}
TODO: perhaps use rather a sphinx-core provided prefix here?
