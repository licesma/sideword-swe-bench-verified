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

## _norm_text_angle {doc}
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
        - an iterable (x, y, z) is converted to a NumPy array, if not already

    Returns
    -------
    x, y, z : array-like
        The direction vector.
    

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
   

## Text3D.get_position_3d {doc}
Return the (x, y, z) position of the text.

## Text3D.set_position_3d {doc}

        Set the (*x*, *y*, *z*) position of the text.

        Parameters
        ----------
        xyz : (float, float, float)
            The position in 3D space.
        zdir : {'x', 'y', 'z', None, 3-tuple}
            The direction of the text. If unspecified, the zdir will not be
            changed.
        

## Text3D.set_z {doc}

        Set the *z* position of the text.

        Parameters
        ----------
        z : float
        

## Text3D.get_tightbbox#return {lead}
Overwriting the 2d Text behavior which is not valid for 3d.
For now, just return None to exclude from layout calculation.

## text_2d_to_3d {doc}
Convert a Text to a Text3D object.

## Line3D {doc}

    3D line object.
    

## Line3D.__init__ {doc}

        Keyword arguments are passed onto :func:`~matplotlib.lines.Line2D`.
        

## Line3D.set_data_3d {doc}

        Set the x, y and z data

        Parameters
        ----------
        x : array-like
            The x-data to be plotted.
        y : array-like
            The y-data to be plotted.
        z : array-like
            The z-data to be plotted.

        Notes
        -----
        Accepts x, y, z arguments or a single array-like (x, y, z)
        

## Line3D.get_data_3d {doc}

        Get the current data

        Returns
        -------
        verts3d : length-3 tuple or array-like
            The current data as a tuple or array-like.
        

## line_2d_to_3d {doc}
Convert a 2D line to 3D.

## _path_to_3d_segment {doc}
Convert a path to a 3D segment.

## _paths_to_3d_segments {doc}
Convert paths from a collection object to 3D segments.

## _path_to_3d_segment_with_codes {doc}
Convert a path to a 3D segment with path codes.

## _paths_to_3d_segments_with_codes {doc}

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
    

## PathPatch3D {doc}

    3D PathPatch object.
    

## PathPatch3D.__init__#call:Patch.__init__ {lead}
Not super().__init__!

## _get_patch_verts {doc}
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

        Also, the keyword argument *depthshade* is available to
        indicate whether or not to shade the patches in order to
        give the appearance of depth (default is *True*).
        This is typically desired in scatter plots.
        

## Patch3DCollection.set_depthshade {doc}

        Set whether depth shading is performed on collection members.

        Parameters
        ----------
        depthshade : bool
            Whether to shade the patches in order to give the appearance of
            depth.
        

## Patch3DCollection.set_sort_zpos {doc}
Set the position to use for z-sorting.

## Patch3DCollection.set_3d_properties#call:self.update_scalarmappable {lead}
Force the collection to initialize the face and edgecolors
just in case it is a scalarmappable with a colormap.

## Patch3DCollection.get_edgecolor#if:cbook._str_equal(self._edgecolors, 'face') {lead}
We need this check here to make sure we do not double-apply the depth
based alpha shading when the edge color is "face" which means the
edge colour should be identical to the face colour.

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

        Also, the keyword argument *depthshade* is available to
        indicate whether or not to shade the patches in order to
        give the appearance of depth (default is *True*).
        This is typically desired in scatter plots.
        

## Path3DCollection.set_sort_zpos {doc}
Set the position to use for z-sorting.

## Path3DCollection.set_3d_properties#call:self.update_scalarmappable {lead}
Force the collection to initialize the face and edgecolors
just in case it is a scalarmappable with a colormap.

## Path3DCollection._sizes3d {lead}
In the base draw methods we access the attributes directly which
means we can not resolve the shuffling in the getter methods like
we do for the edge and face colors.

This means we need to carry around a cache of the unsorted sizes and
widths (postfixed with 3d) and in `do_3d_projection` set the
depth-sorted version of that data into the private state used by the
base collection class in its draw method.

Grab the current sizes and linewidths to preserve them.

## Path3DCollection._z_markers_idx {lead}
Sort the points based on z coordinates
Performance optimization: Create a sorted index array and reorder
points and point properties according to the index array

## Path3DCollection.set_depthshade {doc}

        Set whether depth shading is performed on collection members.

        Parameters
        ----------
        depthshade : bool
            Whether to shade the patches in order to give the appearance of
            depth.
        

