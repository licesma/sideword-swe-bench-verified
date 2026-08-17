---
style: plain
---

## <module> {doc}

    sphinx.extension
    ~~~~~~~~~~~~~~~~

    Utilities for Sphinx extensions.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:sphinx.application {lead}
For type annotation

## Extension.parallel_read_safe {lead}
The extension supports parallel read or not.  The default value
is ``None``.  It means the extension does not tell the status.
It will be warned on parallel reading.

## Extension.parallel_write_safe {lead}
The extension supports parallel write or not.  The default value
is ``True``.  Sphinx writes parallelly documents even if
the extension does not tell its status.

## verify_needs_extensions {doc}
Verify the required Sphinx extensions are loaded.
