---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains functions for matching coordinate catalogs.


## match_coordinates_3d {doc}

    Finds the nearest 3-dimensional matches of a coordinate or coordinates in
    a set of catalog coordinates.

    This finds the 3-dimensional closest neighbor, which is only different
    from the on-sky distance if ``distance`` is set in either ``matchcoord``
    or ``catalogcoord``.

    Parameters
    ----------
    matchcoord : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
        The coordinate(s) to match to the catalog.
    catalogcoord : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
        The base catalog in which to search for matches. Typically this will
        be a coordinate object that is an array (i.e.,
        ``catalogcoord.isscalar == False``)
    nthneighbor : int, optional
        Which closest neighbor to search for.  Typically ``1`` is desired here,
        as that is correct for matching one set of coordinates to another.
        The next likely use case is ``2``, for matching a coordinate catalog
        against *itself* (``1`` is inappropriate because each point will find
        itself as the closest match).
    storekdtree : bool or str, optional
        If a string, will store the KD-Tree used for the computation
        in the ``catalogcoord``, as in ``catalogcoord.cache`` with the
        provided name.  This dramatically speeds up subsequent calls with the
        same catalog. If False, the KD-Tree is discarded after use.

    Returns
    -------
    idx : int array
        Indices into ``catalogcoord`` to get the matched points for each
        ``matchcoord``. Shape matches ``matchcoord``.
    sep2d : `~astropy.coordinates.Angle`
        The on-sky separation between the closest match for each ``matchcoord``
        and the ``matchcoord``. Shape matches ``matchcoord``.
    dist3d : `~astropy.units.Quantity` ['length']
        The 3D distance between the closest match for each ``matchcoord`` and
        the ``matchcoord``. Shape matches ``matchcoord``.

    Notes
    -----
    This function requires `SciPy <https://www.scipy.org/>`_ to be installed
    or it will fail.
    

## match_coordinates_3d#if:isinstance(matchcoord, SkyCoord) {lead}
make sure coordinate systems match

## match_coordinates_3d#assign:catunit {lead}
make sure units match

## match_coordinates_3d#if:np.isnan(matchflatxyz.value).any() {lead}
Querying NaN returns garbage

## match_coordinates_3d#if:nthneighbor > 1 {trail}
query gives 1D arrays if k=1, 2D arrays otherwise

## match_coordinates_sky {doc}

    Finds the nearest on-sky matches of a coordinate or coordinates in
    a set of catalog coordinates.

    This finds the on-sky closest neighbor, which is only different from the
    3-dimensional match if ``distance`` is set in either ``matchcoord``
    or ``catalogcoord``.

    Parameters
    ----------
    matchcoord : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
        The coordinate(s) to match to the catalog.
    catalogcoord : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
        The base catalog in which to search for matches. Typically this will
        be a coordinate object that is an array (i.e.,
        ``catalogcoord.isscalar == False``)
    nthneighbor : int, optional
        Which closest neighbor to search for.  Typically ``1`` is desired here,
        as that is correct for matching one set of coordinates to another.
        The next likely use case is ``2``, for matching a coordinate catalog
        against *itself* (``1`` is inappropriate because each point will find
        itself as the closest match).
    storekdtree : bool or str, optional
        If a string, will store the KD-Tree used for the computation
        in the ``catalogcoord`` in ``catalogcoord.cache`` with the
        provided name.  This dramatically speeds up subsequent calls with the
        same catalog. If False, the KD-Tree is discarded after use.

    Returns
    -------
    idx : int array
        Indices into ``catalogcoord`` to get the matched points for each
        ``matchcoord``. Shape matches ``matchcoord``.
    sep2d : `~astropy.coordinates.Angle`
        The on-sky separation between the closest match for each
        ``matchcoord`` and the ``matchcoord``. Shape matches ``matchcoord``.
    dist3d : `~astropy.units.Quantity` ['length']
        The 3D distance between the closest match for each ``matchcoord`` and
        the ``matchcoord``. Shape matches ``matchcoord``.  If either
        ``matchcoord`` or ``catalogcoord`` don't have a distance, this is the 3D
        distance on the unit sphere, rather than a true distance.

    Notes
    -----
    This function requires `SciPy <https://www.scipy.org/>`_ to be installed
    or it will fail.
    

## match_coordinates_sky#if:isinstance(matchcoord, SkyCoord) {lead}
send to catalog frame

## match_coordinates_sky#assign:match_urepr {lead}
strip out distance info

