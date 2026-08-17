from _pytest.compat import final


@final
class UsageError(Exception):
    pass


class PrintHelp(Exception):
    pass
