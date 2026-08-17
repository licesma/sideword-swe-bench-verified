---
style: plain
---

## <module> {doc}

=================
Custom Boxstyle02
=================



## MyStyle {lead}
we may derive from matplotlib.patches.BoxStyle._Base class.
You need to override transmute method in this case.

## MyStyle {doc}

    A simple box.
    

## MyStyle.__init__ {doc}

        The arguments need to be floating numbers and need to have
        default values.

         *pad*
            amount of padding
        

## MyStyle.transmute {doc}

        Given the location and size of the box, return the path of
        the box around it.

         - *x0*, *y0*, *width*, *height* : location and size of the box
         - *mutation_size* : a reference scale for the mutation.

        Often, the *mutation_size* is the font size of the text.
        You don't need to worry about the rotation as it is
        automatically taken care of.
        

## MyStyle.transmute#assign:pad {lead}
padding

## MyStyle.transmute#assign:width, height {lead}
width and height with padding added.

## MyStyle.transmute#assign:x0, y0 {lead}
boundary of the padded box

## <module>#assign:BoxStyle._style_list["angled"] {lead}
register the custom style
