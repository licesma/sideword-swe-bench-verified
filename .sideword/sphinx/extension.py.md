---
style: sphinx
---

## <module> {doc}
Utilities for Sphinx extensions.

## Extension.parallel_read_safe {lead}
The extension supports parallel read or not.  The default value
is ``None``.  It means the extension does not tell the status.
It will be warned on parallel reading.

## Extension.parallel_write_safe {lead}
The extension supports parallel write or not.  The default value
is ``True``.  Sphinx writes parallelly documents even if
the extension does not tell its status.

## verify_needs_extensions {doc}
Check that extensions mentioned in :confval:`needs_extensions` satisfy the version
    requirement, and warn if an extension is not loaded.

    Warns if an extension in :confval:`needs_extension` is not loaded.

    :raises VersionRequirementError: if the version of an extension in
    :confval:`needs_extension` is unknown or older than the required version.
    
