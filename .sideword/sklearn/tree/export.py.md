---
style: numpy
---

## <module> {doc}

This module defines export functions for decision trees.


## <module>#import:warnings {lead}
Authors: Gilles Louppe <g.louppe@gmail.com>
         Peter Prettenhofer <peter.prettenhofer@gmail.com>
         Brian Holt <bdholt1@gmail.com>
         Noel Dawe <noel@dawe.me>
         Satrajit Gosh <satrajit.ghosh@gmail.com>
         Trevor Stephens <trev.stephens@gmail.com>
         Li Li <aiki.nogard@gmail.com>
         Giuseppe Vettigli <vettigli@gmail.com>
License: BSD 3 clause

## _color_brew {doc}
Generate n colors with equally spaced hues.

    Parameters
    ----------
    n : int
        The number of colors required.

    Returns
    -------
    color_list : list, length n
        List of n tuples of form (R, G, B) being the components of each color.
    

## _color_brew#assign:s, v {lead}
Initialize saturation & value; calculate chroma & value shift

## _color_brew#for:h in np.arange(25, 385, 360. / n).astype(int)/assign:h_bar {lead}
Calculate some intermediate values

## _color_brew#for:h in np.arange(25, 385, 360. / n).astype(int)/assign:rgb~1 {lead}
Initialize RGB with same hue & chroma as our color

## _color_brew#for:h in np.arange(25, 385, 360. / n).astype(int)/assign:rgb~2 {lead}
Shift the initial RGB values to match value and store

## _BaseTreeExporter.get_color#if:self.colors['bounds'] is None {lead}
Find the appropriate color & intensity for a node

## _BaseTreeExporter.get_color#if:self.colors['bounds'] is None/assign:color {lead}
Classification tree

## _BaseTreeExporter.get_color#if:self.colors['bounds'] is None/else/assign:color {lead}
Regression tree or multi-output

## _BaseTreeExporter.get_color#assign:alpha {lead}
unpack numpy scalars

## _BaseTreeExporter.get_color#assign:color {lead}
compute the color as alpha against white

## _BaseTreeExporter.get_color#return {lead}
Return html color code in #RRGGBB format

## _BaseTreeExporter.get_fill_color#if:'rgb' not in self.colors {lead}
Fetch appropriate color for node

## _BaseTreeExporter.get_fill_color#if:'rgb' not in self.colors/assign:self.colors['rgb'] {lead}
Initialize colors and bounds if required

## _BaseTreeExporter.get_fill_color#if:'rgb' not in self.colors/if:tree.n_outputs != 1/assign:self.colors['bounds'] {lead}
Find max and min impurities for multi-output

## _BaseTreeExporter.get_fill_color#if:'rgb' not in self.colors/if:tree.n_outputs != 1/elif:tree.n_classes[0] == 1 and len(np.unique(tree.value)) != 1/assign:self.colors['bounds'] {lead}
Find max and min values in leaf nodes for regression

## _BaseTreeExporter.get_fill_color#if:tree.n_outputs == 1/if:tree.n_classes[0] == 1/assign:node_val {lead}
Regression

## _BaseTreeExporter.get_fill_color#if:tree.n_outputs == 1/else/assign:node_val {lead}
If multi-output color node by impurity

## _BaseTreeExporter.node_to_str#if:tree.n_outputs == 1 {lead}
Generate the node content string

## _BaseTreeExporter.node_to_str#assign:labels {lead}
Should labels be shown?

## _BaseTreeExporter.node_to_str#if:self.node_ids {lead}
Write node ID

## _BaseTreeExporter.node_to_str#if:tree.children_left[node_id] != _tree.TREE_LEAF {lead}
Write decision criteria

## _BaseTreeExporter.node_to_str#if:tree.children_left[node_id] != _tree.TREE_LEAF/if:self.feature_names is not None {lead}
Always write node decision criteria, except for leaves

## _BaseTreeExporter.node_to_str#if:self.impurity {lead}
Write impurity

## _BaseTreeExporter.node_to_str#if:labels~1 {lead}
Write node sample count

## _BaseTreeExporter.node_to_str#if:self.proportion and tree.n_classes[0] != 1 {lead}
Write node class distribution / regression value

## _BaseTreeExporter.node_to_str#if:self.proportion and tree.n_classes[0] != 1/assign:value {lead}
For classification this will show the proportion of samples

## _BaseTreeExporter.node_to_str#if:tree.n_classes[0] == 1/assign:value_text {lead}
Regression

## _BaseTreeExporter.node_to_str#if:tree.n_classes[0] == 1/elif:self.proportion/assign:value_text {lead}
Classification

## _BaseTreeExporter.node_to_str#if:tree.n_classes[0] == 1/elif:np.all(np.equal(np.mod(value, 1), 0))/assign:value_text {lead}
Classification without floating-point weights

