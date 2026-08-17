# -*- coding: utf-8 -*-

import six

from asdf.asdftypes import CustomType, ExtensionTypeMeta


__all__ = ['AstropyType', 'AstropyAsdfType']


_astropy_types = set()
_astropy_asdf_types = set()


class AstropyTypeMeta(ExtensionTypeMeta):
    def __new__(mcls, name, bases, attrs):
        cls = super(AstropyTypeMeta, mcls).__new__(mcls, name, bases, attrs)
        if cls.organization == 'astropy.org' and cls.standard == 'astropy':
            _astropy_types.add(cls)
        elif cls.organization == 'stsci.edu' and cls.standard == 'asdf':
            _astropy_asdf_types.add(cls)

        return cls


@six.add_metaclass(AstropyTypeMeta)
class AstropyType(CustomType):
    organization = 'astropy.org'
    standard = 'astropy'


@six.add_metaclass(AstropyTypeMeta)
class AstropyAsdfType(CustomType):
    organization = 'stsci.edu'
    standard = 'asdf'
