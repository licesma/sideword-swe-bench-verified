---
style: numpy
---

## <module> {doc}

matplotlib includes a framework for arbitrary geometric
transformations that is used determine the final position of all
elements drawn on the canvas.

Transforms are composed into trees of :class:`TransformNode` objects
whose actual value depends on their children.  When the contents of
children change, their parents are automatically invalidated.  The
next time an invalidated transform is accessed, it is recomputed to
reflect those changes.  This invalidation/caching approach prevents
unnecessary recomputations of transforms, and contributes to better
interactive performance.

For example, here is a graph of the transform tree used to plot data
to the graph:

.. image:: ../_static/transforms.png

The framework can be used for both affine and non-affine
transformations.  However, for speed, we want use the backend
renderers to perform affine transformations whenever possible.
Therefore, it is possible to perform just the affine or non-affine
part of a transformation on a set of data.  The affine is always
assumed to occur after the non-affine.  For any transform::

  full transform == non-affine part + affine part

The backends are not expected to handle non-affine transformations
themselves.


## <module>#import:re {lead}
Note: There are a number of places in the code where we use `np.min` or
`np.minimum` instead of the builtin `min`, and likewise for `max`.  This is
done so that `nan`s are propagated, instead of being silently dropped.

## _indent_str {trail}
textwrap.indent(str(obj), 4) on Py3.

## TransformNode {doc}

    :class:`TransformNode` is the base class for anything that
    participates in the transform tree and needs to invalidate its
    parents or be invalidated.  This includes classes that are not
    really transforms, such as bounding boxes, since some transforms
    depend on bounding boxes to compute their values.
    

## TransformNode.INVALID_NON_AFFINE {lead}
Invalidation may affect only the affine part.  If the
invalidation was "affine-only", the _invalid member is set to
INVALID_AFFINE_ONLY

## TransformNode.is_affine {lead}
Some metadata about the transform, used to determine whether an
invalidation is affine-only

## TransformNode.__init__ {doc}

        Creates a new :class:`TransformNode`.

        Parameters
        ----------
        shorthand_name : str
            A string representing the "name" of the transform. The name carries
            no significance other than to improve the readability of
            ``str(transform)`` when DEBUG=True.
        

## TransformNode._invalid {lead}
TransformNodes start out as invalid until their values are
computed for the first time.

## TransformNode.__str__#return {lead}
either just return the name of this TransformNode, or its repr

## TransformNode.__getstate__#return {lead}
turn the dictionary with weak values into a normal dictionary

## TransformNode.__setstate__#assign:self._parents {lead}
turn the normal dictionary back into a dictionary with weak values
The extra lambda is to provide a callback to remove dead
weakrefs from the dictionary when garbage collection is done.

## TransformNode.invalidate {doc}

        Invalidate this :class:`TransformNode` and triggers an
        invalidation of its ancestors.  Should be called any
        time the transform changes.
        

## TransformNode._invalidate_internal {doc}

        Called by :meth:`invalidate` and subsequently ascends the transform
        stack calling each TransformNode's _invalidate_internal method.
        

## TransformNode._invalidate_internal#param:self {post}
determine if this call will be an extension to the invalidation
status. If not, then a shortcut means that we needn't invoke an
invalidation up the transform stack as it will already have been
invalidated.

## TransformNode._invalidate_internal#assign:status_changed {lead}
N.B This makes the invalidation sticky, once a transform has been
invalidated as NON_AFFINE, then it will always be invalidated as
NON_AFFINE even when triggered with a AFFINE_ONLY invalidation.
In most cases this is not a problem (i.e. for interactive panning and
zooming) and the only side effect will be on performance.

## TransformNode._invalidate_internal#if:self.pass_through or status_changed/for:parent in list(self._parents.values())/assign:parent {lead}
Dereference the weak reference

## TransformNode.set_children~1 {doc}

        Set the children of the transform, to let the invalidation
        system know which transforms can invalidate this transform.
        Should be called from the constructor of any transforms that
        depend on other transforms.
        

## TransformNode.set_children~1#for:child in children {lead}
Parents are stored as weak references, so that if the
parents are destroyed, references from the children won't
keep them alive.

## TransformNode.set_children~1#for:child in children/assign:ref {lead}
Use weak references so this dictionary won't keep obsolete nodes
alive; the callback deletes the dictionary entry. This is a
performance improvement over using WeakValueDictionary.

## TransformNode.frozen {doc}

        Returns a frozen copy of this transform node.  The frozen copy
        will not update when its children change.  Useful for storing
        a previously known state of a transform where
        ``copy.deepcopy()`` might normally be used.
        

## TransformNode.write_graphviz {doc}

            For debugging purposes.

            Writes the transform tree rooted at 'self' to a graphviz "dot"
            format file.  This file can be run through the "dot" utility
            to produce a graph of the transform tree.

            Affine transforms are marked in blue.  Bounding boxes are
            marked in yellow.

            *fobj*: A Python file-like object

            Once the "dot" file has been created, it can be turned into a
            png easily with::

                $> dot -Tpng -o $OUTPUT_FILE $DOT_FILE

            

## BboxBase {doc}

    This is the base class of all bounding boxes, and provides
    read-only access to its data.  A mutable bounding box is provided
    by the :class:`Bbox` class.

    The canonical representation is as two points, with no
    restrictions on their ordering.  Convenience properties are
    provided to get the left, bottom, right and top edges and width
    and height, but these are not stored explicitly.
    

## BboxBase.is_unit {doc}
Return whether this is the unit box (from (0, 0) to (1, 1)).

## BboxBase.x0 {doc}

        The first of the pair of *x* coordinates that define the bounding box.

        This is not guaranteed to be less than :attr:`x1` (for that, use
        :attr:`xmin`).
        

