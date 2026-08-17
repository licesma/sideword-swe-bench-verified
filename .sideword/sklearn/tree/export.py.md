---
style: numpy
---

## <module> {doc}

This module defines export functions for decision trees.


## <module>#import:numbers {lead}
Authors: Gilles Louppe <g.louppe@gmail.com>
         Peter Prettenhofer <peter.prettenhofer@gmail.com>
         Brian Holt <bdholt1@gmail.com>
         Noel Dawe <noel@dawe.me>
         Satrajit Gosh <satrajit.ghosh@gmail.com>
         Trevor Stephens <trev.stephens@gmail.com>
         Li Li <aiki.nogard@gmail.com>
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

## export_graphviz.get_color#if:colors['bounds'] is None {lead}
Find the appropriate color & intensity for a node

## export_graphviz.get_color#if:colors['bounds'] is None/assign:color {lead}
Classification tree

## export_graphviz.get_color#if:colors['bounds'] is None/else/assign:color {lead}
Regression tree or multi-output

## export_graphviz.get_color#call:color.append {lead}
Return html color code in #RRGGBBAA format

## export_graphviz.node_to_str#if:tree.n_outputs == 1 {lead}
Generate the node content string

## export_graphviz.node_to_str#assign:labels {lead}
Should labels be shown?

## export_graphviz.node_to_str#if:special_characters {lead}
PostScript compatibility for special characters

## export_graphviz.node_to_str#if:node_ids {lead}
Write node ID

## export_graphviz.node_to_str#if:tree.children_left[node_id] != _tree.TREE_LEAF {lead}
Write decision criteria

## export_graphviz.node_to_str#if:tree.children_left[node_id] != _tree.TREE_LEAF/if:feature_names is not None {lead}
Always write node decision criteria, except for leaves

## export_graphviz.node_to_str#if:impurity {lead}
Write impurity

## export_graphviz.node_to_str#if:labels~1 {lead}
Write node sample count

## export_graphviz.node_to_str#if:proportion and tree.n_classes[0] != 1 {lead}
Write node class distribution / regression value

## export_graphviz.node_to_str#if:proportion and tree.n_classes[0] != 1/assign:value {lead}
For classification this will show the proportion of samples

## export_graphviz.node_to_str#if:tree.n_classes[0] == 1/assign:value_text {lead}
Regression

## export_graphviz.node_to_str#if:tree.n_classes[0] == 1/elif:proportion/assign:value_text {lead}
Classification

## export_graphviz.node_to_str#if:tree.n_classes[0] == 1/elif:np.all(np.equal(np.mod(value, 1), 0))/assign:value_text {lead}
Classification without floating-point weights

## export_graphviz.node_to_str#if:tree.n_classes[0] == 1/else/assign:value_text {lead}
Classification with floating-point weights

## export_graphviz.node_to_str#assign:value_text~1 {lead}
Strip whitespace

## export_graphviz.node_to_str#if:class_names is not None and tree.n_classes[0] != 1 and tree.n_outputs == 1 {lead}
Write node majority class

## export_graphviz.node_to_str#if:class_names is not None and tree.n_classes[0] != 1 and tree.n_outputs == 1/if:labels {lead}
Only done for single-output classification trees

## export_graphviz.node_to_str#if:node_string[-2:] == '\\n' {lead}
Clean up any trailing newlines

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth {lead}
Add node with description

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/if:left_child == _tree.TREE_LEAF {lead}
Collect ranks for 'leaf' option in plot_options

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/if:filled/if:'rgb' not in colors {lead}
Fetch appropriate color for node

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/if:filled/if:'rgb' not in colors/assign:colors['rgb'] {lead}
Initialize colors and bounds if required

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/if:filled/if:'rgb' not in colors/if:tree.n_outputs != 1/assign:colors['bounds'] {lead}
Find max and min impurities for multi-output

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/if:filled/if:'rgb' not in colors/if:tree.n_outputs != 1/elif:tree.n_classes[0] == 1 and len(np.unique(tree.value)) != 1/assign:colors['bounds'] {lead}
Find max and min values in leaf nodes for regression

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/if:filled/if:tree.n_outputs == 1/if:tree.n_classes[0] == 1/assign:node_val {lead}
Regression

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/if:filled/if:tree.n_outputs == 1/else/assign:node_val {lead}
If multi-output color node by impurity

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/if:parent is not None/call:out_file.write~1 {lead}
Add edge to parent

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/if:parent is not None/if:parent == 0/assign:angles {lead}
Draw True/False labels if parent is root node

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/else/if:filled/call:out_file.write {lead}
color cropped nodes grey

## export_graphviz.recurse#if:max_depth is None or depth <= max_depth/else/if:parent is not None/call:out_file.write {lead}
Add edge to parent

## export_graphviz#try/if:feature_names is not None {lead}
Check length of feature_names before getting into the tree node
Raise error if length of feature_names does not match
n_features_ in the decision_tree

## export_graphviz#try/assign:ranks {lead}
The depth of each node for plotting with 'leaf' option

## export_graphviz#try/assign:colors {lead}
The colors to render each node with

## export_graphviz#try/call:out_file.write~2 {lead}
Specify node aesthetics

## export_graphviz#try/if:leaves_parallel~1 {lead}
Specify graph & edge aesthetics

## export_graphviz#try/call:recurse {lead}
Now recurse the tree and add node & edge attributes

## export_graphviz#try/if:leaves_parallel~2 {lead}
If required, draw leaf nodes at same depth as each other
