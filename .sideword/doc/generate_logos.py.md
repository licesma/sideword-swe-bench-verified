---
style: plain
---

## <module> {doc}

This script creates logos of different formats from the source "sympy.svg"

Requirements:
    rsvg-convert    - for converting to *.png format
                    (librsvg2-bin deb package)
    imagemagick     - for converting to *.ico favicon format


## svg_sizes {lead}
those are the options for resizing versions without tail or text

## versions {lead}
The list of identifiers of various versions

## convert_to_ico#call:convert_to_png {lead}
firstly prepare *.png files, which will be embedded
into the *.ico files.

## convert_to_ico#for:ver in svgs/assign:pngs {lead}
calculate the list of *.png files

## convert_to_ico#for:ver in svgs/assign:fn_out~1 {lead}
convert them to *.ico

## searchElementById {doc}

    Search element by id in all the children and descendants of node.

    id is lower case, not ID which is usually used for getElementById
    