## BboxBase.y0 {doc}

        The first of the pair of *y* coordinates that define the bounding box.

        This is not guaranteed to be less than :attr:`y1` (for that, use
        :attr:`ymin`).
        

## BboxBase.x1 {doc}

        The second of the pair of *x* coordinates that define the bounding box.

        This is not guaranteed to be greater than :attr:`x0` (for that, use
        :attr:`xmax`).
        

## BboxBase.y1 {doc}

        The second of the pair of *y* coordinates that define the bounding box.

        This is not guaranteed to be greater than :attr:`y0` (for that, use
        :attr:`ymax`).
        

## BboxBase.p0 {doc}

        The first pair of (*x*, *y*) coordinates that define the bounding box.

        This is not guaranteed to be the bottom-left corner (for that, use
        :attr:`min`).
        

## BboxBase.p1 {doc}

        The second pair of (*x*, *y*) coordinates that define the bounding box.

        This is not guaranteed to be the top-right corner (for that, use
        :attr:`max`).
        

## BboxBase.xmin {doc}
The left edge of the bounding box.

## BboxBase.ymin {doc}
The bottom edge of the bounding box.

## BboxBase.xmax {doc}
The right edge of the bounding box.

## BboxBase.ymax {doc}
The top edge of the bounding box.

## BboxBase.min {doc}
The bottom-left corner of the bounding box.

## BboxBase.max {doc}
The top-right corner of the bounding box.

## BboxBase.intervalx {doc}

        The pair of *x* coordinates that define the bounding box.

        This is not guaranteed to be sorted from left to right.
        

## BboxBase.intervaly {doc}

        The pair of *y* coordinates that define the bounding box.

        This is not guaranteed to be sorted from bottom to top.
        

## BboxBase.width {doc}
The (signed) width of the bounding box.

## BboxBase.height {doc}
The (signed) height of the bounding box.

## BboxBase.size {doc}
The (signed) width and height of the bounding box.

## BboxBase.bounds {doc}
Return (:attr:`x0`, :attr:`y0`, :attr:`width`, :attr:`height`).

## BboxBase.extents {doc}
Return (:attr:`x0`, :attr:`y0`, :attr:`x1`, :attr:`y1`).

## BboxBase.extents#return {trail}
flatten returns a copy.

## BboxBase.containsx {doc}

        Return whether *x* is in the closed (:attr:`x0`, :attr:`x1`) interval.
        

## BboxBase.containsy {doc}

        Return whether *y* is in the closed (:attr:`y0`, :attr:`y1`) interval.
        

## BboxBase.contains {doc}

        Return whether ``(x, y)`` is in the bounding box or on its edge.
        

## BboxBase.overlaps {doc}

        Return whether this bounding box overlaps with the other bounding box.

        Parameters
        ----------
        other : BboxBase
        

## BboxBase.fully_containsx {doc}

        Return whether *x* is in the open (:attr:`x0`, :attr:`x1`) interval.
        

## BboxBase.fully_containsy {doc}

        Return whether *y* is in the open (:attr:`y0`, :attr:`y1`) interval.
        

## BboxBase.fully_contains {doc}

        Return whether ``x, y`` is in the bounding box, but not on its edge.
        

## BboxBase.fully_overlaps {doc}

        Return whether this bounding box overlaps with the other bounding box,
        not including the edges.

        Parameters
        ----------
        other : BboxBase
        

## BboxBase.transformed {doc}

        Construct a `Bbox` by statically transforming this one by *transform*.
        

## BboxBase.inverse_transformed {doc}

        Construct a `Bbox` by statically transforming this one by the inverse
        of *transform*.
        

## BboxBase.anchored {doc}

        Return a copy of the :class:`Bbox`, shifted to position *c*
        within a container.

        Parameters
        ----------
        c : (float, float) or str
            May be either:

            * A sequence (*cx*, *cy*) where *cx* and *cy* range from 0
              to 1, where 0 is left or bottom and 1 is right or top

            * a string:
              - 'C' for centered
              - 'S' for bottom-center
              - 'SE' for bottom-left
              - 'E' for left
              - etc.

        container : Bbox, optional
            The box within which the :class:`Bbox` is positioned; it defaults
            to the initial :class:`Bbox`.
        

## BboxBase.shrunk {doc}

        Return a copy of the :class:`Bbox`, shrunk by the factor *mx*
        in the *x* direction and the factor *my* in the *y* direction.
        The lower left corner of the box remains unchanged.  Normally
        *mx* and *my* will be less than 1, but this is not enforced.
        

## BboxBase.shrunk_to_aspect {doc}

        Return a copy of the :class:`Bbox`, shrunk so that it is as
        large as it can be while having the desired aspect ratio,
        *box_aspect*.  If the box coordinates are relative---that
        is, fractions of a larger box such as a figure---then the
        physical aspect ratio of that figure is specified with
        *fig_aspect*, so that *box_aspect* can also be given as a
        ratio of the absolute dimensions, not the relative dimensions.
        

## BboxBase.splitx {doc}

        Return a list of new `Bbox` objects formed by splitting the original
        one with vertical lines at fractional positions given by *args*.
        

## BboxBase.splity {doc}

        Return a list of new `Bbox` objects formed by splitting the original
        one with horizontal lines at fractional positions given by *args*.
        

## BboxBase.count_contains {doc}

        Count the number of vertices contained in the :class:`Bbox`.
        Any vertices with a non-finite x or y value are ignored.

        Parameters
        ----------
        vertices : Nx2 Numpy array.
        

## BboxBase.count_overlaps {doc}

        Count the number of bounding boxes that overlap this one.

        Parameters
        ----------
        bboxes : sequence of :class:`BboxBase` objects
        

