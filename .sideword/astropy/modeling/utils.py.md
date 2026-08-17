---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

This module provides utility functions for the models package


## ExpressionTree.__init__#if:right is not None and left is right {lead}
Two subtrees can't be the same *object* or else traverse_postorder
breaks, so we just always copy the right subtree to subvert that.

## ExpressionTree.__getstate__#return {lead}
For some reason the default pickle protocol on Python 2 does not just
do this.  On Python 3 it's not a problem.

## ExpressionTree.inputs_map {doc}

        Map the names of the inputs to this ExpressionTree to the inputs to the leaf models.
        

## ExpressionTree.inputs_map#if:not isinstance(self.value, str) {trail}
If we don't have an operator the mapping is trivial

## ExpressionTree.inputs_map#if:not isinstance(self.value, str)/elif:self.value == '&'/for:i, inp in enumerate(self.inputs)/if:i < len(self.left.inputs) {trail}
Get from left

## ExpressionTree.inputs_map#if:not isinstance(self.value, str)/elif:self.value == '&'/for:i, inp in enumerate(self.inputs)/if:i < len(self.left.inputs)/else {trail}
Get from right

## ExpressionTree.outputs_map {doc}

        Map the names of the outputs to this ExpressionTree to the outputs to the leaf models.
        

## ExpressionTree.outputs_map#if:not isinstance(self.value, str) {trail}
If we don't have an operator the mapping is trivial

## ExpressionTree.outputs_map#if:not isinstance(self.value, str)/elif:self.value == '&'/for:i, out in enumerate(self.outputs)/if:i < len(self.left.outputs) {trail}
Get from left

## ExpressionTree.outputs_map#if:not isinstance(self.value, str)/elif:self.value == '&'/for:i, out in enumerate(self.outputs)/if:i < len(self.left.outputs)/else {trail}
Get from right

## ExpressionTree.evaluate {doc}
Evaluate the expression represented by this tree.

        ``Operators`` should be a dictionary mapping operator names ('tensor',
        'product', etc.) to a function that implements that operator for the
        correct number of operands.

        If given, ``getter`` is a function evaluated on each *leaf* node's
        value before applying the operator between them.  This could be used,
        for example, to operate on an attribute of the node values rather than
        directly on the node values.  The ``getter`` is passed both the index
        of the leaf (a count starting at 0 that is incremented after each leaf
        is found) and the leaf node itself.

        The ``start`` and ``stop`` arguments allow evaluating a sub-expression
        within the expression tree.

        TODO: Document this better.
        

## ExpressionTree.evaluate#for:node in self.traverse_postorder()/if:node.isleaf/call:stack.append {lead}
For a "tree" containing just a single operator at the root
Also push the index of this leaf onto the stack, which will
prove useful for evaluating subexpressions

## ExpressionTree.evaluate#for:node in self.traverse_postorder()/if:node.isleaf/else/if:len(stack) < 2/continue {lead}
Skip this operator if there are not enough operands on
the stack; this can happen if some operands were skipped
when evaluating a sub-expression

## ExpressionTree.evaluate#for:node in self.traverse_postorder()/if:node.isleaf/else/for:operand in (left, right)/if:operand[-1] == -1 {lead}
idx is the leaf index; -1 if not a leaf node

