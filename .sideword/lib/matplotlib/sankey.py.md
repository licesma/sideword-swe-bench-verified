---
style: numpy
---

## <module> {doc}

Module for creating Sankey diagrams using Matplotlib.


## RIGHT {lead}
Angles [deg/90]

## DOWN {lead}
LEFT = 2

## Sankey {doc}

    Sankey diagram.

      Sankey diagrams are a specific type of flow diagram, in which
      the width of the arrows is shown proportionally to the flow
      quantity.  They are typically used to visualize energy or
      material or cost transfers between processes.
      `Wikipedia (6/1/2011) <https://en.wikipedia.org/wiki/Sankey_diagram>`_

    

## Sankey.__init__ {doc}

        Create a new Sankey instance.

        Optional keyword arguments:

          ===============   ===================================================
          Field             Description
          ===============   ===================================================
          *ax*              axes onto which the data should be plotted
                            If *ax* isn't provided, new axes will be created.
          *scale*           scaling factor for the flows
                            *scale* sizes the width of the paths in order to
                            maintain proper layout.  The same scale is applied
                            to all subdiagrams.  The value should be chosen
                            such that the product of the scale and the sum of
                            the inputs is approximately 1.0 (and the product of
                            the scale and the sum of the outputs is
                            approximately -1.0).
          *unit*            string representing the physical unit associated
                            with the flow quantities
                            If *unit* is None, then none of the quantities are
                            labeled.
          *format*          a Python number formatting string to be used in
                            labeling the flow as a quantity (i.e., a number
                            times a unit, where the unit is given)
          *gap*             space between paths that break in/break away
                            to/from the top or bottom
          *radius*          inner radius of the vertical paths
          *shoulder*        size of the shoulders of output arrowS
          *offset*          text offset (from the dip or tip of the arrow)
          *head_angle*      angle of the arrow heads (and negative of the angle
                            of the tails) [deg]
          *margin*          minimum space between Sankey outlines and the edge
                            of the plot area
          *tolerance*       acceptable maximum of the magnitude of the sum of
                            flows
                            The magnitude of the sum of connected flows cannot
                            be greater than *tolerance*.
          ===============   ===================================================

        The optional arguments listed above are applied to all subdiagrams so
        that there is consistent alignment and formatting.

        If :class:`Sankey` is instantiated with any keyword arguments other
        than those explicitly listed above (``**kwargs``), they will be passed
        to :meth:`add`, which will create the first subdiagram.

        In order to draw a complex Sankey diagram, create an instance of
        :class:`Sankey` by calling it without any kwargs::

            sankey = Sankey()

        Then add simple Sankey sub-diagrams::

            sankey.add() # 1
            sankey.add() # 2
            #...
            sankey.add() # n

        Finally, create the full diagram::

            sankey.finish()

        Or, instead, simply daisy-chain those calls::

            Sankey().add().add...  .add().finish()

        See Also
        --------
        Sankey.add
        Sankey.finish

        Examples
        --------

        .. plot:: gallery/specialty_plots/sankey_basics.py
        

## Sankey.__init__#if:gap < 0 {lead}
Check the arguments.

## Sankey.__init__#if:ax is None {lead}
Create axes if necessary.

## Sankey.ax {lead}
Store the inputs.

## Sankey.extent {lead}
Initialize the vertices of tight box around the diagram(s).

## Sankey.__init__#if:len(kwargs) {lead}
If there are any kwargs, create the first subdiagram.

## Sankey._arc {doc}

        Return the codes and vertices for a rotated, scaled, and translated
        90 degree arc.

        Optional keyword arguments:

          ===============   ==========================================
          Keyword           Description
          ===============   ==========================================
          *quadrant*        uses 0-based indexing (0, 1, 2, or 3)
          *cw*              if True, clockwise
          *center*          (x, y) tuple of the arc's center
          ===============   ==========================================
        

## Sankey._arc#assign:ARC_CODES {lead}
Note:  It would be possible to use matplotlib's transforms to rotate,
scale, and translate the arc, but since the angles are discrete,
it's just as easy and maybe more efficient to do it here.

