---
style: numpy
---

## <module> {doc}

Mesh refinement for triangular grids.


## TriRefiner {doc}

    Abstract base class for classes implementing mesh refinement.

    A TriRefiner encapsulates a Triangulation object and provides tools for
    mesh refinement and interpolation.

    Derived classes must implements:

        - ``refine_triangulation(return_tri_index=False, **kwargs)`` , where
          the optional keyword arguments *kwargs* are defined in each
          TriRefiner concrete implementation, and which returns:

              - a refined triangulation
              - optionally (depending on *return_tri_index*), for each
                point of the refined triangulation: the index of
                the initial triangulation triangle to which it belongs.

        - ``refine_field(z, triinterpolator=None, **kwargs)`` , where:

              - *z* array of field values (to refine) defined at the base
                triangulation nodes
              - *triinterpolator* is a
                :class:`~matplotlib.tri.TriInterpolator` (optional)
              - the other optional keyword arguments *kwargs* are defined in
                each TriRefiner concrete implementation

          and which returns (as a tuple) a refined triangular mesh and the
          interpolated values of the field at the refined triangulation nodes.

    

## UniformTriRefiner {doc}

    Uniform mesh refinement by recursive subdivisions.

    Parameters
    ----------
    triangulation : :class:`~matplotlib.tri.Triangulation`
                     The encapsulated triangulation (to be refined)
    

