---
style: plain
---

## <module> {doc}

This module contains the functionality to arrange the nodes of a
diagram on an abstract grid, and then to produce a graphical
representation of the grid.

The currently supported back-ends are Xy-pic [Xypic].

Layout Algorithm
================

This section provides an overview of the algorithms implemented in
:class:`DiagramGrid` to lay out diagrams.

The first step of the algorithm is the removal composite and identity
morphisms which do not have properties in the supplied diagram.  The
premises and conclusions of the diagram are then merged.

The generic layout algorithm begins with the construction of the
"skeleton" of the diagram.  The skeleton is an undirected graph which
has the objects of the diagram as vertices and has an (undirected)
edge between each pair of objects between which there exist morphisms.
The direction of the morphisms does not matter at this stage.  The
skeleton also includes an edge between each pair of vertices `A` and
`C` such that there exists an object `B` which is connected via
a morphism to `A`, and via a morphism to `C`.

The skeleton constructed in this way has the property that every
object is a vertex of a triangle formed by three edges of the
skeleton.  This property lies at the base of the generic layout
algorithm.

After the skeleton has been constructed, the algorithm lists all
triangles which can be formed.  Note that some triangles will not have
all edges corresponding to morphisms which will actually be drawn.
Triangles which have only one edge or less which will actually be
drawn are immediately discarded.

The list of triangles is sorted according to the number of edges which
correspond to morphisms, then the triangle with the least number of such
edges is selected.  One of such edges is picked and the corresponding
objects are placed horizontally, on a grid.  This edge is recorded to
be in the fringe.  The algorithm then finds a "welding" of a triangle
to the fringe.  A welding is an edge in the fringe where a triangle
could be attached.  If the algorithm succeeds in finding such a
welding, it adds to the grid that vertex of the triangle which was not
yet included in any edge in the fringe and records the two new edges in
the fringe.  This process continues iteratively until all objects of
the diagram has been placed or until no more weldings can be found.

An edge is only removed from the fringe when a welding to this edge
has been found, and there is no room around this edge to place
another vertex.

When no more weldings can be found, but there are still triangles
left, the algorithm searches for a possibility of attaching one of the
remaining triangles to the existing structure by a vertex.  If such a
possibility is found, the corresponding edge of the found triangle is
placed in the found space and the iterative process of welding
triangles restarts.

When logical groups are supplied, each of these groups is laid out
independently.  Then a diagram is constructed in which groups are
objects and any two logical groups between which there exist morphisms
are connected via a morphism.  This diagram is laid out.  Finally,
the grid which includes all objects of the initial diagram is
constructed by replacing the cells which contain logical groups with
the corresponding laid out grids, and by correspondingly expanding the
rows and columns.

The sequential layout algorithm begins by constructing the
underlying undirected graph defined by the morphisms obtained after
simplifying premises and conclusions and merging them (see above).
The vertex with the minimal degree is then picked up and depth-first
search is started from it.  All objects which are located at distance
`n` from the root in the depth-first search tree, are positioned in
the `n`-th column of the resulting grid.  The sequential layout will
therefore attempt to lay the objects out along a line.

References
==========

[Xypic] http://xy-pic.sourceforge.net/



## _GrowableGrid {doc}

    Holds a growable grid of objects.

    Explanation
    ===========

    It is possible to append or prepend a row or a column to the grid
    using the corresponding methods.  Prepending rows or columns has
    the effect of changing the coordinates of the already existing
    elements.

    This class currently represents a naive implementation of the
    functionality with little attempt at optimisation.
    

## _GrowableGrid.__getitem__ {doc}

        Returns the element located at in the i-th line and j-th
        column.
        

## _GrowableGrid.__setitem__ {doc}

        Sets the element located at in the i-th line and j-th
        column.
        

## _GrowableGrid.append_row {doc}

        Appends an empty row to the grid.
        

## _GrowableGrid.append_column {doc}

        Appends an empty column to the grid.
        

## _GrowableGrid.prepend_row {doc}

        Prepends the grid with an empty row.
        

## _GrowableGrid.prepend_column {doc}

        Prepends the grid with an empty column.
        

## DiagramGrid._simplify_morphisms {doc}

        Given a dictionary mapping morphisms to their properties,
        returns a new dictionary in which there are no morphisms which
        do not have properties, and which are compositions of other
        morphisms included in the dictionary.  Identities are dropped
        as well.
        

## DiagramGrid._merge_premises_conclusions {doc}

        Given two dictionaries of morphisms and their properties,
        produces a single dictionary which includes elements from both
        dictionaries.  If a morphism has some properties in premises
        and also in conclusions, the properties in conclusions take
        priority.
        

## DiagramGrid._juxtapose_edges {doc}

        If ``edge1`` and ``edge2`` have precisely one common endpoint,
        returns an edge which would form a triangle with ``edge1`` and
        ``edge2``.

        If ``edge1`` and ``edge2`` don't have a common endpoint,
        returns ``None``.

        If ``edge1`` and ``edge`` are the same edge, returns ``None``.
        

## DiagramGrid._juxtapose_edges#if:len(intersection) != 1/return {lead}
The edges either have no common points or are equal.