## Sankey._arc#assign:ARC_VERTICES {lead}
Vertices of a cubic Bezier curve approximating a 90 deg arc
These can be determined by Path.arc(0,90).

## Sankey._arc#assign:ARC_VERTICES/arg:[[1.00000000e+00, 0.00000000e+00], [1.00000000e+00, 2.65114773e-01], [8.94571235e-01, 5.19642327e-01], [7.07106781e-01, 7.07106781e-01], [5.19642327e-01, 8.94571235e-01], [2.65114773e-01, 1.00000000e+00], [0.00000000e+00, 1.00000000e+00]]/item:[0.00000000e+00, 1.00000000e+00] {lead}
Insignificant
[6.12303177e-17, 1.00000000e+00]])

## Sankey._arc#if:quadrant == 0 or quadrant == 2/if:cw/else/assign:vertices/item:: {trail}
Swap x and y.

## Sankey._arc#if:quadrant == 0 or quadrant == 2/elif:quadrant == 1 or quadrant == 3/if:cw {lead}
Negate x.

## Sankey._arc#if:quadrant == 0 or quadrant == 2/elif:quadrant == 1 or quadrant == 3/if:cw/assign:vertices {lead}
Swap x and y.

## Sankey._arc#if:quadrant > 1/assign:radius {trail}
Rotate 180 deg.

## Sankey._add_input {doc}

        Add an input to a path and return its tip and label locations.
        

## Sankey._add_input#if:angle is None/else/assign:x, y {trail}
Use the last point as a reference.

## Sankey._add_input#if:angle is None/else/if:angle == RIGHT/else {trail}
Vertical

## Sankey._add_input#if:angle is None/else/if:angle == RIGHT/else/if:self.radius {lead}
Inner arc isn't needed if inner radius is zero

## Sankey._add_output {doc}

        Append an output to a path and return its tip and label locations.

        .. note:: *flow* is negative for an output.
        

## Sankey._add_output#if:angle is None/else/assign:x, y {trail}
Use the last point as a reference.

## Sankey._add_output#if:angle is None/else/if:angle == RIGHT/else {trail}
Vertical

## Sankey._add_output#if:angle is None/else/if:angle == RIGHT/else/if:self.radius {lead}
Inner arc isn't needed if inner radius is zero

## Sankey._revert {doc}

        A path is not simply reversible by path[::-1] since the code
        specifies an action to take from the **previous** point.
        

## Sankey._revert#return {post}
This might be more efficient, but it fails because 'tuple' object
doesn't support item assignment:
path[1] = path[1][-1:0:-1]
path[1][0] = first_action
path[2] = path[2][::-1]
return path

## Sankey.add {doc}

        Add a simple Sankey diagram with flows at the same hierarchical level.

        Parameters
        ----------
        patchlabel : str
            Label to be placed at the center of the diagram.
            Note that *label* (not *patchlabel*) can be passed as keyword
            argument to create an entry in the legend.

        flows : list of float
            Array of flow values.  By convention, inputs are positive and
            outputs are negative.

            Flows are placed along the top of the diagram from the inside out
            in order of their index within *flows*.  They are placed along the
            sides of the diagram from the top down and along the bottom from
            the outside in.

            If the sum of the inputs and outputs is
            nonzero, the discrepancy will appear as a cubic Bezier curve along
            the top and bottom edges of the trunk.

        orientations : list of {-1, 0, 1}
            List of orientations of the flows (or a single orientation to be
            used for all flows).  Valid values are 0 (inputs from
            the left, outputs to the right), 1 (from and to the top) or -1
            (from and to the bottom).

        labels : list of (str or None)
            List of labels for the flows (or a single label to be used for all
            flows).  Each label may be *None* (no label), or a labeling string.
            If an entry is a (possibly empty) string, then the quantity for the
            corresponding flow will be shown below the string.  However, if
            the *unit* of the main diagram is None, then quantities are never
            shown, regardless of the value of this argument.

        trunklength : float
            Length between the bases of the input and output groups (in
            data-space units).

        pathlengths : list of float
            List of lengths of the vertical arrows before break-in or after
            break-away.  If a single value is given, then it will be applied to
            the first (inside) paths on the top and bottom, and the length of
            all other arrows will be justified accordingly.  The *pathlengths*
            are not applied to the horizontal inputs and outputs.

        prior : int
            Index of the prior diagram to which this diagram should be
            connected.

        connect : (int, int)
            A (prior, this) tuple indexing the flow of the prior diagram and
            the flow of this diagram which should be connected.  If this is the
            first diagram or *prior* is *None*, *connect* will be ignored.

        rotation : float
            Angle of rotation of the diagram in degrees.  The interpretation of
            the *orientations* argument will be rotated accordingly (e.g., if
            *rotation* == 90, an *orientations* entry of 1 means to/from the
            left).  *rotation* is ignored if this diagram is connected to an
            existing one (using *prior* and *connect*).

        Returns
        -------
        Sankey
            The current `.Sankey` instance.

        Other Parameters
        ----------------
        **kwargs
           Additional keyword arguments set `matplotlib.patches.PathPatch`
           properties, listed below.  For example, one may want to use
           ``fill=False`` or ``label="A legend entry"``.

        %(Patch)s

        See Also
        --------
        Sankey.finish
        

