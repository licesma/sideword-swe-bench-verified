---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
 This module defines custom errors and exceptions used in astropy.coordinates.


## RangeError {doc}

    Raised when some part of an angle is out of its valid range.
    

## BoundsError {doc}

    Raised when an angle is outside of its user-specified bounds.
    

## IllegalHourError {doc}

    Raised when an hour value is not in the range [0,24).

    Parameters
    ----------
    hour : int, float

    Examples
    --------

    .. code-block:: python

        if not 0 <= hr < 24:
           raise IllegalHourError(hour)
    

## IllegalHourWarning {doc}

    Raised when an hour value is 24.

    Parameters
    ----------
    hour : int, float
    

## IllegalMinuteError {doc}

    Raised when an minute value is not in the range [0,60].

    Parameters
    ----------
    minute : int, float

    Examples
    --------

    .. code-block:: python

        if not 0 <= min < 60:
            raise IllegalMinuteError(minute)

    

## IllegalMinuteWarning {doc}

    Raised when a minute value is 60.

    Parameters
    ----------
    minute : int, float
    

## IllegalSecondError {doc}

    Raised when an second value (time) is not in the range [0,60].

    Parameters
    ----------
    second : int, float

    Examples
    --------

    .. code-block:: python

        if not 0 <= sec < 60:
            raise IllegalSecondError(second)
    

## IllegalSecondWarning {doc}

    Raised when a second value is 60.

    Parameters
    ----------
    second : int, float
    

## UnitsError {lead}
TODO: consider if this should be used to `units`?

## UnitsError {doc}

    Raised if units are missing or invalid.
    

## ConvertError {doc}

    Raised if a coordinate system cannot be converted to another
    