## BboxBase.expanded {doc}

        Construct a `Bbox` by expanding this one around its center by the
        factors *sw* and *sh*.
        

## BboxBase.padded {doc}
Construct a `Bbox` by padding this one on all four sides by *p*.

## BboxBase.translated {doc}
Construct a `Bbox` by translating this one by *tx* and *ty*.

## BboxBase.corners {doc}

        Return the corners of this rectangle as an array of points.

        Specifically, this returns the array
        ``[[x0, y0], [x0, y1], [x1, y0], [x1, y1]]``.
        

## BboxBase.rotated {doc}

        Return a new bounding box that bounds a rotated version of
        this bounding box by the given radians.  The new bounding box
        is still aligned with the axes, of course.
        

## BboxBase.union {doc}
Return a `Bbox` that contains all of the given *bboxes*.

## BboxBase.intersection {doc}

        Return the intersection of *bbox1* and *bbox2* if they intersect, or
        None if they don't.
        

## Bbox {doc}

    A mutable bounding box.
    

## Bbox.__init__~1 {doc}

        Parameters
        ----------
        points : ndarray
            A 2x2 numpy array of the form ``[[x0, y0], [x1, y1]]``.

        Notes
        -----
        If you need to create a :class:`Bbox` object from another form
        of data, consider the static methods :meth:`unit`,
        :meth:`from_bounds` and :meth:`from_extents`.
        

## Bbox._points_orig {lead}
it is helpful in some contexts to know if the bbox is a
default or has been mutated; we store the orig points to
support the mutated methods

## Bbox.unit {doc}

        (staticmethod) Create a new unit :class:`Bbox` from (0, 0) to
        (1, 1).
        

## Bbox.null {doc}

        (staticmethod) Create a new null :class:`Bbox` from (inf, inf) to
        (-inf, -inf).
        

## Bbox.from_bounds {doc}

        (staticmethod) Create a new :class:`Bbox` from *x0*, *y0*,
        *width* and *height*.

        *width* and *height* may be negative.
        

## Bbox.from_extents {doc}

        (staticmethod) Create a new Bbox from *left*, *bottom*,
        *right* and *top*.

        The *y*-axis increases upwards.
        

## Bbox.ignore {doc}

        Set whether the existing bounds of the box should be ignored
        by subsequent calls to :meth:`update_from_data_xy`.

        value : bool
           - When ``True``, subsequent calls to :meth:`update_from_data_xy`
             will ignore the existing bounds of the :class:`Bbox`.

           - When ``False``, subsequent calls to :meth:`update_from_data_xy`
             will include the existing bounds of the :class:`Bbox`.
        

## Bbox.update_from_path {doc}

        Update the bounds of the :class:`Bbox` based on the passed in
        data.  After updating, the bounds will have positive *width*
        and *height*; *x0* and *y0* will be the minimal values.

        Parameters
        ----------
        path : :class:`~matplotlib.path.Path`

        ignore : bool, optional
           - when ``True``, ignore the existing bounds of the :class:`Bbox`.
           - when ``False``, include the existing bounds of the :class:`Bbox`.
           - when ``None``, use the last value passed to :meth:`ignore`.

        updatex, updatey : bool, optional
            When ``True``, update the x/y values.
        

## Bbox.update_from_data_xy {doc}

        Update the bounds of the :class:`Bbox` based on the passed in
        data.  After updating, the bounds will have positive *width*
        and *height*; *x0* and *y0* will be the minimal values.

        Parameters
        ----------
        xy : ndarray
            A numpy array of 2D points.

        ignore : bool, optional
           - When ``True``, ignore the existing bounds of the :class:`Bbox`.
           - When ``False``, include the existing bounds of the :class:`Bbox`.
           - When ``None``, use the last value passed to :meth:`ignore`.

        updatex, updatey : bool, optional
            When ``True``, update the x/y values.
        

## Bbox.get_points {doc}

        Get the points of the bounding box directly as a numpy array
        of the form: ``[[x0, y0], [x1, y1]]``.
        

## Bbox.set_points {doc}

        Set the points of the bounding box directly from a numpy array
        of the form: ``[[x0, y0], [x1, y1]]``.  No error checking is
        performed, as this method is mainly for internal use.
        

## Bbox.set {doc}

        Set this bounding box from the "frozen" bounds of another
        :class:`Bbox`.
        

## Bbox.mutated {doc}
Return whether the bbox has changed since init.

## Bbox.mutatedx {doc}
Return whether the x-limits have changed since init.

## Bbox.mutatedy {doc}
Return whether the y-limits have changed since init.

## TransformedBbox {doc}

    A :class:`Bbox` that is automatically transformed by a given
    transform.  When either the child bounding box or transform
    changes, the bounds of this bbox will update accordingly.
    

## TransformedBbox.__init__ {doc}

        Parameters
        ----------
        bbox : :class:`Bbox`

        transform : :class:`Transform`
        

## TransformedBbox.get_points~1#if:self._invalid {lead}
docstring inherited

## TransformedBbox.get_points~1#if:self._invalid/assign:points~1 {lead}
Transform all four points, then make a new bounding box
from the result, taking care to make the orientation the
same.

## LockableBbox {doc}

    A :class:`Bbox` where some elements may be locked at certain values.

    When the child bounding box changes, the bounds of this bbox will update
    accordingly with the exception of the locked elements.
    

## LockableBbox.__init__ {doc}

        Parameters
        ----------
        bbox : Bbox
            The child bounding box to wrap.

        x0 : float or None
            The locked value for x0, or None to leave unlocked.

        y0 : float or None
            The locked value for y0, or None to leave unlocked.

        x1 : float or None
            The locked value for x1, or None to leave unlocked.

        y1 : float or None
            The locked value for y1, or None to leave unlocked.

        

