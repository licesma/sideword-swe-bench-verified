---
style: plain
---

## <module> {doc}

=============
SVG Histogram
=============

Demonstrate how to create an interactive histogram, in which bars
are hidden or shown by clicking on legend markers.

The interactivity is encoded in ecmascript (javascript) and inserted in
the SVG code in a post-processing step. To render the image, open it in
a web browser. SVG is supported in most web browsers used by Linux and
OSX users. Windows IE9 supports SVG, but earlier versions do not.

Notes
-----
The matplotlib backend lets us assign ids to each object. This is the
mechanism used here to relate matplotlib objects created in python and
the corresponding SVG constructs that are parsed in the second step.
While flexible, ids are cumbersome to use for large collection of
objects. Two mechanisms could be used to simplify things:

* systematic grouping of objects into SVG <g> tags,
* assigning classes to each SVG object according to its origin.

For example, instead of modifying the properties of each individual bar,
the bars from the `hist` function could either be grouped in
a PatchCollection, or be assigned a class="hist_##" attribute.

CSS could also be used more extensively to replace repetitive markup
throughout the generated SVG.

Author: david.huard@gmail.com



## <module>#call:ET.register_namespace {lead}
Apparently, this `register_namespace` method works only with
python 2.7 and up and is necessary to avoid garbling the XML name
space with ns0.

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## <module>#call:plt.figure {lead}
--- Create histogram, legend and title ---

## hist_patches {lead}
--- Add ids to the svg objects we'll modify

## <module>#for:i, t in enumerate(leg.get_patches())~1 {lead}
Set ids for the legend patches

## <module>#for:i, t in enumerate(leg.get_texts())~1 {lead}
Set ids for the text patches

## f {lead}
Save SVG in a fake file object.

## <module>#assign:tree, xmlid {lead}
Create XML tree from the SVG file.

## <module>#for:i, t in enumerate(leg.get_patches())~2 {lead~1}
--- Add interactivity ---

## <module>#for:i, t in enumerate(leg.get_patches())~2 {lead~2}
Add attributes to the patch objects.

## <module>#for:i, t in enumerate(leg.get_texts())~2 {lead}
Add attributes to the text objects.

## script {lead}
Create script defining the function `toggle_hist`.
We create a global variable `container` that stores the patches id
belonging to each histogram. Then a function "toggle_element" sets the
visibility attribute of all patches of each histogram and the opacity
of the marker itself.

## css {lead}
Add a transition effect

## <module>#call:tree.insert {lead}
Insert the script and save to file.
