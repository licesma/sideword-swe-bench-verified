
from __future__ import annotations


class UnrecognizedArgumentAction(Exception):
    pass


class _UnrecognizedOptionError(Exception):

    def __init__(self, options: list[str], *args: object) -> None:
        self.options = options
        super().__init__(*args)


class ArgumentPreprocessingError(Exception):
    pass
