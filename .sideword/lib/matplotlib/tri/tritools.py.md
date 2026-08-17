---
style: numpy
---

## <module> {doc}

Tools for triangular grids.


## TriAnalyzer {doc}

    Define basic tools for triangular mesh analysis and improvement.

    A TriAnalyzer encapsulates a :class:`~matplotlib.tri.Triangulation`
    object and provides basic tools for mesh analysis and mesh improvement.

    Parameters
    ----------
    triangulation : :class:`~matplotlib.tri.Triangulation` object
        The encapsulated triangulation to analyze.

    Attributes
    ----------
    `scale_factors`

    

## TriAnalyzer.scale_factors {doc}

        Factors to rescale the triangulation into a unit square.

        Returns *k*, tuple of 2 scale factors.

        Returns
        -------
        k : tuple of 2 floats (kx, ky)
            Tuple of floats that would rescale the triangulation :
            ``[triangulation.x * kx, triangulation.y * ky]``
            fits exactly inside a unit square.

        

## TriAnalyzer.circle_ratios {doc}

        Returns a measure of the triangulation triangles flatness.

        The ratio of the incircle radius over the circumcircle radius is a
        widely used indicator of a triangle flatness.
        It is always ``<= 0.5`` and ``== 0.5`` only for equilateral
        triangles. Circle ratios below 0.01 denote very flat triangles.

        To avoid unduly low values due to a difference of scale between the 2
        axis, the triangular mesh can first be rescaled to fit inside a unit
        square with :attr:`scale_factors` (Only if *rescale* is True, which is
        its default value).

        Parameters
        ----------
        rescale : boolean, optional
            If True, a rescaling will be internally performed (based on
            :attr:`scale_factors`, so that the (unmasked) triangles fit
            exactly inside a unit square mesh. Default is True.

        Returns
        -------
        circle_ratios : masked array
            Ratio of the incircle radius over the
            circumcircle radius, for each 'rescaled' triangle of the
            encapsulated triangulation.
            Values corresponding to masked triangles are masked out.

        

## TriAnalyzer.circle_ratios#if:rescale {lead}
Coords rescaling

## TriAnalyzer.circle_ratios#assign:a~1 {lead}
Computes the 3 side lengths

## TriAnalyzer.circle_ratios#assign:s {lead}
circumcircle and incircle radii

## TriAnalyzer.circle_ratios#assign:bool_flat {lead}
We have to deal with flat triangles with infinite circum_radius

## TriAnalyzer.circle_ratios#if:np.any(bool_flat)/assign:ntri {lead}
Pathologic flow

## TriAnalyzer.circle_ratios#if:np.any(bool_flat)/else/assign:circum_radius {lead}
Normal optimized flow

## TriAnalyzer.get_flat_tri_mask {doc}

        Eliminates excessively flat border triangles from the triangulation.

        Returns a mask *new_mask* which allows to clean the encapsulated
        triangulation from its border-located flat triangles
        (according to their :meth:`circle_ratios`).
        This mask is meant to be subsequently applied to the triangulation
        using :func:`matplotlib.tri.Triangulation.set_mask`.
        *new_mask* is an extension of the initial triangulation mask
        in the sense that an initially masked triangle will remain masked.

        The *new_mask* array is computed recursively; at each step flat
        triangles are removed only if they share a side with the current mesh
        border. Thus no new holes in the triangulated domain will be created.

        Parameters
        ----------
        min_circle_ratio : float, optional
            Border triangles with incircle/circumcircle radii ratio r/R will
            be removed if r/R < *min_circle_ratio*. Default value: 0.01
        rescale : boolean, optional
            If True, a rescaling will first be internally performed (based on
            :attr:`scale_factors` ), so that the (unmasked) triangles fit
            exactly inside a unit square mesh. This rescaling accounts for the
            difference of scale which might exist between the 2 axis. Default
            (and recommended) value is True.

        Returns
        -------
        new_mask : array-like of booleans
            Mask to apply to encapsulated triangulation.
            All the initially masked triangles remain masked in the
            *new_mask*.

        Notes
        -----
        The rationale behind this function is that a Delaunay
        triangulation - of an unstructured set of points - sometimes contains
        almost flat triangles at its border, leading to artifacts in plots
        (especially for high-resolution contouring).
        Masked with computed *new_mask*, the encapsulated
        triangulation would contain no more unmasked border triangles
        with a circle ratio below *min_circle_ratio*, thus improving the
        mesh quality for subsequent plots or interpolation.
        

## TriAnalyzer.get_flat_tri_mask#assign:ntri {lead}
Recursively computes the mask_current_borders, true if a triangle is
at the border of the mesh OR touching the border through a chain of
invalid aspect ratio masked_triangles.

## TriAnalyzer.get_flat_tri_mask#while:nadd != 0/assign:wavefront {lead}
The active wavefront is the triangles from the border (unmasked
but with a least 1 neighbor equal to -1

## TriAnalyzer.get_flat_tri_mask#while:nadd != 0/assign:added_mask {lead}
The element from the active wavefront will be masked if their
circle ratio is bad.

## TriAnalyzer.get_flat_tri_mask#while:nadd != 0/assign:valid_neighbors[added_mask, :] {lead}
now we have to update the tables valid_neighbors

## TriAnalyzer._get_compressed_triangulation {doc}

        Compress (if masked) the encapsulated triangulation.

        Returns minimal-length triangles array (*compressed_triangles*) and
        coordinates arrays (*compressed_x*, *compressed_y*) that can still
        describe the unmasked triangles of the encapsulated triangulation.

        Parameters
        ----------
        return_tri_renum : boolean, optional
            Indicates whether a renumbering table to translate the triangle
            numbers from the encapsulated triangulation numbering into the
            new (compressed) renumbering will be returned.
        return_node_renum : boolean, optional
            Indicates whether a renumbering table to translate the nodes
            numbers from the encapsulated triangulation numbering into the
            new (compressed) renumbering will be returned.

        Returns
        -------
        compressed_triangles : array-like
            the returned compressed triangulation triangles
        compressed_x : array-like
            the returned compressed triangulation 1st coordinate
        compressed_y : array-like
            the returned compressed triangulation 2nd coordinate
        tri_renum : array-like of integers
            renumbering table to translate the triangle numbers from the
            encapsulated triangulation into the new (compressed) renumbering.
            -1 for masked triangles (deleted from *compressed_triangles*).
            Returned only if *return_tri_renum* is True.
        node_renum : array-like of integers
            renumbering table to translate the point numbers from the
            encapsulated triangulation into the new (compressed) renumbering.
            -1 for unused points (i.e. those deleted from *compressed_x* and
            *compressed_y*). Returned only if *return_node_renum* is True.

        

## TriAnalyzer._get_compressed_triangulation#assign:tri_mask {lead}
Valid triangles and renumbering

## TriAnalyzer._get_compressed_triangulation#assign:node_mask {lead}
Valid nodes and renumbering

## TriAnalyzer._get_compressed_triangulation#assign:compressed_triangles~2 {lead}
Now renumbering the valid triangles nodes

## TriAnalyzer._get_compressed_triangulation#if:not return_tri_renum {lead}
4 cases possible for return

## TriAnalyzer._total_to_compress_renum {doc}

        Parameters
        ----------
        mask : 1d boolean array or None
            mask
        n : integer
            length of the mask. Useful only id mask can be None

        Returns
        -------
        renum : integer array
            array so that (`valid_array` being a compressed array
            based on a `masked_array` with mask *mask*) :

                  - For all i such as mask[i] = False:
                    valid_array[renum[i]] = masked_array[i]
                  - For all i such as mask[i] = True:
                    renum[i] = -1 (invalid value)

        

## TriAnalyzer._total_to_compress_renum#if:mask is not None/assign:renum/arg:n {trail}
Default num is -1
