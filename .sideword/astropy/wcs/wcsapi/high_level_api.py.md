---
style: numpy
---

## BaseHighLevelWCS {doc}

    Abstract base class for the high-level WCS interface.

    This is described in `APE 14: A shared Python interface for World Coordinate
    Systems <https://doi.org/10.5281/zenodo.1188875>`_.
    

## BaseHighLevelWCS.low_level_wcs {doc}

        Returns a reference to the underlying low-level WCS object.
        

## BaseHighLevelWCS.pixel_to_world {doc}

        Convert pixel coordinates to world coordinates (represented by
        high-level objects).

        If a single high-level object is used to represent the world coordinates
        (i.e., if ``len(wcs.world_axis_object_classes) == 1``), it is returned
        as-is (not in a tuple/list), otherwise a tuple of high-level objects is
        returned. See
        `~astropy.wcs.wcsapi.BaseLowLevelWCS.pixel_to_world_values` for pixel
        indexing and ordering conventions.
        

## BaseHighLevelWCS.array_index_to_world {doc}

        Convert array indices to world coordinates (represented by Astropy
        objects).

        If a single high-level object is used to represent the world coordinates
        (i.e., if ``len(wcs.world_axis_object_classes) == 1``), it is returned
        as-is (not in a tuple/list), otherwise a tuple of high-level objects is
        returned. See
        `~astropy.wcs.wcsapi.BaseLowLevelWCS.array_index_to_world_values` for
        pixel indexing and ordering conventions.
        

## BaseHighLevelWCS.world_to_pixel {doc}

        Convert world coordinates (represented by Astropy objects) to pixel
        coordinates.

        If `~astropy.wcs.wcsapi.BaseLowLevelWCS.pixel_n_dim` is ``1``, this
        method returns a single scalar or array, otherwise a tuple of scalars or
        arrays is returned. See
        `~astropy.wcs.wcsapi.BaseLowLevelWCS.world_to_pixel_values` for pixel
        indexing and ordering conventions.
        

## BaseHighLevelWCS.world_to_array_index {doc}

        Convert world coordinates (represented by Astropy objects) to array
        indices.

        If `~astropy.wcs.wcsapi.BaseLowLevelWCS.pixel_n_dim` is ``1``, this
        method returns a single scalar or array, otherwise a tuple of scalars or
        arrays is returned. See
        `~astropy.wcs.wcsapi.BaseLowLevelWCS.world_to_array_index_values` for
        pixel indexing and ordering conventions. The indices should be returned
        as rounded integers.
        

## high_level_objects_to_values {doc}

    Convert the input high level object to low level values.

    This function uses the information in ``wcs.world_axis_object_classes`` and
    ``wcs.world_axis_object_components`` to convert the high level objects
    (such as `~.SkyCoord`) to low level "values" `~.Quantity` objects.

    This is used in `.HighLevelWCSMixin.world_to_pixel`, but provided as a
    separate function for use in other places where needed.

    Parameters
    ----------
    *world_objects: object
        High level coordinate objects.

    low_level_wcs: `.BaseLowLevelWCS`
        The WCS object to use to interpret the coordinates.
    

## high_level_objects_to_values#assign:serialized_classes {lead}
Cache the classes and components since this may be expensive

## high_level_objects_to_values#assign:classes {lead}
Deserialize world_axis_object_classes using the default order

## high_level_objects_to_values#if:len(world_objects) != len(classes) {lead}
Check that the number of classes matches the number of inputs

## high_level_objects_to_values#assign:world_by_key {lead}
Determine whether the classes are uniquely matched, that is we check
whether there is only one of each class.

## high_level_objects_to_values#assign:objects {lead}
If the match is not unique, the order of the classes needs to match,
whereas if all classes are unique, we can still intelligently match
them even if the order is wrong.

## high_level_objects_to_values#if:unique_match/for:key, (klass, args, kwargs, *rest) in classes.items()/import:astropy.coordinates {lead}
FIXME: For now SkyCoord won't auto-convert upon initialization
https://github.com/astropy/astropy/issues/7689

## high_level_objects_to_values#if:unique_match/else/for:ikey, key in enumerate(classes)/import:astropy.coordinates {lead}
FIXME: For now SkyCoord won't auto-convert upon initialization
https://github.com/astropy/astropy/issues/7689

## high_level_objects_to_values#assign:world {lead}
We now extract the attributes needed for the world values

## values_to_high_level_objects {doc}

    Convert low level values into high level objects.

    This function uses the information in ``wcs.world_axis_object_classes`` and
    ``wcs.world_axis_object_components`` to convert low level "values"
    `~.Quantity` objects, to high level objects (such as `~.SkyCoord).

    This is used in `.HighLevelWCSMixin.pixel_to_world`, but provided as a
    separate function for use in other places where needed.

    Parameters
    ----------
    *world_values: object
        Low level, "values" representations of the world coordinates.

    low_level_wcs: `.BaseLowLevelWCS`
        The WCS object to use to interpret the coordinates.
    

## values_to_high_level_objects#assign:components {lead}
Cache the classes and components since this may be expensive

## values_to_high_level_objects#if:low_level_wcs.serialized_classes {lead}
Deserialize classes

## HighLevelWCSMixin {doc}

    Mix-in class that automatically provides the high-level WCS API for the
    low-level WCS object given by the `~HighLevelWCSMixin.low_level_wcs`
    property.
    

## HighLevelWCSMixin.world_to_pixel#assign:pixel_values {lead}
Finally we convert to pixel coordinates

## HighLevelWCSMixin.pixel_to_world#assign:world_values {lead}
Compute the world coordinate values