## ExpressionTree.evaluate#for:node in self.traverse_postorder()/if:node.isleaf/else/if:len(operands) == 2/assign:left, right {lead}
evaluate the operator with the given operands and place
the result on the stack (with -1 for the "leaf index"
since this result is not a leaf node

## ExpressionTree.evaluate#for:node in self.traverse_postorder()/if:node.isleaf/else/if:len(operands) == 2/elif:len(operands) == 0/call:stack.append {lead}
Just push the left one back on the stack
TODO: Explain and/or refactor this better
This is here because even if both operands were "skipped"
due to being outside the (start, stop) range, we've only
skipped one operator.  But there should be at least 2
operators involving these operands, so we push the one
from the left back onto the stack so that the next
operator will be skipped as well.  Should probably come
up with an easier to follow way to write this algorithm

## ExpressionTree.evaluate#for:node in self.traverse_postorder()/if:node.isleaf/else/if:len(operands) == 2/else/call:stack.extend {lead}
one or more of the operands was not included in the
sub-expression slice, so don't evaluate the operator;
instead place left over operands (if any) back on the
stack for later use

## ExpressionTree.copy#param:self {post}
Hopefully this won't blow the stack for any practical case; if such a
case arises that this won't work then I suppose we can find an
iterative approach.

## AliasDict.__iter__ {doc}

        First iterates over keys from the parent dict (if the aliased keys are
        present in the parent), followed by any keys in the local store.
        

## AliasDict.__len__#return {lead}
TODO:
This could be done more efficiently, but at present the use case for
it is narrow if non-existent.

## AliasDict.__repr__#assign:store_copy {lead}
repr() just like any other dict--this should look transparent

## _BoundingBox {doc}

    Base class for models with custom bounding box templates (methods that
    return an actual bounding box tuple given some adjustable parameters--see
    for example `~astropy.modeling.models.Gaussian1D.bounding_box`).

    On these classes the ``bounding_box`` property still returns a `tuple`
    giving the default bounding box for that instance of the model.  But that
    tuple may also be a subclass of this class that is callable, and allows
    a new tuple to be returned using a user-supplied value for any adjustable
    parameters to the bounding box.
    

## _BoundingBox.__new__#if:_model is not None/assign:self._model {lead}
Bind this _BoundingBox (most likely a subclass) to a Model
instance so that its __call__ can access the model

## _BoundingBox.validate {doc}

        Validate a given bounding box sequence against the given model (which
        may be either a subclass of `~astropy.modeling.Model` or an instance
        thereof, so long as the ``.inputs`` attribute is defined.

        Currently this just checks that the bounding_box is either a 2-tuple
        of lower and upper bounds for 1-D models, or an N-tuple of 2-tuples
        for N-D models.

        This also returns a normalized version of the bounding_box input to
        ensure it is always an N-tuple (even for the 1-D case).
        

## poly_map_domain {doc}

    Map domain into window by shifting and scaling.

    Parameters
    ----------
    oldx : array
          original coordinates
    domain : list or tuple of length 2
          function domain
    window : list or tuple of length 2
          range into which to map the domain
    

## comb {doc}

    The number of combinations of N things taken k at a time.

    Parameters
    ----------
    N : int, array
        Number of things.
    k : int, array
        Number of elements taken.

    

## array_repr_oneline {doc}

    Represents a multi-dimensional Numpy array flattened onto a single line.
    

## combine_labels {doc}

    For use with the join operator &: Combine left input/output labels with
    right input/output labels.

    If none of the labels conflict then this just returns a sum of tuples.
    However if *any* of the labels conflict, this appends '0' to the left-hand
    labels and '1' to the right-hand labels so there is no ambiguity).
    

## ellipse_extent {doc}

    Calculates the extent of a box encapsulating a rotated 2D ellipse.

    Parameters
    ----------
    a : float or `~astropy.units.Quantity`
        Major axis.
    b : float or `~astropy.units.Quantity`
        Minor axis.
    theta : float or `~astropy.units.Quantity`
        Rotation angle. If given as a floating-point value, it is assumed to be
        in radians.

    Returns
    -------
    offsets : tuple
        The absolute value of the offset distances from the ellipse center that
        define its bounding box region, ``(dx, dy)``.

    Examples
    --------
    .. plot::
        :include-source:

        import numpy as np
        import matplotlib.pyplot as plt
        from astropy.modeling.models import Ellipse2D
        from astropy.modeling.utils import ellipse_extent, render_model

        amplitude = 1
        x0 = 50
        y0 = 50
        a = 30
        b = 10
        theta = np.pi/4

        model = Ellipse2D(amplitude, x0, y0, a, b, theta)

        dx, dy = ellipse_extent(a, b, theta)

        limits = [x0 - dx, x0 + dx, y0 - dy, y0 + dy]

        model.bounding_box = limits

        image = render_model(model)

        plt.imshow(image, cmap='binary', interpolation='nearest', alpha=.5,
                  extent = limits)
        plt.show()
    

## get_inputs_and_params {doc}

    Given a callable, determine the input variables and the
    parameters.

    Parameters
    ----------
    func : callable

    Returns
    -------
    inputs, params : tuple
        Each entry is a list of inspect.Parameter objects
    

## _combine_equivalency_dict#assign:eq {lead}
Given two dictionaries that give equivalencies for a set of keys, for
example input value names, return a dictionary that includes all the
equivalencies

## _to_radian {doc}
 Convert ``value`` to radian. 

## _to_orig_unit {doc}
 Convert value with ``raw_unit`` to ``orig_unit``. 
