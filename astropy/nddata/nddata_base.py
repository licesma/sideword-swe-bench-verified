

from abc import ABCMeta, abstractmethod

__all__ = ["NDDataBase"]


class NDDataBase(metaclass=ABCMeta):

    @abstractmethod
    def __init__(self):
        pass

    @property
    @abstractmethod
    def data(self):
        pass

    @property
    @abstractmethod
    def mask(self):
        return None

    @property
    @abstractmethod
    def unit(self):
        return None

    @property
    @abstractmethod
    def wcs(self):
        return None

    @property
    def psf(self):
        return None

    @property
    @abstractmethod
    def meta(self):
        return None

    @property
    @abstractmethod
    def uncertainty(self):
        return None