## Sankey.add#if:flows is None {lead}
Check and preprocess the arguments.

## Sankey.add#assign:n {trail}
Number of flows

## Sankey.add#if:rotation is None/else/assign:rotation {lead}
In the code below, angles are expressed in deg/90.

## Sankey.add#assign:are_inputs {lead}
Determine if the flows are inputs.

## Sankey.add#assign:angles {lead}
Determine the angles of the arrows (before rotation).

## Sankey.add#for:i, (orient, is_input) in enumerate(zip(orientations, are_inputs))/if:orient == 1/if:is_input/elif:not is_input/assign:angles[i] {lead}
Be specific since is_input can be None.

## Sankey.add#if:np.iterable(pathlengths) {lead}
Justify the lengths of the paths.

## Sankey.add#if:np.iterable(pathlengths)/else {trail}
Make pathlengths into a list.

## Sankey.add#if:np.iterable(pathlengths)/else/for:i, (angle, is_input, flow) in enumerate(zip(angles, are_inputs, scaled_flows)) {lead}
Determine the lengths of the top-side arrows
from the middle outwards.

## Sankey.add#if:np.iterable(pathlengths)/else/for:i, (angle, is_input, flow) in enumerate(zip(angles, are_inputs, scaled_flows))/if:angle == DOWN and is_input/elif:angle == UP and not is_input/assign:urlength {trail}
Flow is negative for outputs.

## Sankey.add#if:np.iterable(pathlengths)/else/for:i, (angle, is_input, flow) in enumerate(reversed(list(zip( angles, are_inputs, scaled_flows)))) {lead}
Determine the lengths of the bottom-side arrows
from the middle outwards.

## Sankey.add#if:np.iterable(pathlengths)/else/assign:has_left_input {lead}
Determine the lengths of the left-side arrows
from the bottom upwards.

## Sankey.add#if:np.iterable(pathlengths)/else/assign:has_right_output {lead}
Determine the lengths of the right-side arrows
from the top downwards.

## Sankey.add#assign:urpath {lead}
Begin the subpaths, and smooth the transition if the sum of the flows
is nonzero.

## Sankey.add#assign:urpath/item:(Path.MOVETO, [(self.gap - trunklength / 2.0), gain / 2.0])/item:[(self.gap - trunklength / 2.0), gain / 2.0]/item:self.gap - trunklength / 2.0 {trail}
Upper right

## Sankey.add#assign:llpath/item:(Path.LINETO, [(trunklength / 2.0 - self.gap), loss / 2.0])/item:[(trunklength / 2.0 - self.gap), loss / 2.0]/item:trunklength / 2.0 - self.gap {trail}
Lower left

## Sankey.add#assign:lrpath/item:(Path.LINETO, [(trunklength / 2.0 - self.gap), loss / 2.0])/item:[(trunklength / 2.0 - self.gap), loss / 2.0]/item:trunklength / 2.0 - self.gap {trail}
Lower right

