---
style: plain
---

## <module> {doc}

Various transforms used for by the 3D code


## _line2d_seg_dist {doc}

    Return the distance(s) from line defined by p1 - p2 to point(s) p0.

    p0[0] = x(s)
    p0[1] = y(s)

    intersection point p = p1 + u*(p2-p1)
    and intersection point lies within segment if u is between 0 and 1.

    If p1 and p2 are identical, the distance between them and p0 is returned.
    

## world_transformation {doc}

    Produce a matrix that scales homogeneous coords in the specified ranges
    to [0, 1], or [0, pb_aspect[i]] if the plotbox aspect ratio is specified.
    

## rotation_about_vector {doc}

    Produce a rotation matrix for an angle in radians about a vector.
    

## rotation_about_vector#assign:t {trail}
more numerically stable than t = 1-c

## view_transformation#assign:v/arg:n {trail}
Will be a unit vector

## view_transformation#if:roll != 0 {lead}
Save some computation for the default roll=0

## view_transformation#if:roll != 0/assign:Rroll {lead}
A positive rotation of the camera is a negative rotation of the world

## persp_transformation#assign:a {trail}
aspect ratio

## ortho_transformation#assign:a {lead}
note: w component in the resulting vector will be (zback-zfront), not 1

## _proj_transform_vec#assign:txs, tys, tzs {lead}
clip here..

## _proj_transform_vec_clip#assign:txs, tys, tzs {lead}
clip here.

## proj_transform {doc}

    Transform the points by the projection matrix
    

## proj_transform_clip {doc}

    Transform the points by the projection matrix
    and return the clipping result
    returns txs, tys, tzs, tis
    