## LockableBbox.get_points~1#if:self._invalid {lead}
docstring inherited

## LockableBbox.locked_x0~1 {doc}

        float or None: The value used for the locked x0.
        

## LockableBbox.locked_y0~1 {doc}

        float or None: The value used for the locked y0.
        

## LockableBbox.locked_x1~1 {doc}

        float or None: The value used for the locked x1.
        

## LockableBbox.locked_y1~1 {doc}

        float or None: The value used for the locked y1.
        

## Transform {doc}

    The base class of all :class:`TransformNode` instances that
    actually perform a transformation.

    All non-affine transformations should be subclasses of this class.
    New affine transformations should be subclasses of
    :class:`Affine2D`.

    Subclasses of this class should override the following members (at
    minimum):

      - :attr:`input_dims`
      - :attr:`output_dims`
      - :meth:`transform`
      - :attr:`is_separable`
      - :attr:`has_inverse`
      - :meth:`inverted` (if :attr:`has_inverse` is True)

    If the transform needs to do something non-standard with
    :class:`matplotlib.path.Path` objects, such as adding curves
    where there were once line segments, it should override:

      - :meth:`transform_path`
    

## Transform.__add__ {doc}

        Composes two transforms together such that *self* is followed
        by *other*.
        

## Transform.__radd__ {doc}

        Composes two transforms together such that *self* is followed
        by *other*.
        

## Transform._iter_break_from_left_to_right {lead}
Equality is based on object identity for `Transform`s (so we don't
override `__eq__`), but some subclasses, such as TransformWrapper &
AffineBase, override this behavior.

## Transform._iter_break_from_left_to_right {doc}

        Returns an iterator breaking down this transform stack from left to
        right recursively. If self == ((A, N), A) then the result will be an
        iterator which yields I : ((A, N), A), followed by A : (N, A),
        followed by (A, N) : (A), but not ((A, N), A) : I.

        This is equivalent to flattening the stack then yielding
        ``flat_stack[:i], flat_stack[i:]`` where i=0..(n-1).

        

## Transform.depth {doc}

        Returns the number of transforms which have been chained
        together to form this Transform instance.

        .. note::

            For the special case of a Composite transform, the maximum depth
            of the two is returned.

        

## Transform.contains_branch {doc}

        Return whether the given transform is a sub-tree of this transform.

        This routine uses transform equality to identify sub-trees, therefore
        in many situations it is object id which will be used.

        For the case where the given transform represents the whole
        of this transform, returns True.

        

## Transform.contains_branch#for:_, sub_tree in self._iter_break_from_left_to_right() {lead}
check that a subtree is equal to other (starting from self)

## Transform.contains_branch_seperately {doc}

        Returns whether the given branch is a sub-tree of this transform on
        each separate dimension.

        A common use for this method is to identify if a transform is a blended
        transform containing an axes' data transform. e.g.::

            x_isdata, y_isdata = trans.contains_branch_seperately(ax.transData)

        

## Transform.contains_branch_seperately#return {lead}
for a non-blended transform each separate dimension is the same, so
just return the appropriate shape.

## Transform.__sub__ {doc}

        Returns a transform stack which goes all the way down self's transform
        stack, and then ascends back up other's stack. If it can, this is
        optimised::

            # normally
            A - B == a + b.inverted()

            # sometimes, when A contains the tree B there is no need to
            # descend all the way down to the base of A (via B), instead we
            # can just stop at B.

            (A + B) - (B)^-1 == A

            # similarly, when B contains tree A, we can avoid descending A at
            # all, basically:
            A - (A + B) == ((B + A) - A).inverted() or B^-1

        For clarity, the result of ``(A + B) - B + B == (A + B)``.

        

## Transform.__sub__#if:not isinstance(other, Transform) {lead}
we only know how to do this operation if other is a Transform.

## Transform.__sub__#if:other.has_inverse {lead}
if we have got this far, then there was no shortcut possible

## Transform.__array__ {doc}

        Array interface to get at this Transform's affine matrix.
        

## Transform.transform {doc}

        Performs the transformation on the given array of values.

        Accepts a numpy array of shape (N x :attr:`input_dims`) and
        returns a numpy array of shape (N x :attr:`output_dims`).

        Alternatively, accepts a numpy array of length :attr:`input_dims`
        and returns a numpy array of length :attr:`output_dims`.
        

## Transform.transform#assign:values~1 {lead}
Ensure that values is a 2d array (but remember whether
we started with a 1d or 2d array).

## Transform.transform#assign:res {lead}
Transform the values

## Transform.transform#if:ndim == 0 {lead}
Convert the result back to the shape of the input values.

## Transform.transform#if:ndim == 0/assert:not np.ma.is_masked(res) {trail}
just to be on the safe side

## Transform.transform_affine {doc}

        Performs only the affine part of this transformation on the
        given array of values.

        ``transform(values)`` is always equivalent to
        ``transform_affine(transform_non_affine(values))``.

        In non-affine transformations, this is generally a no-op.  In
        affine transformations, this is equivalent to
        ``transform(values)``.

        Accepts a numpy array of shape (N x :attr:`input_dims`) and
        returns a numpy array of shape (N x :attr:`output_dims`).

        Alternatively, accepts a numpy array of length :attr:`input_dims`
        and returns a numpy array of length :attr:`output_dims`.
        

## Transform.transform_non_affine {doc}

        Performs only the non-affine part of the transformation.

        ``transform(values)`` is always equivalent to
        ``transform_affine(transform_non_affine(values))``.

        In non-affine transformations, this is generally equivalent to
        ``transform(values)``.  In affine transformations, this is
        always a no-op.

        Accepts a numpy array of shape (N x :attr:`input_dims`) and
        returns a numpy array of shape (N x :attr:`output_dims`).

        Alternatively, accepts a numpy array of length :attr:`input_dims`
        and returns a numpy array of length :attr:`output_dims`.
        

