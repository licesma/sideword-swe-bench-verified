
from __future__ import annotations

from typing import Any


class SphinxError(Exception):
    category = 'Sphinx error'


class SphinxWarning(SphinxError):
    category = 'Warning, treated as error'


class ApplicationError(SphinxError):
    category = 'Application error'


class ExtensionError(SphinxError):

    def __init__(
        self, message: str, orig_exc: Exception | None = None, modname: str | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.orig_exc = orig_exc
        self.modname = modname

    @property
    def category(self) -> str:  # type: ignore
        if self.modname:
            return 'Extension error (%s)' % self.modname
        else:
            return 'Extension error'

    def __repr__(self) -> str:
        if self.orig_exc:
            return f'{self.__class__.__name__}({self.message!r}, {self.orig_exc!r})'
        return f'{self.__class__.__name__}({self.message!r})'

    def __str__(self) -> str:
        parent_str = super().__str__()
        if self.orig_exc:
            return f'{parent_str} (exception: {self.orig_exc})'
        return parent_str


class BuildEnvironmentError(SphinxError):
    category = 'BuildEnvironment error'


class ConfigError(SphinxError):
    category = 'Configuration error'


class DocumentError(SphinxError):
    category = 'Document error'


class ThemeError(SphinxError):
    category = 'Theme error'


class VersionRequirementError(SphinxError):
    category = 'Sphinx version error'


class SphinxParallelError(SphinxError):

    category = 'Sphinx parallel build error'

    def __init__(self, message: str, traceback: Any) -> None:
        self.message = message
        self.traceback = traceback

    def __str__(self) -> str:
        return self.message


class PycodeError(Exception):

    def __str__(self) -> str:
        res = self.args[0]
        if len(self.args) > 1:
            res += ' (exception was: %r)' % self.args[1]
        return res


class NoUri(Exception):
    pass


class FiletypeNotFoundError(Exception):
    pass
