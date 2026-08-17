---
style: numpy
---

## <module> {lead}
art3d.py, original mplot3d version by John Porter
Parts rewritten by Reinier Heeres <reinier@heeres.eu>
Minor additions by Ben Axelrod <baxelrod@coroware.com>

## <module> {doc}

Module containing 3D artist code and functions to convert 2D
artists into 3D versions which can be added to an Axes3D.


## _norm_angle {doc}
Return the given angle normalized to -180 < *a* <= 180 degrees.

## norm_angle {doc}
Return the given angle normalized to -180 < *a* <= 180 degrees.

## _norm_text_angle {doc}
Return the given angle normalized to -90 < *a* <= 90 degrees.

## norm_text_angle {doc}
Return the given angle normalized to -90 < *a* <= 90 degrees.

## get_dir_vector {doc}

    Return a direction vector.

    Parameters
    ----------
    zdir : {'x', 'y', 'z', None, 3-tuple}
        The direction. Possible values are:
        - 'x': equivalent to (1, 0, 0)
        - 'y': equivalent to (0, 1, 0)
        - 'z': equivalent to (0, 0, 1)
        - *None*: equivalent to (0, 0, 0)
        - an iterable (x, y, z) is returned unchanged.

    Returns
    -------
    x, y, z : array-like
        The direction vector. This is either a numpy.array or *zdir* itself if
        *zdir* is already a length-3 iterable.

    

## Text3D {doc}

    Text object with 3D position and direction.

    Parameters
    ----------
    x, y, z
        The position of the text.
    text : str
        The text string to display.
    zdir : {'x', 'y', 'z', None, 3-tuple}
        The direction of the text. See `.get_dir_vector` for a description of
        the values.

    Other Parameters
    ----------------
    **kwargs
         All other parameters are passed on to `~matplotlib.text.Text`.
   

## Text3D.get_tightbbox#return {lead}
Overwriting the 2d Text behavior which is not valid for 3d.
For now, just return None to exclude from layout calculation.

## text_2d_to_3d {doc}
Convert a Text to a Text3D object.

## Line3D {doc}

    3D line object.
    

## Line3D.__init__ {doc}

        Keyword arguments are passed onto :func:`~matplotlib.lines.Line2D`.
        

## Line3D.set_3d_properties#try/assign:zs {lead}
If *zs* is a list or array, then this will fail and
just proceed to juggle_axes().

## Line3D.set_data_3d {doc}

        Set the x, y and z data

        Parameters
        ----------
        x : array_like
            The x-data to be plotted
        y : array_like
            The y-data to be plotted
        z : array_like
            The z-data to be plotted

        Notes
        -----
        Accepts x, y, z arguments or a single array_like (x, y, z)
        

## Line3D.get_data_3d {doc}

        Get the current data

        Returns
        -------
        verts3d : length-3 tuple or array_likes
            The current data as a tuple or array_likes
        

## line_2d_to_3d {doc}
Convert a 2D line to 3D.

## _path_to_3d_segment {doc}
Convert a path to a 3D segment.

## path_to_3d_segment {doc}
Convert a path to a 3D segment.

## _paths_to_3d_segments {doc}
Convert paths from a collection object to 3D segments.

## paths_to_3d_segments {doc}
Convert paths from a collection object to 3D segments.

## _path_to_3d_segment_with_codes {doc}
Convert a path to a 3D segment with path codes.

## path_to_3d_segment_with_codes {doc}
Convert a path to a 3D segment with path codes.

## _paths_to_3d_segments_with_codes {doc}

    Convert paths from a collection object to 3D segments with path codes.
    

## paths_to_3d_segments_with_codes {doc}

    Convert paths from a collection object to 3D segments with path codes.
    

## Line3DCollection {doc}

    A collection of 3D lines.
    

## Line3DCollection.set_sort_zpos {doc}
Set the position to use for z-sorting.

## Line3DCollection.set_segments {doc}

        Set 3D segments.
        

## Line3DCollection.do_3d_projection {doc}

        Project the points according to renderer matrix.
        

## Line3DCollection.do_3d_projection#assign:minz {lead}
FIXME

## line_collection_2d_to_3d {doc}
Convert a LineCollection to a Line3DCollection object.

## Patch3D {doc}

    3D patch object.
    

## Patch3D._facecolor2d {lead}
FIXME: coloring

## PathPatch3D {doc}

    3D PathPatch object.
    

## PathPatch3D._facecolor2d {lead}
FIXME: coloring

## _get_patch_verts {doc}
Return a list of vertices for the path of a patch.

## get_patch_verts {doc}
Return a list of vertices for the path of a patch.

## patch_2d_to_3d {doc}
Convert a Patch to a Patch3D object.

## pathpatch_2d_to_3d {doc}
Convert a PathPatch to a PathPatch3D object.

## Patch3DCollection {doc}

    A collection of 3D patches.
    

## Patch3DCollection.__init__ {doc}

        Create a collection of flat 3D patches with its normal vector
        pointed in *zdir* direction, and located at *zs* on the *zdir*
        axis. 'zs' can be a scalar or an array-like of the same length as
        the number of patches in the collection.

        Constructor arguments are the same as for
        :class:`~matplotlib.collections.PatchCollection`. In addition,
        keywords *zs=0* and *zdir='z'* are available.

        Also, the keyword argument "depthshade" is available to
        indicate whether or not to shade the patches in order to
        give the appearance of depth (default is *True*).
        This is typically desired in scatter plots.
        

