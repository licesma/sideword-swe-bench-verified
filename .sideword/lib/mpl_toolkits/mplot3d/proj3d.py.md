---
style: numpy
---

## <module> {doc}

Various transforms used for by the 3D code


## _line2d_seg_dist {doc}

    Return the distance(s) from point(s) *p* to segment(s) (*s0*, *s1*).

    Parameters
    ----------
    p : (ndim,) or (N, ndim) array-like
        The points from which the distances are computed.
    s0, s1 : (ndim,) or (N, ndim) array-like
        The xy(z...) coordinates of the segment endpoints.
    

## _line2d_seg_dist#assign:s01 {trail}
shape (ndim,) or (N, ndim)

## _line2d_seg_dist#assign:s0p {trail}
shape (ndim,) or (N, ndim)

## _line2d_seg_dist#assign:l2~1 {trail}
squared segment length

## _line2d_seg_dist#assign:l2~2 {lead}
Avoid div. by zero for degenerate segments (for them, s01 = (0, 0, ...)
so the value of l2 doesn't matter; this just replaces 0/0 by 0/1).

## _line2d_seg_dist#assign:p1 {lead}
Project onto segment, without going past segment ends.

## world_transformation {doc}

    Produce a matrix that scales homogeneous coords in the specified ranges
    to [0, 1], or [0, pb_aspect[i]] if the plotbox aspect ratio is specified.
    

## rotation_about_vector {doc}

    Produce a rotation matrix for an angle in radians about a vector.
    

## _rotation_about_vector {doc}

    Produce a rotation matrix for an angle in radians about a vector.
    

## _rotation_about_vector#assign:t {trail}
more numerically stable than t = 1-c

## _view_axes {doc}

    Get the unit viewing axes in data coordinates.

    Parameters
    ----------
    E : 3-element numpy array
        The coordinates of the eye/camera.
    R : 3-element numpy array
        The coordinates of the center of the view box.
    V : 3-element numpy array
        Unit vector in the direction of the vertical axis.
    roll : float
        The roll angle in radians.

    Returns
    -------
    u : 3-element numpy array
        Unit vector pointing towards the right of the screen.
    v : 3-element numpy array
        Unit vector pointing towards the top of the screen.
    w : 3-element numpy array
        Unit vector pointing out of the screen.
    

## _view_axes#assign:v/arg:w {trail}
Will be a unit vector

## _view_axes#if:roll != 0 {lead}
Save some computation for the default roll=0

## _view_axes#if:roll != 0/assign:Rroll {lead}
A positive rotation of the camera is a negative rotation of the world

## _view_transformation_uvw {doc}

    Return the view transformation matrix.

    Parameters
    ----------
    u : 3-element numpy array
        Unit vector pointing towards the right of the screen.
    v : 3-element numpy array
        Unit vector pointing towards the top of the screen.
    w : 3-element numpy array
        Unit vector pointing out of the screen.
    E : 3-element numpy array
        The coordinates of the eye/camera.
    

## view_transformation {doc}

    Return the view transformation matrix.

    Parameters
    ----------
    E : 3-element numpy array
        The coordinates of the eye/camera.
    R : 3-element numpy array
        The coordinates of the center of the view box.
    V : 3-element numpy array
        Unit vector in the direction of the vertical axis.
    roll : float
        The roll angle in radians.
    

## _persp_transformation#assign:a {trail}
aspect ratio

## _ortho_transformation#assign:a {lead}
note: w component in the resulting vector will be (zback-zfront), not 1

## _proj_transform_vec#assign:txs, tys, tzs {lead}
clip here..

## _proj_transform_vec_clip#assign:txs, tys, tzs {lead}
clip here.

## inv_transform {doc}

    Transform the points by the inverse of the projection matrix *M*.
    

## proj_transform {doc}

    Transform the points by the projection matrix *M*.
    

## proj_transform_clip {doc}

    Transform the points by the projection matrix
    and return the clipping result
    returns txs, tys, tzs, tis
    