## DiagramGrid._juxtapose_edges#return {lead}
The edges have a common endpoint.  Extract the different
endpoints and set up the new edge.

## DiagramGrid._add_edge_append {doc}

        If ``edge`` is not in ``dictionary``, adds ``edge`` to the
        dictionary and sets its value to ``[elem]``.  Otherwise
        appends ``elem`` to the value of existing entry.

        Note that edges are undirected, thus `(A, B) = (B, A)`.
        

## DiagramGrid._build_skeleton {doc}

        Creates a dictionary which maps edges to corresponding
        morphisms.  Thus for a morphism `f:A\rightarrow B`, the edge
        `(A, B)` will be associated with `f`.  This function also adds
        to the list those edges which are formed by juxtaposition of
        two edges already in the list.  These new edges are not
        associated with any morphism and are only added to assure that
        the diagram can be decomposed into triangles.
        

## DiagramGrid._build_skeleton#for:morphism in morphisms {lead}
Create edges for morphisms.

## DiagramGrid._build_skeleton#assign:edges1 {lead}
Create new edges by juxtaposing existing edges.

## DiagramGrid._list_triangles {doc}

        Builds the set of triangles formed by the supplied edges.  The
        triangles are arbitrary and need not be commutative.  A
        triangle is a set that contains all three of its sides.
        

## DiagramGrid._drop_redundant_triangles {doc}

        Returns a list which contains only those triangles who have
        morphisms associated with at least two edges.
        

## DiagramGrid._morphism_length {doc}

        Returns the length of a morphism.  The length of a morphism is
        the number of components it consists of.  A non-composite
        morphism is of length 1.
        

## DiagramGrid._compute_triangle_min_sizes {doc}

        Returns a dictionary mapping triangles to their minimal sizes.
        The minimal size of a triangle is the sum of maximal lengths
        of morphisms associated to the sides of the triangle.  The
        length of a morphism is the number of components it consists
        of.  A non-composite morphism is of length 1.

        Sorting triangles by this metric attempts to address two
        aspects of layout.  For triangles with only simple morphisms
        in the edge, this assures that triangles with all three edges
        visible will get typeset after triangles with less visible
        edges, which sometimes minimizes the necessity in diagonal
        arrows.  For triangles with composite morphisms in the edges,
        this assures that objects connected with shorter morphisms
        will be laid out first, resulting the visual proximity of
        those objects which are connected by shorter morphisms.
        

## DiagramGrid._triangle_objects {doc}

        Given a triangle, returns the objects included in it.
        

## DiagramGrid._triangle_objects#return {lead}
A triangle is a frozenset of three two-element frozensets
(the edges).  This chains the three edges together and
creates a frozenset from the iterator, thus producing a
frozenset of objects of the triangle.

## DiagramGrid._other_vertex {doc}

        Given a triangle and an edge of it, returns the vertex which
        opposes the edge.
        

## DiagramGrid._other_vertex#return {lead}
This gets the set of objects of the triangle and then
subtracts the set of objects employed in ``edge`` to get the
vertex opposite to ``edge``.

## DiagramGrid._empty_point {doc}

        Checks if the cell at coordinates ``pt`` is either empty or
        out of the bounds of the grid.
        

## DiagramGrid._put_object {doc}

        Places an object at the coordinate ``cords`` in ``grid``,
        growing the grid and updating ``fringe``, if necessary.
        Returns (0, 0) if no row or column has been prepended, (1, 0)
        if a row was prepended, (0, 1) if a column was prepended and
        (1, 1) if both a column and a row were prepended.
        

## DiagramGrid._choose_target_cell {doc}

        Given two points, ``pt1`` and ``pt2``, and the welding edge
        ``edge``, chooses one of the two points to place the opposing
        vertex ``obj`` of the triangle.  If neither of this points
        fits, returns ``None``.
        

## DiagramGrid._choose_target_cell#if:pt1_empty and pt2_empty/assign:A {lead}
Both cells are empty.  Of these two, choose that cell
which will assure that a visible edge of the triangle
will be drawn perpendicularly to the current welding
edge.

## DiagramGrid._find_triangle_to_weld {doc}

        Finds, if possible, a triangle and an edge in the ``fringe`` to
        which the triangle could be attached.  Returns the tuple
        containing the triangle and the index of the corresponding
        edge in the ``fringe``.

        This function relies on the fact that objects are unique in
        the diagram.
        

