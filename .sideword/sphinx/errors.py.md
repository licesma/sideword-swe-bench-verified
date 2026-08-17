---
style: plain
---

## <module> {doc}

    sphinx.errors
    ~~~~~~~~~~~~~

    Contains SphinxError and a few subclasses (in an extra module to avoid
    circular import problems).

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## SphinxError {doc}
Base class for Sphinx errors.

    This is the base class for "nice" exceptions.  When such an exception is
    raised, Sphinx will abort the build and present the exception category and
    message to the user.

    Extensions are encouraged to derive from this exception for their custom
    errors.

    Exceptions *not* derived from :exc:`SphinxError` are treated as unexpected
    and shown to the user with a part of the traceback (and the full traceback
    saved in a temporary file).

    .. attribute:: category

       Description of the exception "category", used in converting the
       exception to a string ("category: message").  Should be set accordingly
       in subclasses.
    

## SphinxWarning {doc}
Warning, treated as error.

## ApplicationError {doc}
Application initialization error.

## ExtensionError {doc}
Extension error.

## BuildEnvironmentError {doc}
BuildEnvironment error.

## ConfigError {doc}
Configuration error.

## DocumentError {doc}
Document error.

## ThemeError {doc}
Theme error.

## VersionRequirementError {doc}
Incompatible Sphinx version error.

## SphinxParallelError {doc}
Sphinx parallel build error.

## PycodeError {doc}
Pycode Python source code analyser error.

## NoUri {doc}
Raised by builder.get_relative_uri() or from missing-reference handlers
    if there is no URI available.

## FiletypeNotFoundError {doc}
Raised by get_filetype() if a filename matches no source suffix.
