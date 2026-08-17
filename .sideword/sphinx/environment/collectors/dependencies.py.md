---
style: plain
---

## <module> {doc}

    sphinx.environment.collectors.dependencies
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    The dependencies collector components for sphinx.environment.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## DependenciesCollector {doc}
dependencies collector for sphinx.environment.

## DependenciesCollector.process_doc {doc}
Process docutils-generated dependency info.

## DependenciesCollector.process_doc#for:dep in deps.list/if:isinstance(dep, bytes) {lead}
the dependency path is relative to the working dir, so get
one relative to the srcdir