## DiagramGrid._weld_triangle {doc}

        If possible, welds the triangle ``tri`` to ``fringe`` and
        returns ``False``.  If this method encounters a degenerate
        situation in the fringe and corrects it such that a restart of
        the search is required, it returns ``True`` (which means that
        a restart in finding triangle weldings is required).

        A degenerate situation is a situation when an edge listed in
        the fringe does not belong to the visual boundary of the
        diagram.
        

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1) {lead}
We now have a triangle and an edge where it can be welded to
the fringe.  Decide where to place the other vertex of the
triangle and check for degenerate situations en route.

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1)/assign:target_cell {lead}
A diagonal edge.

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1)/if:grid[target_cell]/assign:target_cell {lead}
That cell is already occupied.

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1)/if:grid[target_cell]/if:grid[target_cell]/call:fringe.remove {lead}
Degenerate situation, this edge is not
on the actual fringe.  Correct the
fringe and go on.

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1)/if:grid[target_cell] {post}
A horizontal edge.  We first attempt to build the
triangle in the downward direction.

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1)/elif:a[0] == b[0]/if:not target_cell/assign:up_left {lead}
No room below this edge.  Check above.

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1)/elif:a[0] == b[0]/if:not target_cell/if:not target_cell/call:fringe.remove {lead}
This edge is not in the fringe, remove it
and restart.

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1)/elif:a[1] == b[1]/assign:right_up {lead}
A vertical edge.  We will attempt to place the other
vertex of the triangle to the right of this edge.

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1)/elif:a[1] == b[1]/if:not target_cell/assign:left_up {lead}
No room to the left.  See what's to the right.

## DiagramGrid._weld_triangle#if:(abs(a[0] - b[0]) == 1) and (abs(a[1] - b[1]) == 1)/elif:a[1] == b[1]/if:not target_cell/if:not target_cell/call:fringe.remove {lead}
This edge is not in the fringe, remove it
and restart.

## DiagramGrid._weld_triangle#assign:offset {lead}
We now know where to place the other vertex of the
triangle.

## DiagramGrid._weld_triangle#assign:target_cell~2 {lead}
Take care of the displacement of coordinates if a row or
a column was prepended.

## DiagramGrid._weld_triangle#return {lead}
No restart is required.

## DiagramGrid._triangle_key {doc}

        Returns a key for the supplied triangle.  It should be the
        same independently of the hash randomisation.
        

## DiagramGrid._pick_root_edge {doc}

        For a given triangle always picks the same root edge.  The
        root edge is the edge that will be placed first on the grid.
        

## DiagramGrid._pick_root_edge#return {lead}
Don't forget to assure the proper ordering of the vertices
in this edge.

## DiagramGrid._drop_irrelevant_triangles {doc}

        Returns only those triangles whose set of objects is not
        completely included in ``placed_objects``.
        

## DiagramGrid._grow_pseudopod {doc}

        Starting from an object in the existing structure on the ``grid``,
        adds an edge to which a triangle from ``triangles`` could be
        welded.  If this method has found a way to do so, it returns
        the object it has just added.

        This method should be applied when ``_weld_triangle`` cannot
        find weldings any more.
        

## DiagramGrid._grow_pseudopod.good_triangle {lead}
Here we need to choose a triangle which has only
``obj`` in common with the existing structure.  The
situations when this is not possible should be
handled elsewhere.

## DiagramGrid._grow_pseudopod#for:i in range(grid.height)/for:j in range(grid.width)/if:not tris/continue {lead}
This object is not interesting.

## DiagramGrid._grow_pseudopod#for:i in range(grid.height)/for:j in range(grid.width)/assign:tri {lead}
Pick the "simplest" of the triangles which could be
attached.  Remember that the list of triangles is
sorted according to their "simplicity" (see
_compute_triangle_min_sizes for the metric).

Note that ``tris`` are sequentially built from
``triangles``, so we don't have to worry about hash
randomisation.

## DiagramGrid._grow_pseudopod#for:i in range(grid.height)/for:j in range(grid.width)/assign:candidates {lead}
We have found a triangle which could be attached to
the existing structure by a vertex.

## DiagramGrid._grow_pseudopod#for:i in range(grid.height)/for:j in range(grid.width)/assign:edge {lead~1}
Note that a meaningful edge (i.e., and edge that is
associated with a morphism) containing ``obj``
always exists.  That's because all triangles are
guaranteed to have at least two meaningful edges.
See _drop_redundant_triangles.

## DiagramGrid._grow_pseudopod#for:i in range(grid.height)/for:j in range(grid.width)/assign:edge {lead~2}
Get the object at the other end of the edge.

## DiagramGrid._grow_pseudopod#for:i in range(grid.height)/for:j in range(grid.width)/assign:neighbours {lead}
Now check for free directions.  When checking for
free directions, prefer the horizontal and vertical
directions.

## DiagramGrid._grow_pseudopod#for:i in range(grid.height)/for:j in range(grid.width)/for:pt in neighbours/if:DiagramGrid._empty_point(pt, grid)/assign:offset {lead}
We have a found a place to grow the
pseudopod into.

## DiagramGrid._grow_pseudopod#return {lead}
This diagram is actually cooler that I can handle.  Fail cowardly.

## DiagramGrid._handle_groups {doc}

        Given the slightly preprocessed morphisms of the diagram,
        produces a grid laid out according to ``groups``.

        If a group has hints, it is laid out with those hints only,
        without any influence from ``hints``.  Otherwise, it is laid
        out with ``hints``.
        

## DiagramGrid._handle_groups.lay_out_group {doc}

            If ``group`` is a set of objects, uses a ``DiagramGrid``
            to lay it out and returns the grid.  Otherwise returns the
            object (i.e., ``group``).  If ``local_hints`` is not
            empty, it is supplied to ``DiagramGrid`` as the dictionary
            of hints.  Otherwise, the ``hints`` argument of
            ``_handle_groups`` is used.
            

