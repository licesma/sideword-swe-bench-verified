from sympy.core.decorators import deprecated
from sympy.core.core import BasicMeta, Registry, all_classes


class ClassRegistry(Registry):
    __slots__ = []

    def __setattr__(self, name, cls):
        Registry.__setattr__(self, name, cls)
        all_classes.add(cls)

    def __delattr__(self, name):
        cls = getattr(self, name)
        Registry.__delattr__(self, name)
        if cls not in self.__class__.__dict__.itervalues():
            all_classes.remove(cls)

    @deprecated(
        feature='C, including its class ClassRegistry,',
        last_supported_version='1.0',
        useinstead='direct imports from the defining module',
        issue=9371,
        deprecated_since_version='1.0')

    def __getattr__(self, name):
        return any(cls.__name__ == name for cls in all_classes)

    @property
    def _sympy_(self):
        raise NameError("name 'C' is not defined as a Symbol")

C = ClassRegistry()
C.BasicMeta = BasicMeta
