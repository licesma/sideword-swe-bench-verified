
class Base:
    registry = {}

    def __new__(cls, *args, **kwargs):
        return cls

    def __init_subclass__(cls, **kwargs):
        if 'name' not in cls.__dict__:
            cls.name = cls.__name__.lower()

        Base.registry[cls.name] = cls
        super().__init_subclass__(**kwargs)

    @classmethod
    def parse(cls, s):

        raise NotImplementedError(
            f"Can not parse with {cls.__name__} format")

    @classmethod
    def to_string(cls, u):

        raise NotImplementedError(
            f"Can not output in {cls.__name__} format")