## match_coordinates_sky#assign:storekdtree {lead}
Check for a stored KD-tree on the passed-in coordinate. Normally it will
have a distinct name from the "3D" one, so it's safe to use even though
it's based on UnitSphericalRepresentation.

## match_coordinates_sky#if:not ( isinstance(catalogcoord.data, UnitSphericalRepresentation) or isinstance(newmatch.data, UnitSphericalRepresentation) ) {lead}
sep3d is *wrong* above, because the distance information was removed,
unless one of the catalogs doesn't have a real distance

## match_coordinates_sky#if:isinstance(storekdtree, str) {lead}
update the kdtree on the actual passed-in coordinate

## match_coordinates_sky#if:isinstance(storekdtree, str)/elif:storekdtree is True/assign:catalogcoord.cache["kdtree"] {lead}
the old backwards-compatible name

## search_around_3d {doc}

    Searches for pairs of points that are at least as close as a specified
    distance in 3D space.

    This is intended for use on coordinate objects with arrays of coordinates,
    not scalars.  For scalar coordinates, it is better to use the
    ``separation_3d`` methods.

    Parameters
    ----------
    coords1 : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
        The first set of coordinates, which will be searched for matches from
        ``coords2`` within ``seplimit``.  Cannot be a scalar coordinate.
    coords2 : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
        The second set of coordinates, which will be searched for matches from
        ``coords1`` within ``seplimit``.  Cannot be a scalar coordinate.
    distlimit : `~astropy.units.Quantity` ['length']
        The physical radius to search within.
    storekdtree : bool or str, optional
        If a string, will store the KD-Tree used in the search with the name
        ``storekdtree`` in ``coords2.cache``. This speeds up subsequent calls
        to this function. If False, the KD-Trees are not saved.

    Returns
    -------
    idx1 : int array
        Indices into ``coords1`` that matches to the corresponding element of
        ``idx2``. Shape matches ``idx2``.
    idx2 : int array
        Indices into ``coords2`` that matches to the corresponding element of
        ``idx1``. Shape matches ``idx1``.
    sep2d : `~astropy.coordinates.Angle`
        The on-sky separation between the coordinates. Shape matches ``idx1``
        and ``idx2``.
    dist3d : `~astropy.units.Quantity` ['length']
        The 3D distance between the coordinates. Shape matches ``idx1`` and
        ``idx2``. The unit is that of ``coords1``.

    Notes
    -----
    This function requires `SciPy <https://www.scipy.org/>`_
    to be installed or it will fail.

    If you are using this function to search in a catalog for matches around
    specific points, the convention is for ``coords2`` to be the catalog, and
    ``coords1`` are the points to search around.  While these operations are
    mathematically the same if ``coords1`` and ``coords2`` are flipped, some of
    the optimizations may work better if this convention is obeyed.

    In the current implementation, the return values are always sorted in the
    same order as the ``coords1`` (so ``idx1`` is in ascending order).  This is
    considered an implementation detail, though, so it could change in a future
    release.
    

## search_around_3d#if:len(coords1) == 0 or len(coords2) == 0/return {lead}
Empty array input: return empty match

## search_around_3d#assign:coords1 {lead}
we convert coord1 to match coord2's frame.  We do it this way
so that if the conversion does happen, the KD tree of coord2 at least gets
saved. (by convention, coord2 is the "catalog" if that makes sense)

## search_around_3d#assign:d {lead}
this is the *cartesian* 3D distance that corresponds to the given angle

## search_around_sky {doc}

    Searches for pairs of points that have an angular separation at least as
    close as a specified angle.

    This is intended for use on coordinate objects with arrays of coordinates,
    not scalars.  For scalar coordinates, it is better to use the ``separation``
    methods.

    Parameters
    ----------
    coords1 : coordinate-like
        The first set of coordinates, which will be searched for matches from
        ``coords2`` within ``seplimit``. Cannot be a scalar coordinate.
    coords2 : coordinate-like
        The second set of coordinates, which will be searched for matches from
        ``coords1`` within ``seplimit``. Cannot be a scalar coordinate.
    seplimit : `~astropy.units.Quantity` ['angle']
        The on-sky separation to search within.
    storekdtree : bool or str, optional
        If a string, will store the KD-Tree used in the search with the name
        ``storekdtree`` in ``coords2.cache``. This speeds up subsequent calls
        to this function. If False, the KD-Trees are not saved.

    Returns
    -------
    idx1 : int array
        Indices into ``coords1`` that matches to the corresponding element of
        ``idx2``. Shape matches ``idx2``.
    idx2 : int array
        Indices into ``coords2`` that matches to the corresponding element of
        ``idx1``. Shape matches ``idx1``.
    sep2d : `~astropy.coordinates.Angle`
        The on-sky separation between the coordinates. Shape matches ``idx1``
        and ``idx2``.
    dist3d : `~astropy.units.Quantity` ['length']
        The 3D distance between the coordinates. Shape matches ``idx1``
        and ``idx2``; the unit is that of ``coords1``.
        If either ``coords1`` or ``coords2`` don't have a distance,
        this is the 3D distance on the unit sphere, rather than a
        physical distance.

    Notes
    -----
    This function requires `SciPy <https://www.scipy.org/>`_
    to be installed or it will fail.

    In the current implementation, the return values are always sorted in the
    same order as the ``coords1`` (so ``idx1`` is in ascending order).  This is
    considered an implementation detail, though, so it could change in a future
    release.
    