## Patch3DCollection.set_sort_zpos {doc}
Set the position to use for z-sorting.

## Patch3DCollection.set_3d_properties#call:self.update_scalarmappable {lead}
Force the collection to initialize the face and edgecolors
just in case it is a scalarmappable with a colormap.

## Path3DCollection {doc}

    A collection of 3D paths.
    

## Path3DCollection.__init__ {doc}

        Create a collection of flat 3D paths with its normal vector
        pointed in *zdir* direction, and located at *zs* on the *zdir*
        axis. 'zs' can be a scalar or an array-like of the same length as
        the number of paths in the collection.

        Constructor arguments are the same as for
        :class:`~matplotlib.collections.PathCollection`. In addition,
        keywords *zs=0* and *zdir='z'* are available.

        Also, the keyword argument "depthshade" is available to
        indicate whether or not to shade the patches in order to
        give the appearance of depth (default is *True*).
        This is typically desired in scatter plots.
        

## Path3DCollection.set_sort_zpos {doc}
Set the position to use for z-sorting.

## Path3DCollection.set_3d_properties#call:self.update_scalarmappable {lead}
Force the collection to initialize the face and edgecolors
just in case it is a scalarmappable with a colormap.

## patch_collection_2d_to_3d {doc}

    Convert a :class:`~matplotlib.collections.PatchCollection` into a
    :class:`Patch3DCollection` object
    (or a :class:`~matplotlib.collections.PathCollection` into a
    :class:`Path3DCollection` object).

    Parameters
    ----------
    za
        The location or locations to place the patches in the collection along
        the *zdir* axis. Default: 0.
    zdir
        The axis in which to place the patches. Default: "z".
    depthshade
        Whether to shade the patches to give a sense of depth. Default: *True*.

    

## Poly3DCollection {doc}

    A collection of 3D polygons.
    

## Poly3DCollection.__init__ {doc}

        Create a Poly3DCollection.

        *verts* should contain 3D coordinates.

        Keyword arguments:
        zsort, see set_zsort for options.

        Note that this class does a bit of magic with the _facecolors
        and _edgecolors properties.
        

## Poly3DCollection.set_zsort {doc}

        Sets the calculation method for the z-order.

        Parameters
        ----------
        zsort : {'average', 'min', 'max'}
            The function applied on the z-coordinates of the vertices in the
            viewer's coordinate system, to determine the z-order.  *True* is
            deprecated and equivalent to 'average'.
        

## Poly3DCollection.get_vector {doc}
Optimize points for projection.

## Poly3DCollection.get_vector#if:len(segments3d)/else/assign:xs, ys, zs {lead}
We need this so that we can skip the bad unpacking from zip()

## Poly3DCollection.set_verts {doc}
Set 3D vertices.

## Poly3DCollection.set_verts#call:PolyCollection.set_verts {lead}
2D verts will be updated at draw time

## Poly3DCollection.set_verts_and_codes {doc}
Sets 3D vertices with path codes.

## Poly3DCollection.set_verts_and_codes#call:self.set_verts {lead}
set vertices with closed=False to prevent PolyCollection from
setting path codes

## Poly3DCollection.set_verts_and_codes#assign:self._codes3d {lead}
and set our own codes instead.

## Poly3DCollection.set_3d_properties#call:self.update_scalarmappable {lead}
Force the collection to initialize the face and edgecolors
just in case it is a scalarmappable with a colormap.

## Poly3DCollection.set_sort_zpos {doc}
Set the position to use for z-sorting.

## Poly3DCollection.do_3d_projection {doc}

        Perform the 3D projection for this object.
        

## Poly3DCollection.do_3d_projection#if:self._A is not None {lead}
FIXME: This may no longer be needed?

## Poly3DCollection.do_3d_projection#assign:cface {lead}
This extra fuss is to re-order face / edge colors

## Poly3DCollection.do_3d_projection#assign:z_segments_2d {lead}
sort by depth (furthest drawn first)

## Poly3DCollection.do_3d_projection#if:self._sort_zpos is not None {lead}
Return zorder value

## Poly3DCollection.do_3d_projection#if:self._sort_zpos is not None/elif:tzs.size > 0/return {lead}
FIXME: Some results still don't look quite right.
       In particular, examine contourf3d_demo2.py
       with az = -54 and elev = -45.

## Poly3DCollection.set_alpha {doc}

        Set the alpha transparencies of the collection.

        Parameters
        ----------
        alpha : float or None
        

## poly_collection_2d_to_3d {doc}
Convert a PolyCollection to a Poly3DCollection object.

## juggle_axes {doc}

    Reorder coordinates so that 2D xs, ys can be plotted in the plane
    orthogonal to zdir. zdir is normally x, y or z. However, if zdir
    starts with a '-' it is interpreted as a compensation for rotate_axes.
    

## rotate_axes {doc}

    Reorder coordinates so that the axes are rotated with zdir along
    the original z axis. Prepending the axis with a '-' does the
    inverse transform, so zdir can be x, -x, y, -y, z or -z
    

## _get_colors {doc}
Stretch the color argument to provide the required number *num*.

## get_colors {doc}
Stretch the color argument to provide the required number *num*.

## _zalpha {doc}
Modify the alphas of the color list according to depth.

## _zalpha#if:len(zs) == 0 {lead}
FIXME: This only works well if the points for *zs* are well-spaced
       in all three dimensions. Otherwise, at certain orientations,
       the min and max zs are very close together.
       Should really normalize against the viewing depth.

## zalpha {doc}
Modify the alphas of the color list according to depth.
