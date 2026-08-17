---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:abc {lead}
Note: This file includes code derived from pywcsgrid2

This file contains Matplotlib transformation objects (e.g. from pixel to world
coordinates, but also world-to-world).

## CurvedTransform {doc}

    Abstract base class for non-affine curved transforms.
    

## CurvedTransform.transform_path {doc}

        Transform a Matplotlib Path.

        Parameters
        ----------
        path : :class:`~matplotlib.path.Path`
            The path to transform

        Returns
        -------
        path : :class:`~matplotlib.path.Path`
            The resulting path
        

## CoordinateTransform.transform {doc}

        Transform one set of coordinates to another.
        

## CoordinateTransform.transform#with:np.errstate(all="ignore") {lead}
We often need to transform arrays that contain NaN values, and filtering
out the NaN values would have a performance hit, so instead we just pass
on all values and just ignore Numpy warnings

## CoordinateTransform.inverted {doc}

        Return the inverse of the transform.
        

## World2PixelTransform {doc}

    Base transformation from world to pixel coordinates.
    

## World2PixelTransform.input_dims {doc}

        The number of input world dimensions.
        

## World2PixelTransform.transform {doc}

        Transform world to pixel coordinates. You should pass in a NxM array
        where N is the number of points to transform, and M is the number of
        dimensions. This then returns the (x, y) pixel coordinates
        as a Nx2 array.
        

## World2PixelTransform.inverted {doc}

        Return the inverse of the transform.
        

## Pixel2WorldTransform {doc}

    Base transformation from pixel to world coordinates.
    

## Pixel2WorldTransform.output_dims {doc}

        The number of output world dimensions.
        

## Pixel2WorldTransform.transform {doc}

        Transform pixel to world coordinates. You should pass in a Nx2 array
        of (x, y) pixel coordinates to transform to world coordinates. This
        will then return an NxM array where M is the number of dimensions.
        

## Pixel2WorldTransform.inverted {doc}

        Return the inverse of the transform.
        