## UniformTriRefiner.__init__ {lead}
   See Also
   --------
   :class:`~matplotlib.tri.CubicTriInterpolator` and
   :class:`~matplotlib.tri.TriAnalyzer`.
   """

## UniformTriRefiner.refine_triangulation {doc}

        Computes an uniformly refined triangulation *refi_triangulation* of
        the encapsulated :attr:`triangulation`.

        This function refines the encapsulated triangulation by splitting each
        father triangle into 4 child sub-triangles built on the edges midside
        nodes, recursively (level of recursion *subdiv*).
        In the end, each triangle is hence divided into ``4**subdiv``
        child triangles.
        The default value for *subdiv* is 3 resulting in 64 refined
        subtriangles for each triangle of the initial triangulation.

        Parameters
        ----------
        return_tri_index : boolean, optional
            Boolean indicating whether an index table indicating the father
            triangle index of each point will be returned. Default value
            False.
        subdiv : integer, optional
            Recursion level for the subdivision. Defaults value 3.
            Each triangle will be divided into ``4**subdiv`` child triangles.

        Returns
        -------
        refi_triangulation : :class:`~matplotlib.tri.Triangulation`
            The returned refined triangulation
        found_index : array-like of integers
            Index of the initial triangulation containing triangle, for each
            point of *refi_triangulation*.
            Returned only if *return_tri_index* is set to True.

        

## UniformTriRefiner.refine_triangulation#assign:ancestors {lead}
Computes the triangulation ancestors numbers in the reference
triangulation.

## UniformTriRefiner.refine_triangulation#if:return_tri_index {lead}
Now we compute found_index table if needed

## UniformTriRefiner.refine_triangulation#if:return_tri_index/assign:found_index {lead}
We have to initialize found_index with -1 because some nodes
may very well belong to no triangle at all, e.g., in case of
Delaunay Triangulation with DuplicatePointWarning.

## UniformTriRefiner.refine_triangulation#if:return_tri_index/if:tri_mask is None/else/assign:ancestor_mask {lead}
There is a subtlety here: we want to avoid whenever possible
that refined points container is a masked triangle (which
would result in artifacts in plots).
So we impose the numbering from masked ancestors first,
then overwrite it with unmasked ancestor numbers.

## UniformTriRefiner.refine_field {doc}

        Refines a field defined on the encapsulated triangulation.

        Returns *refi_tri* (refined triangulation), *refi_z* (interpolated
        values of the field at the node of the refined triangulation).

        Parameters
        ----------
        z : 1d-array-like of length ``n_points``
            Values of the field to refine, defined at the nodes of the
            encapsulated triangulation. (``n_points`` is the number of points
            in the initial triangulation)
        triinterpolator : :class:`~matplotlib.tri.TriInterpolator`, optional
            Interpolator used for field interpolation. If not specified,
            a :class:`~matplotlib.tri.CubicTriInterpolator` will
            be used.
        subdiv : integer, optional
            Recursion level for the subdivision. Defaults to 3.
            Each triangle will be divided into ``4**subdiv`` child triangles.

        Returns
        -------
        refi_tri : :class:`~matplotlib.tri.Triangulation` object
                     The returned refined triangulation
        refi_z : 1d array of length: *refi_tri* node count.
                   The returned interpolated field (at *refi_tri* nodes)
        

## UniformTriRefiner._refine_triangulation_once {doc}

        This function refines a matplotlib.tri *triangulation* by splitting
        each triangle into 4 child-masked_triangles built on the edges midside
        nodes.
        The masked triangles, if present, are also split but their children
        returned masked.

        If *ancestors* is not provided, returns only a new triangulation:
        child_triangulation.

        If the array-like key table *ancestor* is given, it shall be of shape
        (ntri,) where ntri is the number of *triangulation* masked_triangles.
        In this case, the function returns
        (child_triangulation, child_ancestors)
        child_ancestors is defined so that the 4 child masked_triangles share
        the same index as their father: child_ancestors.shape = (4 * ntri,).

        

## UniformTriRefiner._refine_triangulation_once#assign:neighbors {lead}
   According to tri.triangulation doc:
        neighbors[i,j] is the triangle that is the neighbor
        to the edge from point index masked_triangles[i,j] to point
        index masked_triangles[i,(j+1)%3].

## UniformTriRefiner._refine_triangulation_once#assign:borders {lead}
Initiating tables refi_x and refi_y of the refined triangulation
points
hint: each apex is shared by 2 masked_triangles except the borders.

## UniformTriRefiner._refine_triangulation_once#assign:refi_x[:npts] {lead}
First part of refi_x, refi_y is just the initial points

## UniformTriRefiner._refine_triangulation_once#assign:edge_elems {lead}
Second part contains the edge midside nodes.
Each edge belongs to 1 triangle (if border edge) or is shared by 2
masked_triangles (interior edge).
We first build 2 * ntri arrays of edge starting nodes (edge_elems,
edge_apexes); we then extract only the masters to avoid overlaps.
The so-called 'master' is the triangle with biggest index
The 'slave' is the triangle with lower index
(can be -1 if border edge)
For slave and master we will identify the apex pointing to the edge
start

## UniformTriRefiner._refine_triangulation_once#assign:masters {lead}
Identifying the "masters" and adding to refi_x, refi_y vec

## UniformTriRefiner._refine_triangulation_once#assign:new_pt_corner {lead}
Building the new masked_triangles; each old masked_triangles hosts
4 new masked_triangles
there are 6 pts to identify per 'old' triangle, 3 new_pt_corner and
3 new_pt_midside

## UniformTriRefiner._refine_triangulation_once#assign:new_pt_midside {lead}
What is the index in refi_x, refi_y of point at middle of apex iapex
 of elem ielem ?
If ielem is the apex master: simple count, given the way refi_x was
 built.
If ielem is the apex slave: yet we do not know; but we will soon
using the neighbors table.

## UniformTriRefiner._refine_triangulation_once#assign:mask_slaves {lead}
Now dealing with slave elems.
for each slave element we identify the master and then the inode
once slave_masters is identified, slave_masters_apex is such that:
neighbors[slaves_masters, slave_masters_apex] == slaves

## UniformTriRefiner._refine_triangulation_once#assign:child_triangles {lead}
Builds the 4 child masked_triangles

## UniformTriRefiner._refine_triangulation_once#if:triangulation.mask is not None {lead}
Builds the child mask