## Sankey.add#assign:ulpath/item:(Path.LINETO, [self.gap - trunklength / 2.0, gain / 2.0])/item:[self.gap - trunklength / 2.0, gain / 2.0]/item:self.gap - trunklength / 2.0 {trail}
Upper left

## Sankey.add#assign:tips {lead}
Add the subpaths and assign the locations of the tips and labels.

## Sankey.add#for:i, (angle, is_input, spec) in enumerate(zip( angles, are_inputs, list(zip(scaled_flows, pathlengths))))~1 {lead}
Add the top-side inputs and outputs from the middle outwards.

## Sankey.add#for:i, (angle, is_input, spec) in enumerate(reversed(list(zip( angles, are_inputs, list(zip(scaled_flows, pathlengths))))))~1 {lead}
Add the bottom-side inputs and outputs from the middle outwards.

## Sankey.add#assign:has_left_input {lead}
Add the left-side inputs from the bottom upwards.

## Sankey.add#for:i, (angle, is_input, spec) in enumerate(reversed(list(zip( angles, are_inputs, list(zip(scaled_flows, pathlengths))))))~2/if:angle == RIGHT and is_input/if:not has_left_input/if:llpath[-1][1][0] > ulpath[-1][1][0] {lead}
Make sure the lower path extends
at least as far as the upper one.

## Sankey.add#assign:has_right_output {lead}
Add the right-side outputs from the top downwards.

## Sankey.add#for:i, (angle, is_input, spec) in enumerate(zip( angles, are_inputs, list(zip(scaled_flows, pathlengths))))~2/if:angle == RIGHT and not is_input/if:not has_right_output/if:urpath[-1][1][0] < lrpath[-1][1][0] {lead}
Make sure the upper path extends
at least as far as the lower one.

## Sankey.add#if:not has_left_input {lead}
Trim any hanging vertices.

## Sankey.add#assign:path {lead}
Concatenate the subpaths in the correct order (clockwise from top).

## Sankey.add#assign:codes, vertices {lead}
Create a patch with the Sankey outline.

## Sankey.add#if:prior is None/if:rotation != 0 {trail}
By default, none of this is needed.

## Sankey.add#assign:texts {lead}
Add the path labels.

## Sankey.add#for:number, angle, label, location in zip(flows, angles, labels, label_locations) {post}
Text objects are placed even they are empty (as long as the magnitude
of the corresponding flow is larger than the tolerance) in case the
user wants to provide labels later.

## Sankey.add#assign:self.extent {lead}
Expand the size of the diagram if necessary.

## Sankey.add#assign:self.extent {post}
Include both vertices _and_ label locations in the extents; there are
where either could determine the margins (e.g., arrow shoulders).

## Sankey.add#call:self.diagrams.append {lead}
Add this diagram as a subdiagram.

## Sankey.add#return {lead}
Allow a daisy-chained call structure (see docstring for the class).

## Sankey.finish {doc}

        Adjust the axes and return a list of information about the Sankey
        subdiagram(s).

        Return value is a list of subdiagrams represented with the following
        fields:

          ===============   ===================================================
          Field             Description
          ===============   ===================================================
          *patch*           Sankey outline (an instance of
                            :class:`~matplotlib.patches.PathPatch`)
          *flows*           values of the flows (positive for input, negative
                            for output)
          *angles*          list of angles of the arrows [deg/90]
                            For example, if the diagram has not been rotated,
                            an input to the top side will have an angle of 3
                            (DOWN), and an output from the top side will have
                            an angle of 1 (UP).  If a flow has been skipped
                            (because its magnitude is less than *tolerance*),
                            then its angle will be *None*.
          *tips*            array in which each row is an [x, y] pair
                            indicating the positions of the tips (or "dips") of
                            the flow paths
                            If the magnitude of a flow is less the *tolerance*
                            for the instance of :class:`Sankey`, the flow is
                            skipped and its tip will be at the center of the
                            diagram.
          *text*            :class:`~matplotlib.text.Text` instance for the
                            label of the diagram
          *texts*           list of :class:`~matplotlib.text.Text` instances
                            for the labels of flows
          ===============   ===================================================

        See Also
        --------
        Sankey.add
        
