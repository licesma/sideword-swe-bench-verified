---
style: plain
---

## <module> {doc}

Various transforms used for by the 3D code


## line2d {doc}

    Return 2D equation of line in the form ax+by+c = 0
    

## line2d#assign:x0, y0 {lead}
x + x1  = 0

## line2d#if:x0 == x1 {lead}


## line2d_dist {doc}

    Distance from line to point
    line is a tuple of coefficients a, b, c
    

## _line2d_seg_dist {doc}
distance(s) from line defined by p1 - p2 to point(s) p0

    p0[0] = x(s)
    p0[1] = y(s)

    intersection point p = p1 + u*(p2-p1)
    and intersection point lies within segment if u is between 0 and 1
    

## line2d_seg_dist {doc}
distance(s) from line defined by p1 - p2 to point(s) p0

    p0[0] = x(s)
    p0[1] = y(s)

    intersection point p = p1 + u*(p2-p1)
    and intersection point lies within segment if u is between 0 and 1
    

## mod {doc}
3d vector length

## view_transformation#assign:n~1 {post~1}
\# new

## view_transformation#assign:n~1 {post~2}
   n /= np.linalg.norm(n)
   u = np.cross(V,n)
   u /= np.linalg.norm(u)
   v = np.cross(n,u)
   Mr = np.diag([1.]*4)
   Mt = np.diag([1.]*4)
   Mr[:3,:3] = u,v,n
   Mt[:3,-1] = -E

## view_transformation#assign:n~1 {post~3}
\# end new

## view_transformation#assign:n~2 {lead}
\# old

## view_transformation#assign:Mt {lead}


## view_transformation#assign:Mt {post}
\# end old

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
    returns txs,tys,tzs,tis
    
