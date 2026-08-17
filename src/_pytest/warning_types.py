import attr


class PytestWarning(UserWarning):
    pass


class PytestAssertRewriteWarning(PytestWarning):
    pass


class PytestCacheWarning(PytestWarning):
    pass


class PytestConfigWarning(PytestWarning):
    pass


class PytestCollectionWarning(PytestWarning):
    pass


class PytestDeprecationWarning(PytestWarning, DeprecationWarning):
    pass


class PytestExperimentalApiWarning(PytestWarning, FutureWarning):

    @classmethod
    def simple(cls, apiname):
        return cls(
            "{apiname} is an experimental api that may change over time".format(
                apiname=apiname
            )
        )


class PytestUnhandledCoroutineWarning(PytestWarning):
    pass


class PytestUnknownMarkWarning(PytestWarning):
    pass


class RemovedInPytest4Warning(PytestDeprecationWarning):
    pass


@attr.s
class UnformattedWarning(object):

    category = attr.ib()
    template = attr.ib()

    def format(self, **kwargs):
        return self.category(self.template.format(**kwargs))


PYTESTER_COPY_EXAMPLE = PytestExperimentalApiWarning.simple("testdir.copy_example")