## Transform.transform_bbox {doc}

        Transform the given bounding box.

        Note, for smarter transforms including caching (a common
        requirement for matplotlib figures), see :class:`TransformedBbox`.
        

## Transform.get_affine {doc}

        Get the affine part of this transform.
        

## Transform.get_matrix {doc}

        Get the Affine transformation array for the affine part
        of this transform.

        

## Transform.transform_point {doc}

        A convenience function that returns the transformed copy of a
        single point.

        The point is given as a sequence of length :attr:`input_dims`.
        The transformed point is returned as a sequence of length
        :attr:`output_dims`.
        

## Transform.transform_path {doc}

        Returns a transformed path.

        *path*: a :class:`~matplotlib.path.Path` instance.

        In some cases, this transform may insert curves into the path
        that began as line segments.
        

## Transform.transform_path_affine {doc}

        Returns a path, transformed only by the affine part of
        this transform.

        *path*: a :class:`~matplotlib.path.Path` instance.

        ``transform_path(path)`` is equivalent to
        ``transform_path_affine(transform_path_non_affine(values))``.
        

## Transform.transform_path_non_affine {doc}

        Returns a path, transformed only by the non-affine
        part of this transform.

        *path*: a :class:`~matplotlib.path.Path` instance.

        ``transform_path(path)`` is equivalent to
        ``transform_path_affine(transform_path_non_affine(values))``.
        

## Transform.transform_angles {doc}

        Transforms a set of angles anchored at specific locations.

        Parameters
        ----------
        angles : (N,) array-like
            The angles to transform.
        pts : (N, 2) array-like
            The points where the angles are anchored.
        radians : bool, default: False
            Whether *angles* are radians or degrees.
        pushoff : float
            For each point in *pts* and angle in *angles*, the transformed
            angle is computed by transforming a segment of length *pushoff*
            starting at that point and making that angle relative to the
            horizontal axis, and measuring the angle between the horizontal
            axis and the transformed segment.

        Returns
        -------
        transformed_angles : (N,) array
        

## Transform.transform_angles#if:self.input_dims != 2 or self.output_dims != 2 {lead}
Must be 2D

## Transform.transform_angles#if:not radians~1 {lead}
Convert to radians if desired

## Transform.transform_angles#assign:pts2 {lead}
Move a short distance away

## Transform.transform_angles#assign:tpts {lead}
Transform both sets of points

## Transform.transform_angles#assign:d {lead}
Calculate transformed angles

## Transform.transform_angles#if:not radians~2 {lead}
Convert back to degrees if desired

## Transform.inverted {doc}

        Return the corresponding inverse transformation.

        The return value of this method should be treated as
        temporary.  An update to *self* does not cause a corresponding
        update to its inverted copy.

        ``x === self.inverted().transform(self.transform(x))``
        

## TransformWrapper {doc}

    A helper class that holds a single child transform and acts
    equivalently to it.

    This is useful if a node of the transform tree must be replaced at
    run time with a transform of a different type.  This class allows
    that replacement to correctly trigger invalidation.

    Note that :class:`TransformWrapper` instances must have the same
    input and output dimensions during their entire lifetime, so the
    child transform may only be replaced with another child transform
    of the same dimensions.
    

## TransformWrapper.__init__ {doc}

        *child*: A class:`Transform` instance.  This child may later
        be replaced with :meth:`set`.
        

## TransformWrapper.frozen#return {lead}
docstring inherited

## TransformWrapper.get_matrix {post}
note we do not wrap other properties here since the transform's
child can be changed with WrappedTransform.set and so checking
is_affine and other such properties may be dangerous.

## TransformWrapper.set {doc}

        Replace the current child of this transform with another one.

        The new child must have the same number of input and output
        dimensions as the current child.
        

## AffineBase {doc}

    The base class of all affine transformations of any number of
    dimensions.
    

## AffineBase.__array__#return {lead}
optimises the access of the transform matrix vs the superclass

## AffineBase.transform#return {lead}
docstring inherited

## AffineBase.transform_affine#raise:NotImplementedError {lead}
docstring inherited

## AffineBase.transform_non_affine#return {lead}
docstring inherited

## AffineBase.transform_path#return {lead}
docstring inherited

## AffineBase.transform_path_affine#return {lead}
docstring inherited

## AffineBase.transform_path_non_affine#return {lead}
docstring inherited

## AffineBase.get_affine#return {lead}
docstring inherited

## Affine2DBase {doc}

    The base class of all 2D affine transformations.

    2D affine transformations are performed using a 3x3 numpy array::

        a c e
        b d f
        0 0 1

    This class provides the read-only interface.  For a mutable 2D
    affine transformation, use :class:`Affine2D`.

    Subclasses of this class will generally only need to override a
    constructor and :meth:`get_matrix` that generates a custom 3x3 matrix.
    

## Affine2DBase.frozen#return {lead}
docstring inherited

## Affine2DBase.to_values {doc}

        Return the values of the matrix as an ``(a, b, c, d, e, f)`` tuple.
        

## Affine2DBase.matrix_from_values {doc}

        (staticmethod) Create a new transformation matrix as a 3x3
        numpy array of the form::

          a c e
          b d f
          0 0 1
        

## Affine2DBase.transform_point#assign:mtx {lead}
docstring inherited

## Affine2DBase.transform_affine~2#if:not isinstance(points, (np.ma.MaskedArray, np.ndarray)) {lead}
docstring inherited
The major speed trap here is just converting to the
points to an array in the first place.  If we can use
more arrays upstream, that should help here.

