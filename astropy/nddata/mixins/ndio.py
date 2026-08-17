

from ...io import registry as io_registry

__all__ = ['NDIOMixin']


class NDIOMixin:

    @classmethod
    def read(cls, *args, **kwargs):
        return io_registry.read(cls, *args, **kwargs)

    def write(self, *args, **kwargs):
        io_registry.write(self, *args, **kwargs)
