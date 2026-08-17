---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:abc {lead}
Note: This file incldues code dervived from pywcsgrid2

This file contains Matplotlib transformation objects (e.g. from pixel to world
coordinates, but also world-to-world).

## CurvedTransform {doc}

    Abstract base class for non-affine curved transforms
    

## CurvedTransform.transform_path {doc}

        Transform a Matplotlib Path

        Parameters
        ----------
        path : :class:`~matplotlib.path.Path`
            The path to transform

        Returns
        -------
        path : :class:`~matplotlib.path.Path`
            The resulting path
        

## WCSWorld2PixelTransform {doc}

    WCS transformation from world to pixel coordinates
    

## WCSWorld2PixelTransform.transform {doc}

        Transform world to pixel coordinates. You should pass in a NxM array
        where N is the number of points to transform, and M is the number of
        dimensions in the WCS. This then returns the (x, y) pixel coordinates
        as a Nx2 array.
        

## WCSWorld2PixelTransform.inverted {doc}

        Return the inverse of the transform
        

## WCSPixel2WorldTransform {doc}

    WCS transformation from pixel to world coordinates
    

## WCSPixel2WorldTransform.get_coord_slices {doc}

        Get a coordinate slice
        

## WCSPixel2WorldTransform.transform {doc}

        Transform pixel to world coordinates. You should pass in a Nx2 array
        of (x, y) pixel coordinates to transform to world coordinates. This
        will then return an NxM array where M is the number of dimensions in
        the WCS
        

## WCSPixel2WorldTransform.transform#assign:pixel_check {lead}
At the moment, one has to manually check that the transformation
round-trips, otherwise it should be considered invalid.

## WCSPixel2WorldTransform.inverted {doc}

        Return the inverse of the transform
        

## CoordinateTransform.transform {doc}

        Transform one set of coordinates to another
        

## CoordinateTransform.transform#with:np.errstate(all='ignore') {lead}
We often need to transform arrays that contain NaN values, and filtering
out the NaN values would have a performance hit, so instead we just pass
on all values and just ignore Numpy warnings

## CoordinateTransform.inverted {doc}

        Return the inverse of the transform
        
