---
style: plain
---

## <module> {doc}

Module to implement integration of uni/bivariate polynomials over
2D Polytopes and uni/bi/trivariate polynomials over 3D Polytopes.

Uses evaluation techniques as described in Chin et al. (2015) [1].


References
===========

.. [1] Chin, Eric B., Jean B. Lasserre, and N. Sukumar. "Numerical integration
of homogeneous functions on convex and nonconvex polygons and polyhedra."
Computational Mechanics 56.6 (2015): 967-981

PDF link : http://dilbert.engr.ucdavis.edu/~suku/quadrature/cls-integration.pdf


## polytope_integrate#if:isinstance(poly, Polygon)/assign:hp_params {lead}
For Vertex Representation(2D case)

## polytope_integrate#if:isinstance(poly, Polygon)/elif:len(poly[0]) == 2/assign:plen {lead}
For Hyperplane Representation(2D case)

## polytope_integrate#if:isinstance(poly, Polygon)/else/assign:vertices {lead}
For Vertex Representation(3D case)

## main_integrate3d#if:max_degree/for:facet_count, hp in enumerate(hp_params)/for:i, monom in enumerate(flat_list)/assign:expr, x_d, y_d, z_d, z_index, y_index, x_index, _ {lead}
 Every monomial is a tuple :
 (term, x_degree, y_degree, z_degree, value over boundary)

## main_integrate#if:max_degree/for:facet_count, hp in enumerate(hp_params)/for:i, monom in enumerate(grad_terms)/assign:m, x_d, y_d, _ {lead}
 Every monomial is a tuple :
 (term, x_degree, y_degree, value over boundary)

## integration_reduction_dynamic#if:len(dims) == 2/else/assign:z_index {lead}
For 3D use case the max_index contains the z_degree of the term

## hyperplane_parameters#if:isinstance(poly, Polygon)/assign:vertices {trail}
Close the polygon

## cross_product {doc}
Returns the cross-product of vectors (v2 - v1) and (v3 - v1)
    That is : (v2 - v1) X (v3 - v1)
    

## best_origin.x_axis_cut {doc}
Returns the point where the input line segment
        intersects the x-axis.

        Parameters
        ==========

        ls :
            Line segment
        

## best_origin.y_axis_cut {doc}
Returns the point where the input line segment
        intersects the y-axis.

        Parameters
        ==========

        ls :
            Line segment
        

## best_origin#if:len(gens) > 1/if:len(gens) == 2 {lead}
Special case for vertical and horizontal lines

## best_origin#if:len(gens) > 1/if:isinstance(expr, Expr) {trail}
Find the sum total of power of each

## best_origin#if:len(gens) > 1/if:isinstance(expr, Expr)/if:expr.is_Add {trail}
generator and store in a dictionary.

## best_origin#if:len(gens) > 1/if:isinstance(expr, Expr)/else {trail}
If `expr` is a constant take first vertex of the line segment.

## best_origin#if:len(gens) > 1/assign:power_gens {lead}
 TODO : This part is quite hacky. Should be made more robust with
 TODO : respect to symbol names and scalable w.r.t higher dimensions.

## decompose#if:isinstance(expr, Expr) and not expr.is_number/if:expr.is_Symbol/else {trail}
Now expr can only be of `Mul` type

## intersection#if:intersection_type[:-2] == "plane"/if:intersection_type == "plane2D" {trail}
Intersection of hyperplanes

## plot_polytope {doc}
Plots the 2D polytope using the functions written in plotting
    module which in turn uses matplotlib backend.

    Parameter
    =========

    poly:
        Denotes a 2-Polytope.
    

## plot_polytope#call:xl.append/arg:poly.vertices[0].x {trail}
Closing the polygon

## plot_polynomial {doc}
Plots the polynomial using the functions written in
    plotting module which in turn uses matplotlib backend.

    Parameter
    =========

    expr:
        Denotes a polynomial(SymPy expression).
    