## _BaseTreeExporter.node_to_str#if:tree.n_classes[0] == 1/else/assign:value_text {lead}
Classification with floating-point weights

## _BaseTreeExporter.node_to_str#assign:value_text~1 {lead}
Strip whitespace

## _BaseTreeExporter.node_to_str#if:self.class_names is not None and tree.n_classes[0] != 1 and tree.n_outputs == 1 {lead}
Write node majority class

## _BaseTreeExporter.node_to_str#if:self.class_names is not None and tree.n_classes[0] != 1 and tree.n_outputs == 1/if:labels {lead}
Only done for single-output classification trees

## _BaseTreeExporter.node_to_str#if:node_string.endswith(characters[4]) {lead}
Clean up any trailing newlines

## _DOTTreeExporter.__init__#if:special_characters {lead}
PostScript compatibility for special characters

## _DOTTreeExporter.__init__#if:isinstance(precision, Integral) {lead}
validate

## _DOTTreeExporter.ranks {lead}
The depth of each node for plotting with 'leaf' option

## _DOTTreeExporter.colors {lead}
The colors to render each node with

## _DOTTreeExporter.export#if:self.feature_names is not None {lead}
Check length of feature_names before getting into the tree node
Raise error if length of feature_names does not match
n_features_ in the decision_tree

## _DOTTreeExporter.export#call:self.head {lead}
each part writes to out_file

## _DOTTreeExporter.export#if:isinstance(decision_tree, _tree.Tree) {lead}
Now recurse the tree and add node & edge attributes

## _DOTTreeExporter.tail#if:self.leaves_parallel {lead}
If required, draw leaf nodes at same depth as each other

## _DOTTreeExporter.head#call:self.out_file.write~2 {lead}
Specify node aesthetics

## _DOTTreeExporter.head#if:self.leaves_parallel {lead}
Specify graph & edge aesthetics

## _DOTTreeExporter.recurse#if:self.max_depth is None or depth <= self.max_depth {lead}
Add node with description

## _DOTTreeExporter.recurse#if:self.max_depth is None or depth <= self.max_depth/if:left_child == _tree.TREE_LEAF {lead}
Collect ranks for 'leaf' option in plot_options

## _DOTTreeExporter.recurse#if:self.max_depth is None or depth <= self.max_depth/if:parent is not None/call:self.out_file.write~1 {lead}
Add edge to parent

## _DOTTreeExporter.recurse#if:self.max_depth is None or depth <= self.max_depth/if:parent is not None/if:parent == 0/assign:angles {lead}
Draw True/False labels if parent is root node

## _DOTTreeExporter.recurse#if:self.max_depth is None or depth <= self.max_depth/else/if:self.filled/call:self.out_file.write {lead}
color cropped nodes grey

## _DOTTreeExporter.recurse#if:self.max_depth is None or depth <= self.max_depth/else/if:parent is not None/call:self.out_file.write {lead}
Add edge to parent

## _MPLTreeExporter.__init__#if:isinstance(precision, Integral) {lead}
validate

## _MPLTreeExporter.ranks {lead}
The depth of each node for plotting with 'leaf' option

## _MPLTreeExporter.colors {lead}
The colors to render each node with

## _MPLTreeExporter.__init__#if:self.rounded/else/assign:self.bbox_args['boxstyle'] {lead}
matplotlib <1.5 requires explicit boxstyle

## _MPLTreeExporter._make_tree#assign:name {lead}
traverses _tree.Tree recursively, builds intermediate
"_reingold_tilford.Tree" object

## _MPLTreeExporter.export#assign:max_x, max_y {lead}
important to make sure we're still
inside the axis after drawing the box
this makes sense because the width of a box
is about the same as the distance between boxes

## _MPLTreeExporter.export#assign:renderer {lead}
update sizes of all bboxes

## _MPLTreeExporter.export#if:self.fontsize is None/try {lead}
get figure to data transform
adjust fontsize to avoid overlap
get max box width and height

## _MPLTreeExporter.export#if:self.fontsize is None/try/assign:size {lead}
width should be around scale_x in axis coordinates

## _MPLTreeExporter.export#if:self.fontsize is None/try/except:AttributeError/call:warnings.warn {lead}
matplotlib < 1.5

## _MPLTreeExporter.recurse#assign:kwargs {lead}
need to copy bbox args because matplotib <1.5 modifies them

## _MPLTreeExporter.recurse#assign:xy {lead}
offset things by .5 to center them in plot

## _MPLTreeExporter.recurse#if:self.max_depth is None or depth <= self.max_depth/if:node.parent is None/call:ax.annotate {lead}
root

## _compute_depth {doc}

    Returns the depth of the subtree rooted in node.
    

## export_text.print_tree_recurse#if:depth <= max_depth+1/if:tree_.feature[node] != _tree.TREE_UNDEFINED/else {trail}
leaf