## Affine2DBase.inverted#if:self._inverted is None or self._invalid {lead}
docstring inherited

## Affine2D {doc}

    A mutable 2D affine transformation.
    

## Affine2D.__init__ {doc}

        Initialize an Affine transform from a 3x3 numpy float array::

          a c e
          b d f
          0 0 1

        If *matrix* is None, initialize with the identity transform.
        

## Affine2D.__init__#if:matrix is None/assign:matrix {lead}
A bit faster than np.identity(3).

## Affine2D.from_values {doc}

        (staticmethod) Create a new Affine2D instance from the given
        values::

          a c e
          b d f
          0 0 1

        .
        

## Affine2D.get_matrix {doc}

        Get the underlying transformation matrix as a 3x3 numpy array::

          a c e
          b d f
          0 0 1

        .
        

## Affine2D.set_matrix {doc}

        Set the underlying transformation matrix from a 3x3 numpy array::

          a c e
          b d f
          0 0 1

        .
        

## Affine2D.set {doc}

        Set this transformation from the frozen copy of another
        :class:`Affine2DBase` object.
        

## Affine2D.identity {doc}

        (staticmethod) Return a new :class:`Affine2D` object that is
        the identity transform.

        Unless this transform will be mutated later on, consider using
        the faster :class:`IdentityTransform` class instead.
        

## Affine2D.clear {doc}

        Reset the underlying matrix to the identity transform.
        

## Affine2D.clear#assign:self._mtx {lead}
A bit faster than np.identity(3).

## Affine2D.rotate {doc}

        Add a rotation (in radians) to this transform in place.

        Returns *self*, so this method can easily be chained with more
        calls to :meth:`rotate`, :meth:`rotate_deg`, :meth:`translate`
        and :meth:`scale`.
        

## Affine2D.rotate_deg {doc}

        Add a rotation (in degrees) to this transform in place.

        Returns *self*, so this method can easily be chained with more
        calls to :meth:`rotate`, :meth:`rotate_deg`, :meth:`translate`
        and :meth:`scale`.
        

## Affine2D.rotate_around {doc}

        Add a rotation (in radians) around the point (x, y) in place.

        Returns *self*, so this method can easily be chained with more
        calls to :meth:`rotate`, :meth:`rotate_deg`, :meth:`translate`
        and :meth:`scale`.
        

## Affine2D.rotate_deg_around {doc}

        Add a rotation (in degrees) around the point (x, y) in place.

        Returns *self*, so this method can easily be chained with more
        calls to :meth:`rotate`, :meth:`rotate_deg`, :meth:`translate`
        and :meth:`scale`.
        

## Affine2D.rotate_deg_around#assign:x, y {lead}
Cast to float to avoid wraparound issues with uint8's

## Affine2D.translate {doc}

        Adds a translation in place.

        Returns *self*, so this method can easily be chained with more
        calls to :meth:`rotate`, :meth:`rotate_deg`, :meth:`translate`
        and :meth:`scale`.
        

## Affine2D.scale {doc}

        Adds a scale in place.

        If *sy* is None, the same scale is applied in both the *x*- and
        *y*-directions.

        Returns *self*, so this method can easily be chained with more
        calls to :meth:`rotate`, :meth:`rotate_deg`, :meth:`translate`
        and :meth:`scale`.
        

## Affine2D.skew {doc}

        Adds a skew in place.

        *xShear* and *yShear* are the shear angles along the *x*- and
        *y*-axes, respectively, in radians.

        Returns *self*, so this method can easily be chained with more
        calls to :meth:`rotate`, :meth:`rotate_deg`, :meth:`translate`
        and :meth:`scale`.
        

## Affine2D.skew_deg {doc}

        Adds a skew in place.

        *xShear* and *yShear* are the shear angles along the *x*- and
        *y*-axes, respectively, in degrees.

        Returns *self*, so this method can easily be chained with more
        calls to :meth:`rotate`, :meth:`rotate_deg`, :meth:`translate`
        and :meth:`scale`.
        

## IdentityTransform {doc}

    A special class that does one thing, the identity transform, in a
    fast way.
    

## IdentityTransform.frozen#return {lead}
docstring inherited

## IdentityTransform.get_matrix#return {lead}
docstring inherited

## IdentityTransform.transform#return {lead}
docstring inherited

## IdentityTransform.transform_affine#return {lead}
docstring inherited

## IdentityTransform.transform_non_affine#return {lead}
docstring inherited

## IdentityTransform.transform_path#return {lead}
docstring inherited

## IdentityTransform.transform_path_affine#return {lead}
docstring inherited

## IdentityTransform.transform_path_non_affine#return {lead}
docstring inherited

## IdentityTransform.get_affine#return {lead}
docstring inherited

## IdentityTransform.inverted#return {lead}
docstring inherited

## BlendedGenericTransform {doc}

    A "blended" transform uses one transform for the *x*-direction, and
    another transform for the *y*-direction.

    This "generic" version can handle any given child transform in the
    *x*- and *y*-directions.
    

## BlendedGenericTransform.__init__ {doc}

        Create a new "blended" transform using *x_transform* to
        transform the *x*-axis and *y_transform* to transform the
        *y*-axis.

        You will generally not call this constructor directly but use
        the :func:`blended_transform_factory` function instead, which
        can determine automatically which kind of blended transform to
        create.
        

## BlendedGenericTransform.__init__#param:self {post}
Here we ask: "Does it blend?"

## BlendedGenericTransform.__eq__#if:isinstance(other, (BlendedAffine2D, BlendedGenericTransform)) {lead}
Note, this is an exact copy of BlendedAffine2D.__eq__

