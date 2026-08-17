---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module contains a general framework for defining graphs of transformations
between coordinates, suitable for either spatial coordinates or more generalized
coordinate systems.

The fundamental idea is that each class is a node in the transformation graph,
and transitions from one node to another are defined as functions (or methods)
wrapped in transformation objects.

This module also includes more specific transformation classes for
celestial/spatial coordinate frames, generally focused around matrix-style
transformations that are typically how the algorithms are defined.


## frame_attrs_from_set {doc}

    A `dict` of all the attributes of all frame classes in this
    `~astropy.coordinates.TransformGraph`.

    Broken out of the class so this can be called on a temporary frame set to
    validate new additions to the transform graph before actually adding them.
    

## frame_comps_from_set {doc}

    A `set` of all component names every defined within any frame class in
    this `~astropy.coordinates.TransformGraph`.

    Broken out of the class so this can be called on a temporary frame set to
    validate new additions to the transform graph before actually adding them.
    

## TransformGraph {doc}

    A graph representing the paths between coordinate frames.
    

## TransformGraph.__init__#call:self.invalidate_cache {trail}
generates cache entries

## TransformGraph.frame_set {doc}

        A `set` of all the frame classes present in this TransformGraph.
        

## TransformGraph.frame_attributes {doc}

        A `dict` of all the attributes of all frame classes in this TransformGraph.
        

## TransformGraph.frame_component_names {doc}

        A `set` of all component names every defined within any frame class in
        this TransformGraph.
        

## TransformGraph.invalidate_cache {doc}

        Invalidates the cache that stores optimizations for traversing the
        transform graph.  This is called automatically when transforms
        are added or removed, but will need to be called manually if
        weights on transforms are modified inplace.
        

## TransformGraph.add_transform {doc}
Add a new coordinate transformation to the graph.

        Parameters
        ----------
        fromsys : class
            The coordinate frame class to start from.
        tosys : class
            The coordinate frame class to transform into.
        transform : `~astropy.coordinates.CoordinateTransform`
            The transformation object. Typically a
            `~astropy.coordinates.CoordinateTransform` object, although it may
            be some other callable that is called with the same signature.

        Raises
        ------
        TypeError
            If ``fromsys`` or ``tosys`` are not classes or ``transform`` is
            not callable.

        

## TransformGraph.add_transform#assign:attrs {lead}
Now we check to see if any attributes on the proposed frames override
*any* component names, which we can't allow for some of the logic in
the SkyCoord initializer to work

## TransformGraph.remove_transform {doc}

        Removes a coordinate transform from the graph.

        Parameters
        ----------
        fromsys : class or None
            The coordinate frame *class* to start from. If `None`,
            ``transform`` will be searched for and removed (``tosys`` must
            also be `None`).
        tosys : class or None
            The coordinate frame *class* to transform into. If `None`,
            ``transform`` will be searched for and removed (``fromsys`` must
            also be `None`).
        transform : callable or None
            The transformation object to be removed or `None`.  If `None`
            and ``tosys`` and ``fromsys`` are supplied, there will be no
            check to ensure the correct object is removed.
        

## TransformGraph.remove_transform#if:fromsys is None or tosys is None/for:a in self._graph {lead}
search for the requested transform by brute force and remove it

## TransformGraph.remove_transform#if:fromsys is None or tosys is None/for:a in self._graph/if:fromsys {lead}
If the transform was found, need to break out of the outer for loop too

## TransformGraph.remove_transform#if:self._graph[fromsys] == {} {lead}
Remove the subgraph if it is now empty

## TransformGraph.find_shortest_path {doc}

        Computes the shortest distance along the transform graph from
        one system to another.

        Parameters
        ----------
        fromsys : class
            The coordinate frame class to start from.
        tosys : class
            The coordinate frame class to transform into.

        Returns
        -------
        path : list of class or None
            The path from ``fromsys`` to ``tosys`` as an in-order sequence
            of classes.  This list includes *both* ``fromsys`` and
            ``tosys``. Is `None` if there is no possible path.
        distance : float or int
            The total distance/priority from ``fromsys`` to ``tosys``.  If
            priorities are not set this is the number of transforms
            needed. Is ``inf`` if there is no possible path.
        

## TransformGraph.find_shortest_path#if:tosys is fromsys {lead}
special-case the 0 or 1-path

