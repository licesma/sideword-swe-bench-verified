---
style: numpy
---

## <module> {doc}

=================
Custom box styles
=================

This example demonstrates the implementation of a custom `.BoxStyle`.
Custom `.ConnectionStyle`\s and `.ArrowStyle`\s can be similarly defined.


## custom_box_style {lead}
\##############################################################################
Custom box styles can be implemented as a function that takes arguments
specifying both a rectangular box and the amount of "mutation", and
returns the "mutated" path.  The specific signature is the one of
``custom_box_style`` below.

Here, we return a new path which adds an "arrow" shape on the left of the
box.

The custom box style can then be used by passing
``bbox=dict(boxstyle=custom_box_style, ...)`` to `.Axes.text`.

## custom_box_style {doc}

    Given the location and size of the box, return the path of the box around
    it.

    Rotation is automatically taken care of.

    Parameters
    ----------
    x0, y0, width, height : float
        Box location and size.
    mutation_size : float
        Mutation reference scale, typically the text font size.
    

## custom_box_style#assign:mypad {lead}
padding

## custom_box_style#assign:width {lead}
width and height with padding added.

## custom_box_style#assign:x0, y0 {lead}
boundary of the padded box

## custom_box_style#return {lead}
return the new path

## MyStyle {lead}
\##############################################################################
Likewise, custom box styles can be implemented as classes that implement
``__call__``.

The classes can then be registered into the ``BoxStyle._style_list`` dict,
which allows specifying the box style as a string,
``bbox=dict(boxstyle="registered_name,param=value,...", ...)``.
Note that this registration relies on internal APIs and is therefore not
officially supported.

## MyStyle {doc}
A simple box.

## MyStyle.__init__ {doc}

        The arguments must be floats and have default values.

        Parameters
        ----------
        pad : float
            amount of padding
        

## MyStyle.__call__ {doc}

        Given the location and size of the box, return the path of the box
        around it.

        Rotation is automatically taken care of.

        Parameters
        ----------
        x0, y0, width, height : float
            Box location and size.
        mutation_size : float
            Reference scale for the mutation, typically the text font size.
        

## MyStyle.__call__#assign:pad {lead}
padding

## MyStyle.__call__#assign:width {lead}
width and height with padding added

## MyStyle.__call__#assign:x0, y0 {lead}
boundary of the padded box

## MyStyle.__call__#return {lead}
return the new path

## <module>#assign:BoxStyle._style_list["angled"] {trail}
Register the custom style.

## <module>#del:BoxStyle._style_list["angled"] {trail}
Unregister it.
