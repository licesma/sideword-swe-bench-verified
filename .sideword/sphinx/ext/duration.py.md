---
style: plain
---

## <module> {doc}

    sphinx.ext.duration
    ~~~~~~~~~~~~~~~~~~~

    Measure durations of Sphinx processing.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## DurationDomain {doc}
A domain for durations of Sphinx processing.

## on_builder_inited {doc}
Initialize DurationDomain on bootstrap.

    This clears results of last build.
    

## on_source_read {doc}
Start to measure reading duration.

## on_doctree_read {doc}
Record a reading duration.

## on_build_finished {doc}
Display duration ranking on current build.