## TransformGraph.find_shortest_path#if:tosys is fromsys/if:tosys not in self._graph[fromsys]/return {lead}
Means there's no transform necessary to go from it to itself.

## TransformGraph.find_shortest_path#if:tosys in self._graph[fromsys]/assign:t {lead}
this will also catch the case where tosys is fromsys, but has
a defined transform.

## TransformGraph.find_shortest_path#if:fromsys in self._shortestpaths {lead}
otherwise, need to construct the path:

## TransformGraph.find_shortest_path#if:fromsys in self._shortestpaths/assign:fpaths {lead}
already have a cached result

## TransformGraph.find_shortest_path#assign:nodes {lead}
use Dijkstra's algorithm to find shortest path in all other cases

## TransformGraph.find_shortest_path#for:a in self._graph~1 {lead}
first make the list of nodes

## TransformGraph.find_shortest_path#if:fromsys not in nodes or tosys not in nodes/return {lead}
fromsys or tosys are isolated or not registered, so there's
certainly no way to get from one to the other

## TransformGraph.find_shortest_path#for:a in self._graph~2 {lead}
construct another graph that is a dict of dicts of priorities
(used as edge weights in Dijkstra's algorithm)

## TransformGraph.find_shortest_path#assign:q {lead}
entries in q are [distance, count, nodeobj, pathlist]
count is needed because in py 3.x, tie-breaking fails on the nodes.
this way, insertion order is preserved if the weights are the same

## TransformGraph.find_shortest_path#assign:result {lead}
this dict will store the distance to node from ``fromsys`` and the path

## TransformGraph.find_shortest_path#while:len(q) > 0 {lead}
definitely starts as a valid heap because of the insert line; from the
node to itself is always the shortest distance

## TransformGraph.find_shortest_path#while:len(q) > 0/if:d == inf/assign:result[n] {lead}
everything left is unreachable from fromsys, just copy them to
the results and jump out of the loop

## TransformGraph.find_shortest_path#while:len(q) > 0/if:d == inf/else/if:n not in edgeweights/continue {lead}
this is a system that can be transformed to, but not from.

## TransformGraph.find_shortest_path#while:len(q) > 0/if:d == inf/else/for:n2 in edgeweights[n]/if:n2 not in result {trail}
already visited

## TransformGraph.find_shortest_path#while:len(q) > 0/if:d == inf/else/for:n2 in edgeweights[n]/if:n2 not in result/for:i in range(len(q)) {lead}
find where n2 is in the heap

## TransformGraph.find_shortest_path#assign:self._shortestpaths[fromsys] {lead}
cache for later use

## TransformGraph.get_transform {doc}
Generates and returns the CompositeTransform for a transformation
        between two coordinate systems.

        Parameters
        ----------
        fromsys : class
            The coordinate frame class to start from.
        tosys : class
            The coordinate frame class to transform into.

        Returns
        -------
        trans : `~astropy.coordinates.CompositeTransform` or None
            If there is a path from ``fromsys`` to ``tosys``, this is a
            transform object for that path.   If no path could be found, this is
            `None`.

        Notes
        -----
        A `~astropy.coordinates.CompositeTransform` is always returned, because
        `~astropy.coordinates.CompositeTransform` is slightly more adaptable in
        the way it can be called than other transform classes. Specifically, it
        takes care of intermediate steps of transformations in a way that is
        consistent with 1-hop transformations.

        

## TransformGraph.get_transform#for:p in path[1:] {trail}
first element is fromsys so we skip it

## TransformGraph.lookup_name {doc}

        Tries to locate the coordinate class with the provided alias.

        Parameters
        ----------
        name : str
            The alias to look up.

        Returns
        -------
        `BaseCoordinateFrame` subclass
            The coordinate class corresponding to the ``name`` or `None` if
            no such class exists.
        

## TransformGraph.get_names {doc}

        Returns all available transform names. They will all be
        valid arguments to `lookup_name`.

        Returns
        -------
        nms : list
            The aliases for coordinate systems.
        

## TransformGraph.to_dot_graph {doc}

        Converts this transform graph to the graphviz_ DOT format.

        Optionally saves it (requires `graphviz`_ be installed and on your path).

        .. _graphviz: http://www.graphviz.org/

        Parameters
        ----------
        priorities : bool
            If `True`, show the priority values for each transform.  Otherwise,
            the will not be included in the graph.
        addnodes : sequence of str
            Additional coordinate systems to add (this can include systems
            already in the transform graph, but they will only appear once).
        savefn : None or str
            The file name to save this graph to or `None` to not save
            to a file.
        savelayout : str
            The graphviz program to use to layout the graph (see
            graphviz_ for details) or 'plain' to just save the DOT graph
            content. Ignored if ``savefn`` is `None`.
        saveformat : str
            The graphviz output format. (e.g. the ``-Txxx`` option for
            the command line program - see graphviz docs for details).
            Ignored if ``savefn`` is `None`.
        color_edges : bool
            Color the edges between two nodes (frames) based on the type of
            transform. ``FunctionTransform``: red, ``StaticMatrixTransform``:
            blue, ``DynamicMatrixTransform``: green.

        Returns
        -------
        dotgraph : str
            A string with the DOT format graph.
        

## TransformGraph.to_dot_graph#for:a in self._graph~1 {lead}
find the node names

## TransformGraph.to_dot_graph#for:a in self._graph~2 {lead}
Now the edges

## TransformGraph.to_dot_graph#assign:lines {lead}
generate simple dot format graph

## TransformGraph.to_networkx_graph {doc}

        Converts this transform graph into a networkx graph.

        .. note::
            You must have the `networkx <https://networkx.github.io/>`_
            package installed for this to work.

        Returns
        -------
        nxgraph : ``networkx.Graph``
            This `~astropy.coordinates.TransformGraph` as a
            `networkx.Graph <https://networkx.github.io/documentation/stable/reference/classes/graph.html>`_.
        

## TransformGraph.to_networkx_graph#for:a in self._graph~1 {lead}
first make the nodes

## TransformGraph.to_networkx_graph#for:a in self._graph~2 {lead}
Now the edges

## TransformGraph.transform {doc}
A function decorator for defining transformations.

        .. note::
            If decorating a static method of a class, ``@staticmethod``
            should be  added *above* this decorator.

        Parameters
        ----------
        transcls : class
            The class of the transformation object to create.
        fromsys : class
            The coordinate frame class to start from.
        tosys : class
            The coordinate frame class to transform into.
        priority : float or int
            The priority if this transform when finding the shortest
            coordinate transform path - large numbers are lower priorities.

        Additional keyword arguments are passed into the ``transcls``
        constructor.

        Returns
        -------
        deco : function
            A function that can be called on another function as a decorator
            (see example).

        Notes
        -----
        This decorator assumes the first argument of the ``transcls``
        initializer accepts a callable, and that the second and third are
        ``fromsys`` and ``tosys``. If this is not true, you should just
        initialize the class manually and use
        `~astropy.coordinates.TransformGraph.add_transform` instead of this
        decorator.

        Examples
        --------
        ::

            graph = TransformGraph()

            class Frame1(BaseCoordinateFrame):
               ...

            class Frame2(BaseCoordinateFrame):
                ...

            @graph.transform(FunctionTransform, Frame1, Frame2)
            def f1_to_f2(f1_obj):
                ... do something with f1_obj ...
                return f2_obj

        

## TransformGraph.transform.deco#call:transcls {lead}
this doesn't do anything directly with the transform because
``register_graph=self`` stores it in the transform graph
automatically

## TransformGraph._add_merged_transform {doc}

        Add a single-step transform that encapsulates a multi-step transformation path,
        using the transforms that already exist in the graph.

        The created transform internally calls the existing transforms.  If all of the
        transforms are affine, the merged transform is
        `~astropy.coordinates.DynamicMatrixTransform` (if there are no
        origin shifts) or `~astropy.coordinates.AffineTransform`
        (otherwise).  If at least one of the transforms is not affine, the merged
        transform is
        `~astropy.coordinates.FunctionTransformWithFiniteDifference`.

        This method is primarily useful for defining loopback transformations
        (i.e., where ``fromsys`` and the final ``tosys`` are the same).

        Parameters
        ----------
        fromsys : class
            The coordinate frame class to start from.
        tosys : class
            The coordinate frame class to transform to.
        *furthersys : class
            Additional coordinate frame classes to transform to in order.
        priority : number
            The priority of this transform when finding the shortest
            coordinate transform path - large numbers are lower priorities.

        Notes
        -----
        Even though the created transform is a single step in the graph, it
        will still internally call the constituent transforms.  Thus, there is
        no performance benefit for using this created transform.

        For Astropy's built-in frames, loopback transformations typically use
        `~astropy.coordinates.ICRS` to be safe.  Transforming through an inertial
        frame ensures that changes in observation time and observer
        location/velocity are properly accounted for.

        An error will be raised if a direct transform between ``fromsys`` and
        ``tosys`` already exist.
        

## TransformGraph.impose_finite_difference_dt {doc}

        Context manager to impose a finite-difference time step on all applicable transformations.

        For each transformation in this transformation graph that has the attribute
        ``finite_difference_dt``, that attribute is set to the provided value.  The only standard
        transformation with this attribute is
        `~astropy.coordinates.FunctionTransformWithFiniteDifference`.

        Parameters
        ----------
        dt : `~astropy.units.Quantity` ['time'] or callable
            If a quantity, this is the size of the differential used to do the finite difference.
            If a callable, should accept ``(fromcoord, toframe)`` and return the ``dt`` value.
        

## CoordinateTransform {lead}
<-------------------Define the builtin transform classes-------------------->

## CoordinateTransform {doc}

    An object that transforms a coordinate from one system to another.
    Subclasses must implement `__call__` with the provided signature.
    They should also call this superclass's ``__init__`` in their
    ``__init__``.

    Parameters
    ----------
    fromsys : `~astropy.coordinates.BaseCoordinateFrame` subclass
        The coordinate frame class to start from.
    tosys : `~astropy.coordinates.BaseCoordinateFrame` subclass
        The coordinate frame class to transform into.
    priority : float or int
        The priority if this transform when finding the shortest
        coordinate transform path - large numbers are lower priorities.
    register_graph : `~astropy.coordinates.TransformGraph` or None
        A graph to register this transformation with on creation, or
        `None` to leave it unregistered.
    

## CoordinateTransform.__init__#if:register_graph/call:self.register {lead}
this will do the type-checking when it adds to the graph

## CoordinateTransform.__init__#if:hasattr(fromsys, "frame_attributes") and hasattr(tosys, "frame_attributes")/for:from_nm in fromsys.frame_attributes {lead}
the if statement is there so that non-frame things might be usable
if it makes sense

## CoordinateTransform.register {doc}

        Add this transformation to the requested Transformation graph,
        replacing anything already connecting these two coordinates.

        Parameters
        ----------
        graph : `~astropy.coordinates.TransformGraph` object
            The graph to register this transformation with.
        

## CoordinateTransform.unregister {doc}

        Remove this transformation from the requested transformation
        graph.

        Parameters
        ----------
        graph : a TransformGraph object
            The graph to unregister this transformation from.

        Raises
        ------
        ValueError
            If this is not currently in the transform graph.
        

## CoordinateTransform.__call__ {doc}

        Does the actual coordinate transformation from the ``fromsys`` class to
        the ``tosys`` class.

        Parameters
        ----------
        fromcoord : `~astropy.coordinates.BaseCoordinateFrame` subclass instance
            An object of class matching ``fromsys`` that is to be transformed.
        toframe : object
            An object that has the attributes necessary to fully specify the
            frame.  That is, it must have attributes with names that match the
            keys of the dictionary ``tosys.frame_attributes``.
            Typically this is of class ``tosys``, but it *might* be
            some other class as long as it has the appropriate attributes.

        Returns
        -------
        tocoord : `~astropy.coordinates.BaseCoordinateFrame` subclass instance
            The new coordinate after the transform has been applied.
        

## FunctionTransform {doc}

    A coordinate transformation defined by a function that accepts a
    coordinate object and returns the transformed coordinate object.

    Parameters
    ----------
    func : callable
        The transformation function. Should have a call signature
        ``func(formcoord, toframe)``. Note that, unlike
        `CoordinateTransform.__call__`, ``toframe`` is assumed to be of type
        ``tosys`` for this function.
    fromsys : class
        The coordinate frame class to start from.
    tosys : class
        The coordinate frame class to transform into.
    priority : float or int
        The priority if this transform when finding the shortest
        coordinate transform path - large numbers are lower priorities.
    register_graph : `~astropy.coordinates.TransformGraph` or None
        A graph to register this transformation with on creation, or
        `None` to leave it unregistered.

    Raises
    ------
    TypeError
        If ``func`` is not callable.
    ValueError
        If ``func`` cannot accept two arguments.


    

## FunctionTransformWithFiniteDifference {doc}
Transormation based on functions using finite difference for velocities.

    A coordinate transformation that works like a
    `~astropy.coordinates.FunctionTransform`, but computes velocity shifts
    based on the finite-difference relative to one of the frame attributes.
    Note that the transform function should *not* change the differential at
    all in this case, as any differentials will be overridden.

    When a differential is in the from coordinate, the finite difference
    calculation has two components. The first part is simple the existing
    differential, but re-orientation (using finite-difference techniques) to
    point in the direction the velocity vector has in the *new* frame. The
    second component is the "induced" velocity.  That is, the velocity
    intrinsic to the frame itself, estimated by shifting the frame using the
    ``finite_difference_frameattr_name`` frame attribute a small amount
    (``finite_difference_dt``) in time and re-calculating the position.

    Parameters
    ----------
    finite_difference_frameattr_name : str or None
        The name of the frame attribute on the frames to use for the finite
        difference.  Both the to and the from frame will be checked for this
        attribute, but only one needs to have it. If None, no velocity
        component induced from the frame itself will be included - only the
        re-orientation of any existing differential.
    finite_difference_dt : `~astropy.units.Quantity` ['time'] or callable
        If a quantity, this is the size of the differential used to do the
        finite difference.  If a callable, should accept
        ``(fromcoord, toframe)`` and return the ``dt`` value.
    symmetric_finite_difference : bool
        If True, the finite difference is computed as
        :math:`\frac{x(t + \Delta t / 2) - x(t + \Delta t / 2)}{\Delta t}`, or
        if False, :math:`\frac{x(t + \Delta t) - x(t)}{\Delta t}`.  The latter
        case has slightly better performance (and more stable finite difference
        behavior).

    All other parameters are identical to the initializer for
    `~astropy.coordinates.FunctionTransform`.

    

## FunctionTransformWithFiniteDifference.__call__#assign:supcall {post}
this is the finite difference case

## FunctionTransformWithFiniteDifference.__call__#if:fromcoord.data.differentials/assign:fromcoord_cart {lead}
first we use the existing differential to compute an offset due to
the already-existing velocity, but in the new frame

## FunctionTransformWithFiniteDifference.__call__#if:fromcoord.data.differentials/assign:attrname {lead}
now we compute the "induced" velocities due to any movement in
the frame itself over time

## BaseAffineTransform {doc}
Base class for common functionality between the ``AffineTransform``-type
    subclasses.

    This base class is needed because `~astropy.coordinates.AffineTransform`
    and the matrix transform classes share the ``__call__()`` method, but
    differ in how they generate the affine parameters.
    `~astropy.coordinates.StaticMatrixTransform` passes in a matrix stored as a
    class attribute, and both of the matrix transforms pass in ``None`` for the
    offset. Hence, user subclasses would likely want to subclass this (rather
    than `~astropy.coordinates.AffineTransform`) if they want to provide
    alternative transformations using this machinery.

    

## BaseAffineTransform._apply_transform#if:matrix is None and offset is None {lead}
Bail out if no transform is actually requested

## BaseAffineTransform._apply_transform#assign:_unit_diffs {lead}
list of unit differentials

## BaseAffineTransform._apply_transform#if:isinstance(data, UnitSphericalRepresentation) and offset is not None {lead}
Some initial checking to short-circuit doing any re-representation if
we're going to fail anyways:

## BaseAffineTransform._apply_transform#if:isinstance(data, UnitSphericalRepresentation) and offset is not None/elif:has_velocity and (unit_vel_diff or rad_vel_diff) and offset is not None and "s" in offset.differentials/raise:TypeError {lead}
Coordinate has a velocity, but it is not a full-space velocity
that we need to do a velocity offset

## BaseAffineTransform._apply_transform#if:isinstance(data, UnitSphericalRepresentation) and offset is not None/elif:len(data.differentials) > 1/raise:ValueError {lead}
We should never get here because the frame initializer shouldn't
allow more differentials, but this just adds protection for
subclasses that somehow skip the checks

## BaseAffineTransform._apply_transform#if:has_velocity and isinstance(data, UnitSphericalRepresentation) and not unit_vel_diff and not rad_vel_diff {lead}
If the representation is a UnitSphericalRepresentation, and this is
just a MatrixTransform, we have to try to turn the differential into a
Unit version of the differential (if no radial velocity) or a
sphericaldifferential with zero proper motion (if only a radial
velocity) so that the matrix operation works

## BaseAffineTransform._apply_transform#if:has_velocity and isinstance(data, UnitSphericalRepresentation) and not unit_vel_diff and not rad_vel_diff/assign:unit_diff {lead}
retrieve just velocity differential

## BaseAffineTransform._apply_transform#if:has_velocity and isinstance(data, UnitSphericalRepresentation) and not unit_vel_diff and not rad_vel_diff/assign:data/arg:{"s": unit_diff}/key:s {trail}
updates key

## BaseAffineTransform._apply_transform#if:has_velocity and isinstance(data, UnitSphericalRepresentation) and not unit_vel_diff and not rad_vel_diff/elif:rad_vel_diff {lead}
If it's a RadialDifferential, we flat-out ignore the differentials
This is because, by this point (past the validation above), we can
only possibly be doing a rotation-only transformation, and that
won't change the radial differential. We later add it back in

## BaseAffineTransform._apply_transform#assign:rep~1 {lead}
Convert the representation and differentials to cartesian without
having them attached to a frame

## BaseAffineTransform._apply_transform#if:matrix is not None {lead}
Only do transform if matrix is specified. This is for speed in
transformations that only specify an offset (e.g., LSR)

## BaseAffineTransform._apply_transform#if:matrix is not None/assign:rep {lead}
Note: this applies to both representation and differentials

## BaseAffineTransform._apply_transform#if:offset is not None {lead}
TODO: if we decide to allow arithmetic between representations that
contain differentials, this can be tidied up

## BaseAffineTransform._apply_transform#if:has_velocity and not rad_vel_diff {lead}
We need a velocity (time derivative) and, for now, are strict: the
representation can only contain a velocity differential and no others.

## BaseAffineTransform._apply_transform#if:has_velocity and not rad_vel_diff/assign:veldiff {trail}
already in Cartesian form

## BaseAffineTransform._apply_transform#if:isinstance(fromcoord.data, UnitSphericalRepresentation)/if:has_velocity and not unit_vel_diff and not rad_vel_diff {lead}
Special-case this because otherwise the return object will think
it has a valid distance with the default return (a
CartesianRepresentation instance)

## BaseAffineTransform._apply_transform#if:isinstance(fromcoord.data, UnitSphericalRepresentation)/if:has_velocity and not unit_vel_diff and not rad_vel_diff/assign:newdiff~1 {lead}
We have to first represent as the Unit types we converted to,
then put the d_distance information back in to the
differentials and re-represent as their original forms

## BaseAffineTransform._apply_transform#if:isinstance(fromcoord.data, UnitSphericalRepresentation)/assign:newrep~1/arg:fromcoord.data.__class__ {trail}
drops diffs

## BaseAffineTransform._apply_transform#if:isinstance(fromcoord.data, UnitSphericalRepresentation)/elif:has_velocity and unit_vel_diff/assign:diff_cls {lead}
Here, we're in the case where the representation is not
UnitSpherical, but the differential *is* one of the UnitSpherical
types. We have to convert back to that differential class or the
resulting frame will think it has a valid radial_velocity. This
can probably be cleaned up: we currently have to go through the
dimensional version of the differential before representing as the
unit differential so that the units work out (the distance length
unit shouldn't appear in the resulting proper motions)

## BaseAffineTransform._apply_transform#if:has_velocity and rad_vel_diff {lead}
We pulled the radial differential off of the representation
earlier, so now we need to put it back. But, in order to do that, we
have to turn the representation into a repr that is compatible with
having a RadialDifferential

## AffineTransform {doc}

    A coordinate transformation specified as a function that yields a 3 x 3
    cartesian transformation matrix and a tuple of displacement vectors.

    See `~astropy.coordinates.Galactocentric` for
    an example.

    Parameters
    ----------
    transform_func : callable
        A callable that has the signature ``transform_func(fromcoord, toframe)``
        and returns: a (3, 3) matrix that operates on ``fromcoord`` in a
        Cartesian representation, and a ``CartesianRepresentation`` with
        (optionally) an attached velocity ``CartesianDifferential`` to represent
        a translation and offset in velocity to apply after the matrix
        operation.
    fromsys : class
        The coordinate frame class to start from.
    tosys : class
        The coordinate frame class to transform into.
    priority : float or int
        The priority if this transform when finding the shortest
        coordinate transform path - large numbers are lower priorities.
    register_graph : `~astropy.coordinates.TransformGraph` or None
        A graph to register this transformation with on creation, or
        `None` to leave it unregistered.

    Raises
    ------
    TypeError
        If ``transform_func`` is not callable

    

## StaticMatrixTransform {doc}

    A coordinate transformation defined as a 3 x 3 cartesian
    transformation matrix.

    This is distinct from DynamicMatrixTransform in that this kind of matrix is
    independent of frame attributes.  That is, it depends *only* on the class of
    the frame.

    Parameters
    ----------
    matrix : array-like or callable
        A 3 x 3 matrix for transforming 3-vectors. In most cases will
        be unitary (although this is not strictly required). If a callable,
        will be called *with no arguments* to get the matrix.
    fromsys : class
        The coordinate frame class to start from.
    tosys : class
        The coordinate frame class to transform into.
    priority : float or int
        The priority if this transform when finding the shortest
        coordinate transform path - large numbers are lower priorities.
    register_graph : `~astropy.coordinates.TransformGraph` or None
        A graph to register this transformation with on creation, or
        `None` to leave it unregistered.

    Raises
    ------
    ValueError
        If the matrix is not 3 x 3

    

## DynamicMatrixTransform {doc}

    A coordinate transformation specified as a function that yields a
    3 x 3 cartesian transformation matrix.

    This is similar to, but distinct from StaticMatrixTransform, in that the
    matrix for this class might depend on frame attributes.

    Parameters
    ----------
    matrix_func : callable
        A callable that has the signature ``matrix_func(fromcoord, toframe)`` and
        returns a 3 x 3 matrix that converts ``fromcoord`` in a cartesian
        representation to the new coordinate system.
    fromsys : class
        The coordinate frame class to start from.
    tosys : class
        The coordinate frame class to transform into.
    priority : float or int
        The priority if this transform when finding the shortest
        coordinate transform path - large numbers are lower priorities.
    register_graph : `~astropy.coordinates.TransformGraph` or None
        A graph to register this transformation with on creation, or
        `None` to leave it unregistered.

    Raises
    ------
    TypeError
        If ``matrix_func`` is not callable

    

## CompositeTransform {doc}

    A transformation constructed by combining together a series of single-step
    transformations.

    Note that the intermediate frame objects are constructed using any frame
    attributes in ``toframe`` or ``fromframe`` that overlap with the intermediate
    frame (``toframe`` favored over ``fromframe`` if there's a conflict).  Any frame
    attributes that are not present use the defaults.

    Parameters
    ----------
    transforms : sequence of `~astropy.coordinates.CoordinateTransform` object
        The sequence of transformations to apply.
    fromsys : class
        The coordinate frame class to start from.
    tosys : class
        The coordinate frame class to transform into.
    priority : float or int
        The priority if this transform when finding the shortest
        coordinate transform path - large numbers are lower priorities.
    register_graph : `~astropy.coordinates.TransformGraph` or None
        A graph to register this transformation with on creation, or
        `None` to leave it unregistered.
    collapse_static_mats : bool
        If `True`, consecutive `~astropy.coordinates.StaticMatrixTransform`
        will be collapsed into a single transformation to speed up the
        calculation.

    

## CompositeTransform._combine_statics {doc}

        Combines together sequences of StaticMatrixTransform's into a single
        transform and returns it.
        

## CompositeTransform.__call__#for:t in self.transforms/assign:frattrs {lead}
build an intermediate frame with attributes taken from either
`toframe`, or if not there, `fromcoord`, or if not there, use
the defaults
TODO: caching this information when creating the transform may
speed things up a lot

## CompositeTransform.__call__#return {lead}
this is safe even in the case where self.transforms is empty, because
coordinate objects are immutable, so copying is not needed

## CompositeTransform._as_single_transform {doc}

        Return an encapsulated version of the composite transform so that it appears to
        be a single transform.

        The returned transform internally calls the constituent transforms.  If all of
        the transforms are affine, the merged transform is
        `~astropy.coordinates.DynamicMatrixTransform` (if there are no
        origin shifts) or `~astropy.coordinates.AffineTransform`
        (otherwise).  If at least one of the transforms is not affine, the merged
        transform is
        `~astropy.coordinates.FunctionTransformWithFiniteDifference`.
        

## CompositeTransform._as_single_transform#assign:transforms {lead}
Create a list of the transforms including flattening any constituent CompositeTransform

## CompositeTransform._as_single_transform#if:all(isinstance(t, BaseAffineTransform) for t in transforms)/assign:fixed_origin {lead}
Check if there may be an origin shift

## CompositeTransform._as_single_transform.single_transform~1 {lead}
Dynamically define the transformation function

## CompositeTransform._as_single_transform.single_transform~1#if:from_coo.is_equivalent_frame(to_frame) {trail}
loopback to the same frame

## CompositeTransform._as_single_transform.single_transform~1#assign:merged_attr {lead}
Create a merged attribute dictionary for any intermediate frames
For any attributes shared by the "from"/"to" frames, the "to" frame takes
  precedence because this is the same choice implemented in __call__()

## CompositeTransform._as_single_transform.single_transform~1#for:i, t in enumerate(transforms) {lead}
Step through each transform step (frame A -> frame B)

## CompositeTransform._as_single_transform.single_transform~1#for:i, t in enumerate(transforms)/if:i == 0 {lead}
Extract the relevant attributes for frame A

## CompositeTransform._as_single_transform.single_transform~1#for:i, t in enumerate(transforms)/if:i == 0/assign:a_attr {lead}
If frame A is actually the initial frame, preserve its attributes

## CompositeTransform._as_single_transform.single_transform~1#for:i, t in enumerate(transforms)/assign:b_attr {lead}
Extract the relevant attributes for frame B

## CompositeTransform._as_single_transform.single_transform~1#for:i, t in enumerate(transforms)/assign:next_affine_params {lead}
Obtain the affine parameters for the transform
Note that we insert some dummy data into frame A because the transformation
  machinery requires there to be data present.  Removing that limitation
  is a possible TODO, but some care would need to be taken because some affine
  transforms have branching code depending on the presence of differentials.

## CompositeTransform._as_single_transform.single_transform~1#for:i, t in enumerate(transforms)/assign:affine_params {lead}
Combine the affine parameters with the running set

## CompositeTransform._as_single_transform.single_transform~1#return {lead}
If there is no origin shift, return only the matrix

## CompositeTransform._as_single_transform#if:all(isinstance(t, BaseAffineTransform) for t in transforms)/assign:transform_type {lead}
The return type depends on whether there is any origin shift

## CompositeTransform._as_single_transform.single_transform~2 {lead}
Dynamically define the transformation function

## CompositeTransform._as_single_transform.single_transform~2#if:from_coo.is_equivalent_frame(to_frame) {trail}
loopback to the same frame

## _combine_affine_params {doc}

    Combine two sets of affine parameters.

    The parameters for an affine transformation are a 3 x 3 Cartesian
    transformation matrix and a displacement vector, which can include an
    attached velocity.  Either type of parameter can be ``None``.
    

## _combine_affine_params#if:M is not None and next_M is not None {lead}
Multiply the transformation matrices if they both exist

## _combine_affine_params#if:vec is not None/if:next_M is not None {lead}
Transform the first displacement vector by the second transformation matrix

## _combine_affine_params#if:vec is not None/if:next_vec is not None {lead}
Calculate the new displacement vector

## _combine_affine_params#if:vec is not None/if:next_vec is not None/if:"s" in vec.differentials and "s" in next_vec.differentials/assign:new_vec_velocity {lead}
Adding vectors with velocities takes more steps
TODO: Add support in representation.py

## trans_to_color {lead}
map class names to colorblind-safe colors

## <module>#assign:trans_to_color[AffineTransform] {trail}
gray

## <module>#assign:trans_to_color[FunctionTransform] {trail}
dark red-ish/brown

## <module>#assign:trans_to_color[FunctionTransformWithFiniteDifference] {trail}
red-ish

## <module>#assign:trans_to_color[StaticMatrixTransform] {trail}
blue-ish

## <module>#assign:trans_to_color[DynamicMatrixTransform] {trail}
green-ish