## BlendedGenericTransform.contains_branch_seperately#return {lead}
Note, this is an exact copy of BlendedAffine2D.contains_branch_seperately

## BlendedGenericTransform.contains_branch#return {lead}
a blended transform cannot possibly contain a branch from two different transforms.

## BlendedGenericTransform.frozen#return {lead}
docstring inherited

## BlendedGenericTransform.transform_non_affine#if:self._x.is_affine and self._y.is_affine {lead}
docstring inherited

## BlendedGenericTransform.inverted#return {lead}
docstring inherited

## BlendedGenericTransform.get_affine#if:self._invalid or self._affine is None {lead}
docstring inherited

## BlendedGenericTransform.get_affine#if:self._invalid or self._affine is None/if:self._x == self._y/else/assign:mtx {lead}
This works because we already know the transforms are
separable, though normally one would want to set b and
c to zero.

## BlendedAffine2D {doc}

    A "blended" transform uses one transform for the *x*-direction, and
    another transform for the *y*-direction.

    This version is an optimization for the case where both child
    transforms are of type :class:`Affine2DBase`.
    

## BlendedAffine2D.__init__ {doc}

        Create a new "blended" transform using *x_transform* to
        transform the *x*-axis and *y_transform* to transform the
        *y*-axis.

        Both *x_transform* and *y_transform* must be 2D affine
        transforms.

        You will generally not call this constructor directly but use
        the :func:`blended_transform_factory` function instead, which
        can determine automatically which kind of blended transform to
        create.
        

## BlendedAffine2D.__eq__#if:isinstance(other, (BlendedAffine2D, BlendedGenericTransform)) {lead}
Note, this is an exact copy of BlendedGenericTransform.__eq__

## BlendedAffine2D.contains_branch_seperately#return {lead}
Note, this is an exact copy of BlendedTransform.contains_branch_seperately

## BlendedAffine2D.get_matrix#if:self._invalid {lead}
docstring inherited

## BlendedAffine2D.get_matrix#if:self._invalid/if:self._x == self._y/else/assign:self._mtx {lead}
This works because we already know the transforms are
separable, though normally one would want to set b and
c to zero.

## blended_transform_factory {doc}

    Create a new "blended" transform using *x_transform* to transform
    the *x*-axis and *y_transform* to transform the *y*-axis.

    A faster version of the blended transform is returned for the case
    where both child transforms are affine.
    

## CompositeGenericTransform {doc}

    A composite transform formed by applying transform *a* then
    transform *b*.

    This "generic" version can handle any two arbitrary
    transformations.
    

## CompositeGenericTransform.__init__ {doc}

        Create a new composite transform that is the result of
        applying transform *a* then transform *b*.

        You will generally not call this constructor directly but use
        the :func:`composite_transform_factory` function instead,
        which can automatically choose the best kind of composite
        transform instance to create.
        

## CompositeGenericTransform._invalid {lead}
docstring inherited

## CompositeGenericTransform._invalidate_internal#if:value == Transform.INVALID_AFFINE and not self._b.is_affine and (not self._a.is_affine or invalidating_node is self._a) {lead}
In some cases for a composite transform, an invalidating call to AFFINE_ONLY needs
to be extended to invalidate the NON_AFFINE part too. These cases are when the right
hand transform is non-affine and either:
(a) the left hand transform is non affine
(b) it is the left hand node which has triggered the invalidation

## CompositeGenericTransform.transform_affine#return {lead}
docstring inherited

## CompositeGenericTransform.transform_non_affine#if:self._a.is_affine and self._b.is_affine {lead}
docstring inherited

## CompositeGenericTransform.transform_path_non_affine#if:self._a.is_affine and self._b.is_affine {lead}
docstring inherited

## CompositeGenericTransform.get_affine#if:not self._b.is_affine {lead}
docstring inherited

## CompositeGenericTransform.inverted#return {lead}
docstring inherited

## CompositeAffine2D {doc}

    A composite transform formed by applying transform *a* then transform *b*.

    This version is an optimization that handles the case where both *a*
    and *b* are 2D affines.
    

## CompositeAffine2D.__init__ {doc}

        Create a new composite transform that is the result of
        applying transform *a* then transform *b*.

        Both *a* and *b* must be instances of :class:`Affine2DBase`.

        You will generally not call this constructor directly but use
        the :func:`composite_transform_factory` function instead,
        which can automatically choose the best kind of composite
        transform instance to create.
        

## CompositeAffine2D.get_matrix#if:self._invalid {lead}
docstring inherited

## composite_transform_factory {doc}

    Create a new composite transform that is the result of applying
    transform a then transform b.

    Shortcut versions of the blended transform are provided for the
    case where both child transforms are affine, or one or the other
    is the identity transform.

    Composite transforms may also be created using the '+' operator,
    e.g.::

      c = a + b
    

## composite_transform_factory#if:isinstance(a, IdentityTransform) {lead}
check to see if any of a or b are IdentityTransforms. We use
isinstance here to guarantee that the transforms will *always*
be IdentityTransforms. Since TransformWrappers are mutable,
use of equality here would be wrong.

## BboxTransform {doc}

    :class:`BboxTransform` linearly transforms points from one
    :class:`Bbox` to another :class:`Bbox`.
    

## BboxTransform.__init__ {doc}

        Create a new :class:`BboxTransform` that linearly transforms
        points from *boxin* to *boxout*.
        

## BboxTransform.get_matrix#if:self._invalid {lead}
docstring inherited

## BboxTransformTo {doc}

    :class:`BboxTransformTo` is a transformation that linearly
    transforms points from the unit bounding box to a given
    :class:`Bbox`.
    