## DiagramGrid._handle_groups.lay_out_group#if:isinstance(group, FiniteSet)/for:obj in group {lead}
Set up the corresponding object-to-group
mappings.

## DiagramGrid._handle_groups.lay_out_group#if:isinstance(group, FiniteSet)/if:local_hints {lead}
Lay out the current group.

## DiagramGrid._handle_groups.group_to_finiteset {doc}

            Converts ``group`` to a :class:``FiniteSet`` if it is an
            iterable.
            

## DiagramGrid._handle_groups#if:isinstance(groups, dict) or isinstance(groups, Dict) {lead}
We would like to support various containers to represent
groups.  To achieve that, before laying each group out, it
should be converted to a FiniteSet, because that is what the
following code expects.

## DiagramGrid._handle_groups#for:morphism in merged_morphisms/if:dom != cod {lead}
Note that we are not really interested in morphisms
which do not employ two different groups, because
these do not influence the layout.

## DiagramGrid._handle_groups#for:morphism in merged_morphisms/if:dom != cod/call:new_morphisms.append {lead}
These are essentially unnamed morphisms; they are
not going to mess in the final layout.  By giving
them the same names, we avoid unnecessary
duplicates.

## DiagramGrid._handle_groups#assign:top_grid {lead}
Lay out the new diagram.  Since these are dummy morphisms,
properties and conclusions are irrelevant.

## DiagramGrid._handle_groups.group_size {lead}
We now have to substitute the groups with the corresponding
grids, laid out at the beginning of this function.  Compute
the size of each row and column in the grid, so that all
nested grids fit.

## DiagramGrid._handle_groups.group_size {doc}

            For the supplied group (or object, eventually), returns
            the size of the cell that will hold this group (object).
            

## DiagramGrid._handle_groups#for:logical_row in range(top_grid.height)/for:logical_column in range(top_grid.width)/if:obj in groups_grids/assign:local_grid {lead}
This is a group.  Copy the corresponding grid in
place.

## DiagramGrid._handle_groups#for:logical_row in range(top_grid.height)/for:logical_column in range(top_grid.width)/if:obj in groups_grids/else/assign:grid[real_row, real_column] {lead}
This is an object.  Just put it there.

## DiagramGrid._generic_layout {doc}

        Produces the generic layout for the supplied diagram.
        

## DiagramGrid._generic_layout#if:len(all_objects) == 1/assign:grid {lead}
There only one object in the diagram, just put in on 1x1
grid.

## DiagramGrid._generic_layout#if:len(skeleton) == 1/assign:objects {lead}
This diagram contains only one morphism.  Draw it
horizontally.

## DiagramGrid._generic_layout#assign:root_edge {lead}
Place the first edge on the grid.

## DiagramGrid._generic_layout#assign:placed_objects {lead}
Record which objects we now have on the grid.

## DiagramGrid._generic_layout#while:placed_objects != all_objects/if:welding/else/assign:new_obj {lead}
No more weldings found.  Try to attach triangles by
vertices.

## DiagramGrid._generic_layout#while:placed_objects != all_objects/if:welding/else/if:not new_obj/assign:remaining_objects {lead}
No more triangles can be attached, not even by
the edge.  We will set up a new diagram out of
what has been left, laid it out independently,
and then attach it to this one.

## DiagramGrid._generic_layout#while:placed_objects != all_objects/if:welding/else/if:not new_obj/assign:final_width {lead}
Now, let's glue ``remaining_grid`` to ``grid``.

## DiagramGrid._get_undirected_graph {doc}

        Given the objects and the relevant morphisms of a diagram,
        returns the adjacency lists of the underlying undirected
        graph.
        

## DiagramGrid._get_undirected_graph#for:obj in adjlists.keys() {lead}
Assure that the objects in the adjacency list are always in
the same order.

## DiagramGrid._sequential_layout {doc}

        Lays out the diagram in "sequential" layout.  This method
        will attempt to produce a result as close to a line as
        possible.  For linear diagrams, the result will actually be a
        line.
        

## DiagramGrid._sequential_layout#assign:adjlists {lead}
Set up the adjacency lists of the underlying undirected
graph of ``merged_morphisms``.

## DiagramGrid._sequential_layout#assign:root {lead}
Find an object with the minimal degree.  This is going to be
the root.

## DiagramGrid._sequential_layout.place_objects {doc}

            Does depth-first search in the underlying graph of the
            diagram and places the objects en route.
            

## DiagramGrid._sequential_layout.place_objects#assign:new_pt {lead}
We will start placing new objects from here.

## DiagramGrid._sequential_layout.place_objects#for:adjacent_obj in adjlists[grid[pt]]/if:adjacent_obj in placed_objects/continue {lead}
This object has already been placed.

## DiagramGrid._drop_inessential_morphisms {doc}

        Removes those morphisms which should appear in the diagram,
        but which have no relevance to object layout.

        Currently this removes "loop" morphisms: the non-identity
        morphisms with the same domains and codomains.
        

