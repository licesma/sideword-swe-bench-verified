

__all__ = ['ScienceState']


class _ScienceStateContext:
    def __init__(self, parent, value):
        self._value = value
        self._parent = parent

    def __enter__(self):
        pass

    def __exit__(self, type, value, tb):
        self._parent._value = self._value

    def __repr__(self):
        value_repr, lb, _ = repr(self._parent._value).partition("\n")
        if lb:
            value_repr += "..."
        return f"<ScienceState {self._parent.__name__}: {value_repr}>"


class ScienceState:

    def __init__(self):
        raise RuntimeError("This class is a singleton.  Do not instantiate.")

    @classmethod
    def get(cls):
        return cls.validate(cls._value)

    @classmethod
    def set(cls, value):
        ctx = _ScienceStateContext(cls, cls._value)

        value = cls.validate(value)
        cls._value = value

        return ctx

    @classmethod
    def validate(cls, value):
        return value