## BboxTransformTo.__init__ {doc}

        Create a new :class:`BboxTransformTo` that linearly transforms
        points from the unit bounding box to *boxout*.
        

## BboxTransformTo.get_matrix#if:self._invalid {lead}
docstring inherited

## BboxTransformToMaxOnly {doc}

    :class:`BboxTransformTo` is a transformation that linearly
    transforms points from the unit bounding box to a given
    :class:`Bbox` with a fixed upper left of (0, 0).
    

## BboxTransformToMaxOnly.get_matrix#if:self._invalid {lead}
docstring inherited

## BboxTransformFrom {doc}

    :class:`BboxTransformFrom` linearly transforms points from a given
    :class:`Bbox` to the unit bounding box.
    

## BboxTransformFrom.get_matrix#if:self._invalid {lead}
docstring inherited

## ScaledTranslation {doc}

    A transformation that translates by *xt* and *yt*, after *xt* and *yt*
    have been transformed by *scale_trans*.
    

## ScaledTranslation.get_matrix#if:self._invalid {lead}
docstring inherited

## TransformedPath {doc}

    A :class:`TransformedPath` caches a non-affine transformed copy of
    the :class:`~matplotlib.path.Path`.  This cached copy is
    automatically updated when the non-affine part of the transform
    changes.

    .. note::

        Paths are considered immutable by this class. Any update to the
        path's vertices/codes will not trigger a transform recomputation.

    

## TransformedPath.__init__ {doc}

        Create a new :class:`TransformedPath` from the given
        :class:`~matplotlib.path.Path` and :class:`Transform`.
        

## TransformedPath._revalidate#if:(self._invalid & self.INVALID_NON_AFFINE == self.INVALID_NON_AFFINE) or self._transformed_path is None {lead}
only recompute if the invalidation includes the non_affine part of the transform

## TransformedPath.get_transformed_points_and_affine {doc}

        Return a copy of the child path, with the non-affine part of
        the transform already applied, along with the affine part of
        the path necessary to complete the transformation.  Unlike
        :meth:`get_transformed_path_and_affine`, no interpolation will
        be performed.
        

## TransformedPath.get_transformed_path_and_affine {doc}

        Return a copy of the child path, with the non-affine part of
        the transform already applied, along with the affine part of
        the path necessary to complete the transformation.
        

## TransformedPath.get_fully_transformed_path {doc}

        Return a fully-transformed copy of the child path.
        

## TransformedPatchPath {doc}

    A :class:`TransformedPatchPath` caches a non-affine transformed copy of
    the :class:`~matplotlib.path.Patch`. This cached copy is automatically
    updated when the non-affine part of the transform or the patch changes.
    

## TransformedPatchPath.__init__ {doc}

        Create a new :class:`TransformedPatchPath` from the given
        :class:`~matplotlib.path.Patch`.
        

## TransformedPatchPath._revalidate#if:self._transformed_path is None or self._path != patch_path or (self._invalid & self.INVALID_NON_AFFINE == self.INVALID_NON_AFFINE) {lead}
Only recompute if the invalidation includes the non_affine part of
the transform, or the Patch's Path has changed.

## nonsingular {doc}

    Modify the endpoints of a range as needed to avoid singularities.

    Parameters
    ----------
    vmin, vmax : float
        The initial endpoints.
    expander : float, optional, default: 0.001
        Fractional amount by which *vmin* and *vmax* are expanded if
        the original interval is too small, based on *tiny*.
    tiny : float, optional, default: 1e-15
        Threshold for the ratio of the interval to the maximum absolute
        value of its endpoints.  If the interval is smaller than
        this, it will be expanded.  This value should be around
        1e-15 or larger; otherwise the interval will be approaching
        the double precision resolution limit.
    increasing : bool, optional, default: True
        If True, swap *vmin*, *vmax* if *vmin* > *vmax*.

    Returns
    -------
    vmin, vmax : float
        Endpoints, expanded and/or swapped if necessary.
        If either input is inf or NaN, or if both inputs are 0 or very
        close to zero, it returns -*expander*, *expander*.
    

## interval_contains {doc}

    Check, inclusively, whether an interval includes a given value.

    Parameters
    ----------
    interval : sequence of scalar
        A 2-length sequence, endpoints that define the interval.
    val : scalar
        Value to check is within interval.

    Returns
    -------
    bool
        Returns *True* if given *val* is within the *interval*.
    

## _interval_contains_close {doc}

    Check, inclusively, whether an interval includes a given value, with the
    interval expanded by a small tolerance to admit floating point errors.

    Parameters
    ----------
    interval : sequence of scalar
        A 2-length sequence, endpoints that define the interval.
    val : scalar
        Value to check is within interval.
    rtol : scalar
        Tolerance slippage allowed outside of this interval.  Default
        1e-10 * (b - a).

    Returns
    -------
    bool
        Returns *True* if given *val* is within the *interval* (with tolerance)
    

## interval_contains_open {doc}

    Check, excluding endpoints, whether an interval includes a given value.

    Parameters
    ----------
    interval : sequence of scalar
        A 2-length sequence, endpoints that define the interval.
    val : scalar
        Value to check is within interval.

    Returns
    -------
    bool
        Returns true if given val is within the interval.
    

## offset_copy {doc}

    Return a new transform with an added offset.

    Parameters
    ----------
    trans : :class:`Transform` instance
        Any transform, to which offset will be applied.
    fig : :class:`~matplotlib.figure.Figure`, optional, default: None
        Current figure. It can be None if *units* are 'dots'.
    x, y : float, optional, default: 0.0
        Specifies the offset to apply.
    units : {'inches', 'points', 'dots'}, optional
        Units of the offset.

    Returns
    -------
    trans : :class:`Transform` instance
        Transform with applied offset.
    
