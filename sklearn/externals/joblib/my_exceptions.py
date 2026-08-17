from ._compat import PY3_OR_LATER


class JoblibException(Exception):
    def __init__(self, *args):
        Exception.__init__(self, *args)

    def __repr__(self):
        if hasattr(self, 'args') and len(self.args) > 0:
            message = self.args[0]
        else:
            message = ''

        name = self.__class__.__name__
        return '%s\n%s\n%s\n%s' % (name, 75 * '_', message, 75 * '_')

    __str__ = __repr__


class TransportableException(JoblibException):

    def __init__(self, message, etype):
        JoblibException.__init__(self, message, etype)
        self.message = message
        self.etype = etype

    def unwrap(self, context_message=""):
        report = """\
%s
---------------------------------------------------------------------------
Joblib worker traceback:
---------------------------------------------------------------------------
%s""" % (context_message, self.message)
        exception_type = _mk_exception(self.etype)[0]
        return exception_type(report)


class WorkerInterrupt(Exception):
    pass


_exception_mapping = dict()


def _mk_exception(exception, name=None):
    if issubclass(exception, JoblibException):
        return exception, exception.__name__

    if name is None:
        name = exception.__name__
    this_name = 'Joblib%s' % name
    if this_name in _exception_mapping:
        this_exception = _exception_mapping[this_name]
    else:
        if exception is Exception:
            return JoblibException, this_name
        try:
            this_exception = type(
                this_name, (JoblibException, exception), {})
            _exception_mapping[this_name] = this_exception
        except TypeError:
            this_exception = JoblibException

    return this_exception, this_name


def _mk_common_exceptions():
    namespace = dict()
    if PY3_OR_LATER:
        import builtins as _builtin_exceptions
        common_exceptions = filter(
            lambda x: x.endswith('Error'),
            dir(_builtin_exceptions))
    else:
        import exceptions as _builtin_exceptions
        common_exceptions = dir(_builtin_exceptions)

    for name in common_exceptions:
        obj = getattr(_builtin_exceptions, name)
        if isinstance(obj, type) and issubclass(obj, BaseException):
            this_obj, this_name = _mk_exception(obj, name=name)
            namespace[this_name] = this_obj
    return namespace


locals().update(_mk_common_exceptions())