## DiagramGrid._get_connected_components {doc}

        Given a container of morphisms, returns a list of connected
        components formed by these morphisms.  A connected component
        is represented by a diagram consisting of the corresponding
        morphisms.
        

## DiagramGrid._get_connected_components#assign:adjlist {lead}
Get the underlying undirected graph of the diagram.

## DiagramGrid._get_connected_components.traverse_component {doc}

            Does a depth-first search traversal of the component
            containing ``object``.
            

## DiagramGrid._get_connected_components#assign:current_index {lead}
Traverse all components.

## DiagramGrid._get_connected_components#assign:component_objects {lead}
List the objects of the components.

## DiagramGrid._get_connected_components#assign:component_morphisms {lead}
Finally, list the morphisms belonging to each component.

Note: If some objects are isolated, they will not get any
morphisms at this stage, and since the layout algorithm
relies, we are essentially going to lose this object.
Therefore, check if there are isolated objects and, for each
of them, provide the trivial identity morphism.  It will get
discarded later, but the object will be there.

## DiagramGrid._get_connected_components#for:component in component_objects/if:len(component) == 1/assign:current_morphisms[IdentityMorphism(component[0])] {lead}
Let's add an identity morphism, for the sake of
surely having morphisms in this component.

## DiagramGrid._morphisms {lead}
Store the merged morphisms for later use.

## DiagramGrid._grid {lead}
Lay out the diagram according to the groups.

## DiagramGrid._grid {post}
Note that we check for connectedness _before_ checking
the layout hints because the layout strategies don't
know how to deal with disconnected diagrams.

## DiagramGrid.__init__#if:groups and (groups != diagram.objects)/elif:len(components) > 1/assign:grids {lead}
The diagram is disconnected.  Lay out the components
independently.

## DiagramGrid.__init__#if:groups and (groups != diagram.objects)/elif:len(components) > 1/assign:components {lead}
Sort the components to eventually get the grids arranged
in a fixed, hash-independent order.

## DiagramGrid.__init__#if:groups and (groups != diagram.objects)/elif:len(components) > 1/assign:total_width {lead}
Throw the grids together, in a line.

## DiagramGrid.__init__#if:hints.get("transpose")/assign:grid {lead}
Transpose the resulting grid.

## ArrowStringDescription.forced_label_position {lead}
This flag shows that the position of the label of this
morphism was set while typesetting a curved morphism and
should not be modified later.

## XypicDiagramDrawer.arrow_formatters {lead}
This dictionary maps properties to the corresponding arrow
formatters.

## XypicDiagramDrawer.default_arrow_formatter {lead}
This is the default arrow formatter which will be applied to
each arrow independently of its properties.

## XypicDiagramDrawer._process_loop_morphism {doc}

        Produces the information required for constructing the string
        representation of a loop morphism.  This function is invoked
        from ``_process_morphism``.

        See Also
        ========

        _process_morphism
        

## XypicDiagramDrawer._process_loop_morphism#assign:quadrant {lead~1}
This is a loop morphism.  Count how many morphisms stick
in each of the four quadrants.  Note that straight
vertical and horizontal morphisms count in two quadrants
at the same time (i.e., a morphism going up counts both
in the first and the second quadrants).

## XypicDiagramDrawer._process_loop_morphism#assign:quadrant {lead~2}
The usual numbering (counterclockwise) of quadrants
applies.

## XypicDiagramDrawer._process_loop_morphism#for:m, m_str_info in morphisms_str_info.items()/if:(m.domain == obj) and (m.codomain == obj)/assign:(l_s, l_e) {lead}
That's another loop morphism.  Check how it
loops and mark the corresponding quadrants as
busy.

## XypicDiagramDrawer._process_loop_morphism#for:m, m_str_info in morphisms_str_info.items()/if:(d_i != 0) and (d_j != 0)/if:(d_i > 0) and (d_j > 0) {lead}
This is really a diagonal morphism.  Detect the
quadrant.

## XypicDiagramDrawer._process_loop_morphism#for:m, m_str_info in morphisms_str_info.items()/if:(d_i != 0) and (d_j != 0)/elif:d_i == 0/if:d_j > 0 {lead}
Knowing where the other end of the morphism is
and which way it goes, we now have to decide
which quadrant is now the upper one and which is
the lower one.

## XypicDiagramDrawer._process_loop_morphism#for:m, m_str_info in morphisms_str_info.items()/if:(d_i != 0) and (d_j != 0)/elif:d_i == 0/if:m_curving/else/assign:quadrant[upper_quadrant] {lead}
This morphism counts in both upper and lower
quadrants.

## XypicDiagramDrawer._process_loop_morphism#for:m, m_str_info in morphisms_str_info.items()/if:(d_i != 0) and (d_j != 0)/elif:d_j == 0/if:d_i < 0 {lead}
Knowing where the other end of the morphism is
and which way it goes, we now have to decide
which quadrant is now the left one and which is
the right one.

## XypicDiagramDrawer._process_loop_morphism#for:m, m_str_info in morphisms_str_info.items()/if:(d_i != 0) and (d_j != 0)/elif:d_j == 0/if:m_curving/else/assign:quadrant[left_quadrant] {lead}
This morphism counts in both upper and lower
quadrants.

