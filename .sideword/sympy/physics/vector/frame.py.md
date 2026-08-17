---
style: plain
---

## CoordinateSym.__new__#assign:assumptions {lead}
We can't use the cached Symbol.__new__ because this class depends on
frame and index, which are not passed to Symbol.__xnew__.

## CoordinateSym.__eq__#if:isinstance(other, CoordinateSym) {lead}
Check if the other object is a CoordinateSym of the same frame
and same index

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
The _dcm_dict dictionary will only store the dcms of parent-child
relationships. The _dcm_cache dictionary will work as the dcm
cache.

## ReferenceFrame.__init__#if:variables is not None {lead}
Associate coordinate symbols wrt this frame

## ReferenceFrame.__getitem__ {doc}

        Returns basis vector for the provided index, if the index is a string.

        If the index is a number, returns the coordinate variable correspon-
        -ding to that index.
        

## ReferenceFrame.__str__ {doc}
Returns the name of the frame. 

## ReferenceFrame._dict_list {doc}
Creates a list from self to other using _dcm_dict. 

## ReferenceFrame._w_diff_dcm {doc}
Angular velocity from time differentiating the DCM. 

## ReferenceFrame._w_diff_dcm#assign:angvelmat {lead}
angvelmat = diffed * dcm2diff.T
This one seems to produce the correct result when I checked using Autolev.

## ReferenceFrame.dcm#if:otherframe in self._dcm_cache {lead}
Check if the dcm wrt that frame has already been calculated

## ReferenceFrame.dcm#assign:self._dcm_cache[otherframe] {lead}
After calculation, store the dcm in dcm cache for faster
future retrieval

## ReferenceFrame.orient#if:rot_type == 'DCM' {lead}
Allow passing a rotation matrix manually.

## ReferenceFrame.orient#if:rot_type == 'DCM'/if:not isinstance(amounts, MatrixBase) {lead}
When rot_type == 'DCM', then amounts must be a Matrix type object
(e.g. sympy.matrices.dense.MutableDenseMatrix).

## ReferenceFrame.orient._rot {doc}
DCM for simple axis 1,2,or 3 rotations. 

## ReferenceFrame.orient#assign:rot_order {lead}
make sure XYZ => 123 and rot_type is in upper case

## ReferenceFrame.orient#assign:frames {lead}
Reset the _dcm_cache of this frame, and remove it from the _dcm_caches
of the frames it is linked to. Also remove it from the _dcm_dict of
its parent

## ReferenceFrame.orient#assign:self._dcm_dict {lead}
Add the dcm relationship to _dcm_dict

## ReferenceFrame.orient#assign:self._dcm_cache {lead}
Also update the dcm cache after resetting it

## ReferenceFrame.x {doc}
The basis Vector for the ReferenceFrame, in the x direction. 

## ReferenceFrame.y {doc}
The basis Vector for the ReferenceFrame, in the y direction. 

## ReferenceFrame.z {doc}
The basis Vector for the ReferenceFrame, in the z direction. 
