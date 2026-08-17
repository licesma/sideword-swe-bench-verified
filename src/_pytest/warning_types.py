from typing import Any
from typing import Generic
from typing import Type
from typing import TypeVar

import attr

from _pytest.compat import final


class PytestWarning(UserWarning):

    __module__ = "pytest"


@final
class PytestAssertRewriteWarning(PytestWarning):

    __module__ = "pytest"


@final
class PytestCacheWarning(PytestWarning):

    __module__ = "pytest"


@final
class PytestConfigWarning(PytestWarning):

    __module__ = "pytest"


@final
class PytestCollectionWarning(PytestWarning):

    __module__ = "pytest"


class PytestDeprecationWarning(PytestWarning, DeprecationWarning):

    __module__ = "pytest"


@final
class PytestRemovedIn8Warning(PytestDeprecationWarning):

    __module__ = "pytest"


@final
class PytestReturnNotNoneWarning(PytestDeprecationWarning):

    __module__ = "pytest"


@final
class PytestExperimentalApiWarning(PytestWarning, FutureWarning):

    __module__ = "pytest"

    @classmethod
    def simple(cls, apiname: str) -> "PytestExperimentalApiWarning":
        return cls(
            "{apiname} is an experimental api that may change over time".format(
                apiname=apiname
            )
        )


@final
class PytestUnhandledCoroutineWarning(PytestWarning):

    __module__ = "pytest"


@final
class PytestUnknownMarkWarning(PytestWarning):

    __module__ = "pytest"


@final
class PytestUnraisableExceptionWarning(PytestWarning):

    __module__ = "pytest"


@final
class PytestUnhandledThreadExceptionWarning(PytestWarning):

    __module__ = "pytest"


_W = TypeVar("_W", bound=PytestWarning)


@final
@attr.s(auto_attribs=True)
class UnformattedWarning(Generic[_W]):

    category: Type["_W"]
    template: str

    def format(self, **kwargs: Any) -> _W:
        return self.category(self.template.format(**kwargs))
