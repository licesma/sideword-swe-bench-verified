---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Implements rotations, including spherical rotations as defined in WCS Paper II
[1]_

`RotateNative2Celestial` and `RotateCelestial2Native` follow the convention in
WCS Paper II to rotate to/from a native sphere and the celestial sphere.

The implementation uses `EulerAngleRotation`. The model parameters are
three angles: the longitude (``lon``) and latitude (``lat``) of the fiducial point
in the celestial system (``CRVAL`` keywords in FITS), and the longitude of the celestial
pole in the native system (``lon_pole``). The Euler angles are ``lon+90``, ``90-lat``
and ``-(lon_pole-90)``.


References
----------
.. [1] Calabretta, M.R., Greisen, E.W., 2002, A&A, 395, 1077 (Paper II)


## _EulerRotation {doc}

    Base class which does the actual computation.
    

## _EulerRotation.rotation_matrix_from_angle {doc}

        Clockwise rotation matrix.

        Parameters
        ----------
        angle : float
            Rotation angle in radians.
        

## _EulerRotation.input_units {doc}
 Input units. 

## _EulerRotation.return_units {doc}
 Output units. 

## EulerAngleRotation {doc}

    Implements Euler angle intrinsic rotations.

    Rotates one coordinate system into another (fixed) coordinate system.
    All coordinate systems are right-handed. The sign of the angles is
    determined by the right-hand rule..

    Parameters
    ----------
    phi, theta, psi : float or `~astropy.units.Quantity`
        "proper" Euler angles in deg.
        If floats, they should be in deg.
    axes_order : str
        A 3 character string, a combination of 'x', 'y' and 'z',
        where each character denotes an axis in 3D space.
    

## _SkyRotation {doc}

    Base class for RotateNative2Celestial and RotateCelestial2Native.
    

## RotateNative2Celestial {doc}

    Transform from Native to Celestial Spherical Coordinates.

    Parameters
    ----------
    lon : float or or `~astropy.units.Quantity`
        Celestial longitude of the fiducial point.
    lat : float or or `~astropy.units.Quantity`
        Celestial latitude of the fiducial point.
    lon_pole : float or or `~astropy.units.Quantity`
        Longitude of the celestial pole in the native system.

    Notes
    -----
    If ``lon``, ``lat`` and ``lon_pole`` are numerical values they should be in units of deg.
    

## RotateNative2Celestial.inputs {lead}
: Inputs are angles on the native sphere

## RotateNative2Celestial.outputs {lead}
: Outputs are angles on the celestial sphere

## RotateNative2Celestial.input_units {doc}
 Input units. 

## RotateNative2Celestial.return_units {doc}
 Output units. 

## RotateNative2Celestial.evaluate {doc}

        Parameters
        ----------
        phi_N, theta_N : float (deg) or `~astropy.units.Quantity`
            Angles in the Native coordinate system.
        lon, lat, lon_pole : float (in deg) or `~astropy.units.Quantity`
            Parameter values when the model was initialized.

        Returns
        -------
        alpha_C, delta_C : float (deg) or `~astropy.units.Quantity`
            Angles on the Celestial sphere.
        

## RotateNative2Celestial.evaluate#if:isinstance(lon, u.Quantity) {lead}
The values are in radians since they have already been through the setter.

## RotateNative2Celestial.evaluate#assign:phi {lead}
Convert to Euler angles

## RotateNative2Celestial.inverse#return {lead}
convert to angles on the celestial sphere

## RotateCelestial2Native {doc}

    Transform from Celestial to Native Spherical Coordinates.

    Parameters
    ----------
    lon : float or or `~astropy.units.Quantity`
        Celestial longitude of the fiducial point.
    lat : float or or `~astropy.units.Quantity`
        Celestial latitude of the fiducial point.
    lon_pole : float or or `~astropy.units.Quantity`
        Longitude of the celestial pole in the native system.

    Notes
    -----
    If ``lon``, ``lat`` and ``lon_pole`` are numerical values they should be in units of deg.
    

## RotateCelestial2Native.inputs {lead}
: Inputs are angles on the celestial sphere

## RotateCelestial2Native.outputs {lead}
: Outputs are angles on the native sphere

## RotateCelestial2Native.input_units {doc}
 Input units. 

## RotateCelestial2Native.return_units {doc}
 Output units. 

## RotateCelestial2Native.evaluate {doc}

        Parameters
        ----------
        alpha_C, delta_C : float (deg) or `~astropy.units.Quantity`
            Angles in the Celestial coordinate frame.
        lon, lat, lon_pole : float (deg) or `~astropy.units.Quantity`
            Parameter values when the model was initialized.

        Returns
        -------
        phi_N, theta_N : float (deg) or `~astropy.units.Quantity`
            Angles on the Native sphere.

        

## RotateCelestial2Native.evaluate#assign:phi {lead}
Convert to Euler angles

## Rotation2D {doc}

    Perform a 2D rotation given an angle.

    Positive angles represent a counter-clockwise rotation and vice-versa.

    Parameters
    ----------
    angle : float or `~astropy.units.Quantity`
        Angle of rotation (if float it should be in deg).
    

## Rotation2D.inverse {doc}
Inverse rotation.

## Rotation2D.evaluate {doc}

        Rotate (x, y) about ``angle``.

        Parameters
        ----------
        x, y : ndarray-like
            Input quantities
        angle : float (deg) or `~astropy.units.Quantity`
            Angle of rotations.

        

## Rotation2D.evaluate#assign:orig_shape {lead}
Note: If the original shape was () (an array scalar) convert to a
1-element 1-D array on output for consistency with most other models