## XypicDiagramDrawer._process_loop_morphism#assign:freest_quadrant {lead}
Pick the freest quadrant to curve our morphism into.

## XypicDiagramDrawer._process_loop_morphism#assign:(looping_start, looping_end) {lead}
Now set up proper looping.

## XypicDiagramDrawer._process_horizontal_morphism {doc}

        Produces the information required for constructing the string
        representation of a horizontal morphism.  This function is
        invoked from ``_process_morphism``.

        See Also
        ========

        _process_morphism
        

## XypicDiagramDrawer._process_horizontal_morphism#assign:backwards {lead}
The arrow is horizontal.  Check if it goes from left to
right (``backwards == False``) or from right to left
(``backwards == True``).

## XypicDiagramDrawer._process_horizontal_morphism#assign:up {lead}
Let's see which objects are there between ``start`` and
``end``, and then count how many morphisms stick out
upwards, and how many stick out downwards.

For example, consider the situation:

   B1 C1
   |  |
A--B--C--D
   |
   B2

Between the objects `A` and `D` there are two objects:
`B` and `C`.  Further, there are two morphisms which
stick out upward (the ones between `B1` and `B` and
between `C` and `C1`) and one morphism which sticks out
downward (the one between `B and `B2`).

We need this information to decide how to curve the
arrow between `A` and `D`.  First of all, since there
are two objects between `A` and `D``, we must curve the
arrow.  Then, we will have it curve downward, because
there is more space (less morphisms stick out downward
than upward).

## XypicDiagramDrawer._process_horizontal_morphism#for:k in range(start + 1, end)/for:m in morphisms_str_info/if:end_i > i/elif:not morphisms_str_info[m].curving/call:straight_horizontal.append {lead}
This is a straight horizontal morphism,
because it has no curving.

## XypicDiagramDrawer._process_horizontal_morphism#if:len(up) < len(down)/if:backwards {lead}
More morphisms stick out downward than upward, let's
curve the morphism up.

## XypicDiagramDrawer._process_horizontal_morphism#if:len(up) < len(down)/for:m in straight_horizontal {lead}
Assure that the straight horizontal morphisms have
their labels on the lower side of the arrow.

## XypicDiagramDrawer._process_horizontal_morphism#if:len(up) < len(down)/for:m in straight_horizontal/assign:m_str_info.forced_label_position {lead}
Don't allow any further modifications of the
position of this label.

## XypicDiagramDrawer._process_horizontal_morphism#if:len(up) < len(down)/else/if:backwards {lead}
More morphisms stick out downward than upward, let's
curve the morphism up.

## XypicDiagramDrawer._process_horizontal_morphism#if:len(up) < len(down)/else/for:m in straight_horizontal {lead}
Assure that the straight horizontal morphisms have
their labels on the upper side of the arrow.

## XypicDiagramDrawer._process_horizontal_morphism#if:len(up) < len(down)/else/for:m in straight_horizontal/assign:m_str_info.forced_label_position {lead}
Don't allow any further modifications of the
position of this label.

## XypicDiagramDrawer._process_vertical_morphism {doc}

        Produces the information required for constructing the string
        representation of a vertical morphism.  This function is
        invoked from ``_process_morphism``.

        See Also
        ========

        _process_morphism
        

## XypicDiagramDrawer._process_vertical_morphism#assign:backwards {lead}
This arrow is vertical.  Check if it goes from top to
bottom (``backwards == False``) or from bottom to top
(``backwards == True``).

## XypicDiagramDrawer._process_vertical_morphism#assign:left {lead}
Let's see which objects are there between ``start`` and
``end``, and then count how many morphisms stick out to
the left, and how many stick out to the right.

See the corresponding comment in the previous branch of
this if-statement for more details.

## XypicDiagramDrawer._process_vertical_morphism#for:k in range(start + 1, end)/for:m in morphisms_str_info/if:end_j > j/elif:not morphisms_str_info[m].curving/call:straight_vertical.append {lead}
This is a straight vertical morphism,
because it has no curving.

## XypicDiagramDrawer._process_vertical_morphism#if:len(left) < len(right)/if:backwards {lead}
More morphisms stick out to the left than to the
right, let's curve the morphism to the right.

## XypicDiagramDrawer._process_vertical_morphism#if:len(left) < len(right)/for:m in straight_vertical {lead}
Assure that the straight vertical morphisms have
their labels on the left side of the arrow.

## XypicDiagramDrawer._process_vertical_morphism#if:len(left) < len(right)/for:m in straight_vertical/assign:m_str_info.forced_label_position {lead}
Don't allow any further modifications of the
position of this label.

## XypicDiagramDrawer._process_vertical_morphism#if:len(left) < len(right)/else/if:backwards {lead}
More morphisms stick out to the right than to the
left, let's curve the morphism to the left.

## XypicDiagramDrawer._process_vertical_morphism#if:len(left) < len(right)/else/for:m in straight_vertical {lead}
Assure that the straight vertical morphisms have
their labels on the right side of the arrow.

## XypicDiagramDrawer._process_vertical_morphism#if:len(left) < len(right)/else/for:m in straight_vertical/assign:m_str_info.forced_label_position {lead}
Don't allow any further modifications of the
position of this label.

## XypicDiagramDrawer._process_morphism {doc}

        Given the required information, produces the string
        representation of ``morphism``.
        

## XypicDiagramDrawer._process_morphism.repeat_string_cond {doc}

            If ``times > 0``, repeats ``str_gt`` ``times`` times.
            Otherwise, repeats ``str_lt`` ``-times`` times.
            

## XypicDiagramDrawer._process_morphism.count_morphisms_undirected {doc}

            Counts how many processed morphisms there are between the
            two supplied objects.
            

## XypicDiagramDrawer._process_morphism.count_morphisms_filtered {doc}

            Counts the processed morphisms which go out of ``dom``
            into ``cod`` with curving ``curving``.
            

## XypicDiagramDrawer._process_morphism#assign:delta_i {lead}
We now need to determine the direction of
the arrow.

## XypicDiagramDrawer._process_morphism#if:(delta_i == 0) and (delta_j == 0)/assign:(curving, label_pos, looping_start, looping_end) {lead}
This is a loop morphism.

## XypicDiagramDrawer._process_morphism#if:(delta_i == 0) and (delta_j == 0)/elif:(delta_i == 0) and (abs(j - target_j) > 1)/assign:(curving, label_pos) {lead}
This is a horizontal morphism.

## XypicDiagramDrawer._process_morphism#if:(delta_i == 0) and (delta_j == 0)/elif:(delta_j == 0) and (abs(i - target_i) > 1)/assign:(curving, label_pos) {lead}
This is a vertical morphism.

## XypicDiagramDrawer._process_morphism#if:curving/assign:curving_amount {lead}
This morphisms should be curved anyway.

## XypicDiagramDrawer._process_morphism#if:curving/elif:count/assign:curving {lead}
There are no objects between the domain and codomain of
the current morphism, but this is not there already are
some morphisms with the same domain and codomain, so we
have to curve this one.

## XypicDiagramDrawer._process_morphism#assign:morphism_name {lead}
Let's now get the name of the morphism.

## XypicDiagramDrawer._check_free_space_horizontal {doc}

        For a horizontal morphism, checks whether there is free space
        (i.e., space not occupied by any objects) above the morphism
        or below it.
        

## XypicDiagramDrawer._check_free_space_horizontal#if:dom_i == 0 {lead}
Check for free space above.

## XypicDiagramDrawer._check_free_space_horizontal#if:dom_i == grid.height - 1 {lead}
Check for free space below.

## XypicDiagramDrawer._check_free_space_vertical {doc}

        For a vertical morphism, checks whether there is free space
        (i.e., space not occupied by any objects) to the left of the
        morphism or to the right of it.
        

## XypicDiagramDrawer._check_free_space_vertical#if:dom_j == 0 {lead}
Check if there's space to the left.

## XypicDiagramDrawer._check_free_space_diagonal {doc}

        For a diagonal morphism, checks whether there is free space
        (i.e., space not occupied by any objects) above the morphism
        or below it.
        

## XypicDiagramDrawer._check_free_space_diagonal#if:dom_i < cod_i and dom_j < cod_j/assign:(start_i, start_j) {lead}
This morphism goes from top-left to
bottom-right.

## XypicDiagramDrawer._check_free_space_diagonal#if:dom_i < cod_i and dom_j < cod_j/elif:dom_i > cod_i and dom_j > cod_j/assign:(start_i, start_j) {lead}
This morphism goes from bottom-right to
top-left.

## XypicDiagramDrawer._check_free_space_diagonal#if:dom_i < cod_i and dom_j > cod_j/assign:(start_i, start_j) {lead}
This morphism goes from top-right to
bottom-left.

## XypicDiagramDrawer._check_free_space_diagonal#if:dom_i < cod_i and dom_j > cod_j/elif:dom_i > cod_i and dom_j < cod_j/assign:(start_i, start_j) {lead}
This morphism goes from bottom-left to
top-right.

## XypicDiagramDrawer._check_free_space_diagonal#assign:alpha {lead~1}
This is an attempt at a fast and furious strategy to
decide where there is free space on the two sides of
a diagonal morphism.  For a diagonal morphism
starting at ``(start_i, start_j)`` and ending at
``(end_i, end_j)`` the rectangle defined by these
two points is considered.  The slope of the diagonal
``alpha`` is then computed.  Then, for every cell
``(i, j)`` within the rectangle, the slope
``alpha1`` of the line through ``(start_i,
start_j)`` and ``(i, j)`` is considered.  If
``alpha1`` is between 0 and ``alpha``, the point
``(i, j)`` is above the diagonal, if ``alpha1`` is
between ``alpha`` and infinity, the point is below
the diagonal.  Also note that, with some beforehand
precautions, this trick works for both the main and
the secondary diagonals of the rectangle.

## XypicDiagramDrawer._check_free_space_diagonal#assign:alpha {lead~2}
I have considered the possibility to only follow the
shorter diagonals immediately above and below the
main (or secondary) diagonal.  This, however,
wouldn't have resulted in much performance gain or
better detection of outer edges, because of
relatively small sizes of diagram grids, while the
code would have become harder to understand.

## XypicDiagramDrawer._push_labels_out {doc}

        For all straight morphisms which form the visual boundary of
        the laid out diagram, puts their labels on their outer sides.
        

## XypicDiagramDrawer._push_labels_out.set_label_position {doc}

            Given the information about room available to one side and
            to the other side of a morphism (``free1`` and ``free2``),
            sets the position of the morphism label in such a way that
            it is on the freer side.  This latter operations involves
            choice between ``pos1`` and ``pos2``, taking ``backwards``
            in consideration.

            Thus this function will do nothing if either both ``free1
            == True`` and ``free2 == True`` or both ``free1 == False``
            and ``free2 == False``.  In either case, choosing one side
            over the other presents no advantage.
            

## XypicDiagramDrawer._push_labels_out#for:m, m_str_info in morphisms_str_info.items()/if:m_str_info.curving or m_str_info.forced_label_position/continue {lead}
This is either a curved morphism, and curved
morphisms have other magic, or the position of this
label has already been fixed.

## XypicDiagramDrawer._push_labels_out#for:m, m_str_info in morphisms_str_info.items()/if:m.domain == m.codomain/continue {lead}
This is a loop morphism, their labels, again have a
different magic.

## XypicDiagramDrawer._push_labels_out#for:m, m_str_info in morphisms_str_info.items()/if:dom_i == cod_i/assign:(free_up, free_down, backwards) {lead}
Horizontal morphism.

## XypicDiagramDrawer._push_labels_out#for:m, m_str_info in morphisms_str_info.items()/if:dom_i == cod_i/elif:dom_j == cod_j/assign:(free_left, free_right, backwards) {lead}
Vertical morphism.

## XypicDiagramDrawer._push_labels_out#for:m, m_str_info in morphisms_str_info.items()/if:dom_i == cod_i/else/assign:(free_up, free_down, backwards) {lead}
A diagonal morphism.

## XypicDiagramDrawer._morphism_sort_key {doc}

        Provides a morphism sorting key such that horizontal or
        vertical morphisms between neighbouring objects come
        first, then horizontal or vertical morphisms between more
        far away objects, and finally, all other morphisms.
        

## XypicDiagramDrawer._morphism_sort_key#if:morphism.domain == morphism.codomain/return {lead}
Loop morphisms should get after diagonal morphisms
so that the proper direction in which to curve the
loop can be determined.

## XypicDiagramDrawer._morphism_sort_key#return {lead}
Diagonal morphism.

## XypicDiagramDrawer._build_xypic_string {doc}

        Given a collection of :class:`ArrowStringDescription`
        describing the morphisms of a diagram and the object layout
        information of a diagram, produces the final Xy-pic picture.
        

## XypicDiagramDrawer._build_xypic_string#assign:object_morphisms {lead}
Build the mapping between objects and morphisms which have
them as domains.

## XypicDiagramDrawer._build_xypic_string#for:i in range(grid.height)/for:j in range(grid.width)/if:j < grid.width - 1 {lead}
Don't put the & after the last column.

## XypicDiagramDrawer._build_xypic_string#for:i in range(grid.height)/if:i < grid.height - 1 {lead}
Don't put the line break after the last row.

## XypicDiagramDrawer.draw#if:not masked {lead}
This method works in several steps.  It starts by removing
the masked morphisms, if necessary, and then maps objects to
their positions in the grid (coordinate tuples).  Remember
that objects are unique in ``Diagram`` and in the layout
produced by ``DiagramGrid``, so every object is mapped to a
single coordinate pair.

The next step is the central step and is concerned with
analysing the morphisms of the diagram and deciding how to
draw them.  For example, how to curve the arrows is decided
at this step.  The bulk of the analysis is implemented in
``_process_morphism``, to the result of which the
appropriate formatters are applied.

The result of the previous step is a list of
``ArrowStringDescription``.  After the analysis and
application of formatters, some extra logic tries to assure
better positioning of morphism labels (for example, an
attempt is made to avoid the situations when arrows cross
labels).  This functionality constitutes the next step and
is implemented in ``_push_labels_out``.  Note that label
positions which have been set via a formatter are not
affected in this step.

Finally, at the closing step, the array of
``ArrowStringDescription`` and the layout information
incorporated in ``DiagramGrid`` are combined to produce the
resulting Xy-pic picture.  This part of code lies in
``_build_xypic_string``.

## XypicDiagramDrawer.draw#assign:object_coords {lead}
Build the mapping between objects and their position in the
grid.

## XypicDiagramDrawer.draw#assign:morphisms_str_info {lead}
Build the tuples defining the string representations of
morphisms.

## XypicDiagramDrawer.draw#for:morphism in morphisms/for:prop in morphisms_props[morphism]/if:prop.name in self.arrow_formatters {lead}
prop is a Symbol.  TODO: Find out why.

## XypicDiagramDrawer.draw#call:self._push_labels_out {lead}
Reposition the labels a bit.
