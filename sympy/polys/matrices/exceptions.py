
from sympy.matrices.common import (NonInvertibleMatrixError,
    NonSquareMatrixError, ShapeError)


class DDMError(Exception):
    pass


class DDMBadInputError(DDMError):
    pass


class DDMDomainError(DDMError):
    pass


class DDMShapeError(DDMError):
    pass


__all__ = [
    'DDMError', 'DDMShapeError', 'DDMDomainError',

    'NonSquareMatrixError', 'NonInvertibleMatrixError', 'ShapeError',
]
