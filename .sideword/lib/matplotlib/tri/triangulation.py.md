---
style: numpy
---

## Triangulation {doc}

    An unstructured triangular grid consisting of npoints points and
    ntri triangles.  The triangles can either be specified by the user
    or automatically generated using a Delaunay triangulation.

    Parameters
    ----------
    x, y : array-like of shape (npoints)
        Coordinates of grid points.
    triangles : integer array_like of shape (ntri, 3), optional
        For each triangle, the indices of the three points that make
        up the triangle, ordered in an anticlockwise manner.  If not
        specified, the Delaunay triangulation is calculated.
    mask : boolean array-like of shape (ntri), optional
        Which triangles are masked out.

    Attributes
    ----------
    edges : int array of shape (nedges, 2)
        See `~.Triangulation.edges`
    neighbors : int array of shape (ntri, 3)
        See `~.Triangulation.neighbors`
    mask : bool array of shape (ntri, 3)
        Masked out triangles.
    is_delaunay : bool
        Whether the Triangulation is a calculated Delaunay
        triangulation (where `triangles` was not specified) or not.

    Notes
    -----
    For a Triangulation to be valid it must not have duplicate points,
    triangles formed from colinear points, or overlapping triangles.
    

## Triangulation.__init__#if:triangles is None/assign:self.triangles, self._neighbors {lead}
No triangulation specified, so use matplotlib._qhull to obtain
Delaunay triangulation.

## Triangulation.triangles {lead}
Triangulation specified. Copy, since we may correct triangle
orientation.

## Triangulation._cpp_triangulation {lead}
Underlying C++ object is not created until first needed.

## Triangulation._trifinder {lead}
Default TriFinder not created until needed.

## Triangulation.calculate_plane_coefficients {doc}

        Calculate plane equation coefficients for all unmasked triangles from
        the point (x, y) coordinates and specified z-array of shape (npoints).
        The returned array has shape (npoints, 3) and allows z-value at (x, y)
        position in triangle tri to be calculated using
        ``z = array[tri, 0] * x  + array[tri, 1] * y + array[tri, 2]``.
        

## Triangulation.edges {doc}

        Return integer array of shape (nedges, 2) containing all edges of
        non-masked triangles.

        Each row defines an edge by it's start point index and end point
        index.  Each edge appears only once, i.e. for an edge between points
        *i*  and *j*, there will only be either *(i, j)* or *(j, i)*.
        

## Triangulation.get_cpp_triangulation {doc}

        Return the underlying C++ Triangulation object, creating it
        if necessary.
        

## Triangulation.get_masked_triangles {doc}

        Return an array of triangles that are not masked.
        

## Triangulation.get_from_args_and_kwargs {doc}

        Return a Triangulation object from the args and kwargs, and
        the remaining args and kwargs with the consumed values removed.

        There are two alternatives: either the first argument is a
        Triangulation object, in which case it is returned, or the args
        and kwargs are sufficient to create a new Triangulation to
        return.  In the latter case, see Triangulation.__init__ for
        the possible args and kwargs.
        

## Triangulation.get_from_args_and_kwargs#if:isinstance(args[0], Triangulation)/else/assign:args {trail}
Consumed first two args.

## Triangulation.get_from_args_and_kwargs#if:isinstance(args[0], Triangulation)/else/assign:triangles {lead}
Check triangles in kwargs then args.

## Triangulation.get_from_args_and_kwargs#if:isinstance(args[0], Triangulation)/else/if:triangles is not None and from_args/assign:args {trail}
Consumed first item in args.

## Triangulation.get_from_args_and_kwargs#if:isinstance(args[0], Triangulation)/else/assign:mask {lead}
Check for mask in kwargs.

## Triangulation.get_trifinder {doc}

        Return the default :class:`matplotlib.tri.TriFinder` of this
        triangulation, creating it if necessary.  This allows the same
        TriFinder object to be easily shared.
        

## Triangulation.get_trifinder#if:self._trifinder is None/import:matplotlib.tri.trifinder {lead}
Default TriFinder class.

## Triangulation.neighbors {doc}

        Return integer array of shape (ntri, 3) containing neighbor
        triangles.

        For each triangle, the indices of the three triangles that
        share the same edges, or -1 if there is no such neighboring
        triangle.  neighbors[i,j] is the triangle that is the neighbor
        to the edge from point index triangles[i,j] to point index
        triangles[i,(j+1)%3].
        

## Triangulation.set_mask {doc}

        Set or clear the mask array.  This is either None, or a boolean
        array of shape (ntri).
        

## Triangulation.set_mask#if:self._cpp_triangulation is not None {lead}
Set mask in C++ Triangulation.

## Triangulation.set_mask#assign:self._edges {lead}
Clear derived fields so they are recalculated when needed.

## Triangulation.set_mask#if:self._trifinder is not None {lead}
Recalculate TriFinder if it exists.
