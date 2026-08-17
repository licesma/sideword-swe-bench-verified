import warnings

from asdf.exceptions import AsdfDeprecationWarning

with warnings.catch_warnings():
    warnings.filterwarnings(
        "ignore",
        category=AsdfDeprecationWarning,
        message=r"asdf.types is deprecated.*",
    )
    from asdf.types import CustomType, ExtensionTypeMeta

from astropy.io.misc.asdf.deprecation import create_asdf_deprecation_warning

__all__ = ["AstropyType", "AstropyAsdfType"]

_TYPE_BASE_CLASS_NAMES = {"PolynomialTypeBase"}

_astropy_types = set()
_astropy_asdf_types = set()


class AstropyTypeMeta(ExtensionTypeMeta):

    def __new__(mcls, name, bases, attrs):
        cls = super().__new__(mcls, name, bases, attrs)
        if cls.__name__ not in _TYPE_BASE_CLASS_NAMES:
            if cls.organization == "astropy.org" and cls.standard == "astropy":
                _astropy_types.add(cls)
            elif cls.organization == "stsci.edu" and cls.standard == "asdf":
                _astropy_asdf_types.add(cls)

        return cls


with warnings.catch_warnings():
    warnings.filterwarnings(
        "ignore",
        category=AsdfDeprecationWarning,
        message=r".*from astropy.io.misc.asdf.* subclasses the deprecated CustomType .*",
    )

    class AstropyType(CustomType, metaclass=AstropyTypeMeta):

        organization = "astropy.org"
        standard = "astropy"

        @classmethod
        def to_tree_tagged(cls, node, ctx):
            warnings.warn(create_asdf_deprecation_warning())
            return super().to_tree_tagged(node, ctx)

        @classmethod
        def from_tree_tagged(cls, tree, ctx):
            warnings.warn(create_asdf_deprecation_warning())
            return super().from_tree_tagged(tree, ctx)

    class AstropyAsdfType(CustomType, metaclass=AstropyTypeMeta):

        organization = "stsci.edu"
        standard = "asdf"

        @classmethod
        def to_tree_tagged(cls, node, ctx):
            warnings.warn(create_asdf_deprecation_warning())
            return super().to_tree_tagged(node, ctx)

        @classmethod
        def from_tree_tagged(cls, tree, ctx):
            warnings.warn(create_asdf_deprecation_warning())
            return super().from_tree_tagged(tree, ctx)
