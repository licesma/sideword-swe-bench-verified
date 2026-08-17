---
style: plain
---

## CoordinateSym.__new__#assign:assumptions {lead}
We can't use the cached Symbol.__new__ because this class depends on
frame and index, which are not passed to Symbol.__xnew__.

## CoordinateSym.__eq__#if:isinstance(other, CoordinateSym) {lead}
Check if the other object is a CoordinateSym of the same frame and
same index

## ReferenceFrame {doc}
A reference frame in classical mechanics.

    ReferenceFrame is a class used to represent a reference frame in classical
    mechanics. It has a standard basis of three unit vectors in the frame's
    x, y, and z directions.

    It also can have a rotation relative to a parent frame; this rotation is
    defined by a direction cosine matrix relating this frame's basis vectors to
    the parent frame's basis vectors.  It can also have an angular velocity
    vector, defined in another frame.

    

## ReferenceFrame.__init__#if:indices is not None {lead}
The if statements below are for custom printing of basis-vectors for
each frame.
First case, when custom indices are supplied

## ReferenceFrame.__init__#if:indices is not None/else {lead}
Second case, when no custom indices are supplied

## ReferenceFrame.__init__#if:latexs is not None {lead}
Different step, for custom latex basis vectors

## ReferenceFrame._dcm_dict {lead}
The _dcm_dict dictionary will only store the dcms of adjacent
parent-child relationships. The _dcm_cache dictionary will store
calculated dcm along with all content of _dcm_dict for faster
retrieval of dcms.

## ReferenceFrame.__init__#if:variables is not None {lead}
Associate coordinate symbols wrt this frame

## ReferenceFrame.__getitem__ {doc}

        Returns basis vector for the provided index, if the index is a string.

        If the index is a number, returns the coordinate variable correspon-
        -ding to that index.
        

## ReferenceFrame.__str__ {doc}
Returns the name of the frame. 

## ReferenceFrame._dict_list#while:possible_connecting_paths != oldlist/assign:oldlist {trail}
make a copy

## ReferenceFrame._dict_list#if:len(possible_connecting_paths) != 0/return {trail}
selects the shortest path

## ReferenceFrame._w_diff_dcm {doc}
Angular velocity from time differentiating the DCM. 

## ReferenceFrame.dcm#if:otherframe in self._dcm_cache {lead}
Check if the dcm wrt that frame has already been calculated

## ReferenceFrame.dcm#assign:self._dcm_cache[otherframe] {lead}
After calculation, store the dcm in dcm cache for faster future
retrieval

## ReferenceFrame._dcm#assign:frames {lead}
If parent.oreint(self) is already defined,then
update the _dcm_dict of parent while over write
all content of self._dcm_dict and self._dcm_cache
with new dcm relation.
Else update _dcm_cache and _dcm_dict of both
self and parent.

## ReferenceFrame._dcm#if:parent in frames/for:frame in dcm_dict_del {lead}
Reset the _dcm_cache of this frame, and remove it from the
_dcm_caches of the frames it is linked to. Also remove it from
the _dcm_dict of its parent

## ReferenceFrame._dcm#if:parent in frames/assign:self._dcm_dict {lead}
Reset the _dcm_dict

## ReferenceFrame._dcm#if:parent in frames/assign:self._dcm_cache {lead}
Reset the _dcm_cache

## ReferenceFrame._dcm#if:parent in frames/else/assign:visited {lead}
Check for loops and raise warning accordingly.

## ReferenceFrame._dcm#if:parent in frames/else/assign:cont {trail}
Flag to control queue loop.

## ReferenceFrame._dcm#call:self._dcm_dict.update {lead}
Add the dcm relationship to _dcm_dict

## ReferenceFrame._dcm#call:self._dcm_cache.update {lead}
Update the dcm cache

## ReferenceFrame.orient_explicit#if:not isinstance(dcm, MatrixBase) {lead}
amounts must be a Matrix type object
(e.g. sympy.matrices.dense.MutableDenseMatrix).

## ReferenceFrame._rot {doc}
DCM for simple axis 1,2,or 3 rotations.

## ReferenceFrame.orient_body_fixed#assign:rot_order {lead}
make sure XYZ => 123

## ReferenceFrame.orient_body_fixed#try/assign:wvec~2 {lead}
NOTE : SymPy 1.7 removed the call to simplify() that occured
inside the solve() function, so this restores the pre-1.7
behavior. See:
https://github.com/sympy/sympy/issues/23140
and
https://github.com/sympy/sympy/issues/23130

## ReferenceFrame.orient_space_fixed#assign:rot_order {lead}
make sure XYZ => 123

## ReferenceFrame.orient {doc}
Sets the orientation of this reference frame relative to another
        (parent) reference frame.

        .. note:: It is now recommended to use the ``.orient_axis,
           .orient_body_fixed, .orient_space_fixed, .orient_quaternion``
           methods for the different rotation types.

        Parameters
        ==========

        parent : ReferenceFrame
            Reference frame that this reference frame will be rotated relative
            to.
        rot_type : str
            The method used to generate the direction cosine matrix. Supported
            methods are:

            - ``'Axis'``: simple rotations about a single common axis
            - ``'DCM'``: for setting the direction cosine matrix directly
            - ``'Body'``: three successive rotations about new intermediate
              axes, also called "Euler and Tait-Bryan angles"
            - ``'Space'``: three successive rotations about the parent
              frames' unit vectors
            - ``'Quaternion'``: rotations defined by four parameters which
              result in a singularity free direction cosine matrix

        amounts :
            Expressions defining the rotation angles or direction cosine
            matrix. These must match the ``rot_type``. See examples below for
            details. The input types are:

            - ``'Axis'``: 2-tuple (expr/sym/func, Vector)
            - ``'DCM'``: Matrix, shape(3,3)
            - ``'Body'``: 3-tuple of expressions, symbols, or functions
            - ``'Space'``: 3-tuple of expressions, symbols, or functions
            - ``'Quaternion'``: 4-tuple of expressions, symbols, or
              functions

        rot_order : str or int, optional
            If applicable, the order of the successive of rotations. The string
            ``'123'`` and integer ``123`` are equivalent, for example. Required
            for ``'Body'`` and ``'Space'``.

        Warns
        ======

        UserWarning
            If the orientation creates a kinematic loop.

        

## ReferenceFrame.x {doc}
The basis Vector for the ReferenceFrame, in the x direction. 

## ReferenceFrame.y {doc}
The basis Vector for the ReferenceFrame, in the y direction. 

## ReferenceFrame.z {doc}
The basis Vector for the ReferenceFrame, in the z direction. 