## search_around_sky#if:len(coords1) == 0 or len(coords2) == 0/if:coords2.distance.unit == u.dimensionless_unscaled {lead}
Empty array input: return empty match

## search_around_sky#assign:coords1 {lead}
we convert coord1 to match coord2's frame.  We do it this way
so that if the conversion does happen, the KD tree of coord2 at least gets
saved. (by convention, coord2 is the "catalog" if that makes sense)

## search_around_sky#assign:urepr1 {lead}
strip out distance info

## search_around_sky#if:storekdtree and coords2.cache.get(storekdtree)/assign:kdt2 {lead}
just use the stored KD-Tree

## search_around_sky#if:storekdtree and coords2.cache.get(storekdtree)/else/assign:urepr2 {lead}
strip out distance info

## search_around_sky#if:storekdtree and coords2.cache.get(storekdtree)/else/if:storekdtree/assign:coords2.cache["kdtree" if storekdtree is True else storekdtree] {lead}
save the KD-Tree in coords2, *not* ucoords2

## search_around_sky#assign:r {lead}
this is the *cartesian* 3D distance that corresponds to the given angle

## search_around_sky#if:idxs1.size == 0/else/try/except:ValueError/assign:d3ds {lead}
they don't have distances, so we just fall back on the cartesian
distance, computed from d2ds

## _get_cartesian_kdtree {doc}

    This is a utility function to retrieve (and build/cache, if necessary)
    a 3D cartesian KD-Tree from various sorts of astropy coordinate objects.

    Parameters
    ----------
    coord : `~astropy.coordinates.BaseCoordinateFrame` or `~astropy.coordinates.SkyCoord`
        The coordinates to build the KD-Tree for.
    attrname_or_kdt : bool or str or KDTree
        If a string, will store the KD-Tree used for the computation in the
        ``coord``, in ``coord.cache`` with the provided name. If given as a
        KD-Tree, it will just be used directly.
    forceunit : unit or None
        If a unit, the cartesian coordinates will convert to that unit before
        being put in the KD-Tree.  If None, whatever unit it's already in
        will be used

    Returns
    -------
    kdt : `~scipy.spatial.cKDTree` or `~scipy.spatial.KDTree`
        The KD-Tree representing the 3D cartesian representation of the input
        coordinates.
    

## _get_cartesian_kdtree#import:scipy {lead}
without scipy this will immediately fail

## _get_cartesian_kdtree#if:attrname_or_kdt is True {trail}
backwards compatibility for pre v0.4

## _get_cartesian_kdtree#if:isinstance(attrname_or_kdt, str) {lead}
figure out where any cached KDTree might be

## _get_cartesian_kdtree#if:kdt is None/if:forceunit is None {lead}
need to build the cartesian KD-tree for the catalog

## _get_cartesian_kdtree#if:kdt is None/if:np.isnan(flatxyz.value).any() {lead}
There should be no NaNs in the kdtree data.

## _get_cartesian_kdtree#if:kdt is None/try/assign:kdt {lead}
Set compact_nodes=False, balanced_tree=False to use
"sliding midpoint" rule, which is much faster than standard for
many common use cases

## _get_cartesian_kdtree#if:kdt is None/try/except:TypeError/assign:kdt {lead}
Python implementation does not take compact_nodes and balanced_tree
as arguments.  However, it uses sliding midpoint rule by default

## _get_cartesian_kdtree#if:attrname_or_kdt/assign:coord.cache[attrname_or_kdt] {lead}
cache the kdtree in `coord`