## Path3DCollection.do_3d_projection#assign:z_markers_idx {lead}
Sort the points based on z coordinates
Performance optimization: Create a sorted index array and reorder
points and point properties according to the index array

## Path3DCollection.do_3d_projection#if:len(self._sizes3d) > 1 {lead}
we have to special case the sizes because of code in collections.py
as the draw method does
     self.set_sizes(self._sizes, self.figure.dpi)
so we can not rely on doing the sorting on the way out via get_*

## Path3DCollection.do_3d_projection#assign:vzs {lead}
Re-order items

## Path3DCollection.get_edgecolor#if:cbook._str_equal(self._edgecolors, 'face') {lead}
We need this check here to make sure we do not double-apply the depth
based alpha shading when the edge color is "face" which means the
edge colour should be identical to the face colour.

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

    .. note::
        **Filling of 3D polygons**

        There is no simple definition of the enclosed surface of a 3D polygon
        unless the polygon is planar.

        In practice, Matplotlib fills the 2D projection of the polygon. This
        gives a correct filling appearance only for planar polygons. For all
        other polygons, you'll find orientations in which the edges of the
        polygon intersect in the projection. This will lead to an incorrect
        visualization of the 3D area.

        If you need filled areas, it is recommended to create them via
        `~mpl_toolkits.mplot3d.axes3d.Axes3D.plot_trisurf`, which creates a
        triangulation and thus generates consistent surfaces.
    

## Poly3DCollection.__init__ {doc}

        Parameters
        ----------
        verts : list of (N, 3) array-like
            Each element describes a polygon as a sequence of ``N_i`` points
            ``(x, y, z)``.
        zsort : {'average', 'min', 'max'}, default: 'average'
            The calculation method for the z-order.
            See `~.Poly3DCollection.set_zsort` for details.
        *args, **kwargs
            All other parameters are forwarded to `.PolyCollection`.

        Notes
        -----
        Note that this class does a bit of magic with the _facecolors
        and _edgecolors properties.
        

## Poly3DCollection.set_zsort {doc}

        Set the calculation method for the z-order.

        Parameters
        ----------
        zsort : {'average', 'min', 'max'}
            The function applied on the z-coordinates of the vertices in the
            viewer's coordinate system, to determine the z-order.
        

## Poly3DCollection.get_vector {doc}
Optimize points for projection.

## Poly3DCollection.get_vector#if:len(segments3d)/else {trail}
row_stack can't stack zero arrays.

## Poly3DCollection.set_verts {doc}
Set 3D vertices.

## Poly3DCollection.set_verts#call:super().set_verts {lead}
2D verts will be updated at draw time

## Poly3DCollection.set_verts_and_codes {doc}
Set 3D vertices with path codes.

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
        

## Poly3DCollection.do_3d_projection#if:self._A is not None/call:self.update_scalarmappable {lead}
force update of color mapping because we re-order them
below.  If we do not do this here, the 2D draw will call
this, but we will never port the color mapped values back
to the 3D versions.

We hold the 3D versions in a fixed order (the order the user
passed in) and sort the 2D version by view depth.

## Poly3DCollection.do_3d_projection#assign:cface {lead}
This extra fuss is to re-order face / edge colors

## Poly3DCollection.do_3d_projection#if:xyzlist/assign:z_segments_2d {lead}
sort by depth (furthest drawn first)

## Poly3DCollection.do_3d_projection#if:self._sort_zpos is not None {lead}
Return zorder value

## Poly3DCollection.do_3d_projection#if:self._sort_zpos is not None/elif:tzs.size > 0/return {lead}
FIXME: Some results still don't look quite right.
       In particular, examine contourf3d_demo2.py
       with az = -54 and elev = -45.

## Poly3DCollection.set_facecolor#call:super().set_facecolor {lead}
docstring inherited

## Poly3DCollection.set_edgecolor#call:super().set_edgecolor {lead}
docstring inherited

## Poly3DCollection.set_alpha#call:artist.Artist.set_alpha {lead}
docstring inherited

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
    

## _zalpha {doc}
Modify the alphas of the color list according to depth.

## _zalpha#if:len(colors) == 0 or len(zs) == 0 {lead}
FIXME: This only works well if the points for *zs* are well-spaced
       in all three dimensions. Otherwise, at certain orientations,
       the min and max zs are very close together.
       Should really normalize against the viewing depth.
