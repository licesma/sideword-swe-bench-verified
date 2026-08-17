---
style: plain
---

## <module> {doc}

This module can be used to solve 2D beam bending problems with
singularity functions in mechanics.


## Beam.__init__ {doc}
Initializes the class.

        Parameters
        ==========

        length : Sympifyable
            A Symbol or value representing the Beam's length.

        elastic_modulus : Sympifyable
            A SymPy expression representing the Beam's Modulus of Elasticity.
            It is a measure of the stiffness of the Beam material. It can
            also be a continuous function of position along the beam.

        second_moment : Sympifyable or Geometry object
            Describes the cross-section of the beam via a SymPy expression
            representing the Beam's second moment of area. It is a geometrical
            property of an area which reflects how its points are distributed
            with respect to its neutral axis. It can also be a continuous
            function of position along the beam. Alternatively ``second_moment``
            can be a shape object such as a ``Polygon`` from the geometry module
            representing the shape of the cross-section of the beam. In such cases,
            it is assumed that the x-axis of the shape object is aligned with the
            bending axis of the beam. The second moment of area will be computed
            from the shape object internally.

        area : Symbol/float
            Represents the cross-section area of beam

        variable : Symbol, optional
            A Symbol object that will be used as the variable along the beam
            while representing the load, shear, moment, slope and deflection
            curve. By default, it is set to ``Symbol('x')``.

        base_char : String, optional
            A String that will be used as base character to generate sequential
            symbols for integration constants in cases where boundary conditions
            are not sufficient to solve them.
        

## Beam._original_load {lead}
_original_load is a copy of _load equations with unsubstituted reaction
forces. It is used for calculating reaction forces in case of I.L.D.

## Beam.reaction_loads {doc}
 Returns the reaction forces in a dictionary.

## Beam.ild_shear {doc}
 Returns the I.L.D. shear equation.

## Beam.ild_reactions {doc}
 Returns the I.L.D. reaction forces in a dictionary.

## Beam.ild_moment {doc}
 Returns the I.L.D. moment equation.

## Beam.length~1 {doc}
Length of the Beam.

## Beam.area~1 {doc}
Cross-sectional area of the Beam. 

## Beam.elastic_modulus~1 {doc}
Young's Modulus of the Beam. 

## Beam.second_moment~1 {doc}
Second moment of area of the Beam. 

## Beam.cross_section~1 {doc}
Cross-section of the beam

## Beam.apply_load#if:end/call:self._handle_end {lead}
load has an end point within the length of the beam.

## Beam.remove_load#if:end/call:self._handle_end {lead}
load has an end point within the length of the beam.

## Beam._handle_end {doc}

        This functions handles the optional `end` value in the
        `apply_load` and `remove_load` functions. When the value
        of end is not NULL, this function will be executed.
        

## Beam._handle_end#assign:f {lead}
NOTE : A Taylor series can be used to define the summation of
singularity functions that subtract from the load past the end
point such that it evaluates to zero past 'end'.

## Beam._handle_end#if:type == "apply"/for:i in range(0, order + 1) {lead}
iterating for "apply_load" method

## Beam._handle_end#if:type == "apply"/elif:type == "remove"/for:i in range(0, order + 1) {lead}
iterating for "remove_load" method

## Beam._solve_hinge_beams#assign:load_1~1 {trail}
Load equation on first segment of composite beam

## Beam._solve_hinge_beams#assign:load_2~1 {trail}
Load equation on second segment of composite beam

## Beam._solve_hinge_beams#for:load in self.applied_loads {lead}
Distributing load on both segments

## Beam._solve_hinge_beams#assign:h/arg:'h' {trail}
Force due to hinge

## Beam._solve_hinge_beams#call:eq.append~5/arg:def_1.subs(x, l) - def_2.subs(x, 0) {trail}
Deflection of both the segments at hinge would be equal

## Beam._solve_hinge_beams#assign:slope_1~2 {lead}
Substituting constants and reactional load and moments with their corresponding values

## Beam.max_shear_force {doc}
Returns maximum Shear force and its coordinate
        in the Beam object.

## Beam.max_shear_force#assign:singularity~1 {trail}
Points at which shear function changes

## Beam.max_shear_force#for:term in terms/if:isinstance(term, Mul)/assign:term {trail}
SingularityFunction in the term

## Beam.max_shear_force#assign:intervals {trail}
List of Intervals with discrete value of shear force

## Beam.max_shear_force#assign:shear_values~1 {trail}
List of values of shear force in each interval

## Beam.max_shear_force#for:i, s in enumerate(singularity)/try/except:NotImplementedError {lead}
If shear force in a particular Interval has zero or constant
slope, then above block gives NotImplementedError as
solve can't represent Interval solutions.

## Beam.max_shear_force#for:i, s in enumerate(singularity)/try/except:NotImplementedError/if:shear_curve.subs(x, (singularity[i-1] + s)/2) == (initial_shear + final_shear)/2 and initial_shear != final_shear {lead}
If shear_curve has a constant slope(it is a line).

## Beam.max_shear_force#for:i, s in enumerate(singularity)/try/except:NotImplementedError/if:shear_curve.subs(x, (singularity[i-1] + s)/2) == (initial_shear + final_shear)/2 and initial_shear != final_shear/else {trail}
shear_curve has same value in whole Interval

## Beam.max_bmoment {doc}
Returns maximum Shear force and its coordinate
        in the Beam object.

## Beam.max_bmoment#assign:singularity~1 {trail}
Points at which bending moment changes

## Beam.max_bmoment#for:term in terms/if:isinstance(term, Mul)/assign:term {trail}
SingularityFunction in the term

## Beam.max_bmoment#assign:intervals {trail}
List of Intervals with discrete value of bending moment

## Beam.max_bmoment#assign:moment_values~1 {trail}
List of values of bending moment in each interval

## Beam.max_bmoment#for:i, s in enumerate(singularity)/try/except:NotImplementedError {lead}
If bending moment in a particular Interval has zero or constant
slope, then above block gives NotImplementedError as solve
can't represent Interval solutions.

## Beam.max_bmoment#for:i, s in enumerate(singularity)/try/except:NotImplementedError/if:bending_curve.subs(x, (singularity[i-1] + s)/2) == (initial_moment + final_moment)/2 and initial_moment != final_moment {lead}
If bending_curve has a constant slope(it is a line).

## Beam.max_bmoment#for:i, s in enumerate(singularity)/try/except:NotImplementedError/if:bending_curve.subs(x, (singularity[i-1] + s)/2) == (initial_moment + final_moment)/2 and initial_moment != final_moment/else {trail}
bending_curve has same value in whole Interval

## Beam.point_cflexure#assign:moment_curve {lead}
To restrict the range within length of the Beam

## Beam.deflection#if:not self._boundary_conditions['deflection'] and not self._boundary_conditions['slope']/elif:not self._boundary_conditions['slope'] and self._boundary_conditions['deflection']/assign:C3, C4/arg:base_char + '3:5' {trail}
Integration constants

## Beam.max_deflection {doc}

        Returns point of max deflection and its corresponding deflection value
        in a Beam object.
        

## Beam.max_deflection#assign:slope_curve {lead}
To restrict the range within length of the Beam

## Beam.shear_stress {doc}

        Returns an expression representing the Shear Stress
        curve of the Beam object.
        

## Beam.plot_shear_stress#return {lead}
Returns Plot of Shear Stress

## Beam._solve_for_ild_equations {doc}


        Helper function for I.L.D. It takes the unsubstituted
        copy of the load equation and uses it to calculate shear force and bending
        moment equations.
        

## Beam.solve_for_ild_reactions#assign:self._ild_reactions {lead}
Determining the equations and solving them.

## Beam.draw#if:isinstance(self.length, Expr) {lead}
checking whether length is an expression in terms of any Symbol.

## Beam.draw#if:isinstance(self.length, Expr)/assign:l~2 {lead}
assigning every Symbol a default value of 10

## Beam._draw_load#assign:load_eq {trail}
For positive valued higher order loads

## Beam._draw_load#assign:load_eq1 {trail}
For negative valued higher order loads

## Beam._draw_load#assign:plus {trail}
For positive valued higher order loads

## Beam._draw_load#assign:minus {trail}
For negative valued higher order loads

## Beam._draw_load#for:load in loads/if:l {lead}
check if the position of load is in terms of the beam length.

## Beam._draw_load#for:load in loads/if:load[2] == -1 {lead}
point loads

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] == -2 {lead}
moment loads

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0 {lead}
higher order loads

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0/assign:value, start, order, end {lead}
`fill` will be assigned only when higher order loads are present

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0/if:value>0 {lead}
Positive loads have their seperate equations

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0/if:value>0/if:pictorial~1 {lead}
if pictorial is True we remake the load equation again with
some constant magnitude values.

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0/if:value>0/if:pictorial~2/if:isinstance(scaled_load, Add)/else/assign:load_args {lead}
when the load equation consists of only a single term

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0/if:value>0/assign:expr {lead}
filling higher order loads with colour

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0/if:value>0/else {lead}
For loads with negative value

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0/if:value>0/else/if:pictorial~1 {lead}
if pictorial is True we remake the load equation again with
some constant magnitude values.

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0/if:value>0/else/if:pictorial~2/if:isinstance(scaled_load1, Add)/else/assign:load_args1 {lead}
when the load equation consists of only a single term

## Beam._draw_load#for:load in loads/if:load[2] == -1/elif:load[2] >= 0/if:value>0/else/assign:expr {lead}
filling higher order loads with colour

## Beam3D.__init__ {doc}
Initializes the class.

        Parameters
        ==========
        length : Sympifyable
            A Symbol or value representing the Beam's length.
        elastic_modulus : Sympifyable
            A SymPy expression representing the Beam's Modulus of Elasticity.
            It is a measure of the stiffness of the Beam material.
        shear_modulus : Sympifyable
            A SymPy expression representing the Beam's Modulus of rigidity.
            It is a measure of rigidity of the Beam material.
        second_moment : Sympifyable or list
            A list of two elements having SymPy expression representing the
            Beam's Second moment of area. First value represent Second moment
            across y-axis and second across z-axis.
            Single SymPy expression can be passed if both values are same
        area : Sympifyable
            A SymPy expression representing the Beam's cross-sectional area
            in a plane prependicular to length of the Beam.
        variable : Symbol, optional
            A Symbol object that will be used as the variable along the beam
            while representing the load, shear, moment, slope and deflection
            curve. By default, it is set to ``Symbol('x')``.
        

## Beam3D.shear_modulus~1 {doc}
Young's Modulus of the Beam. 

## Beam3D.second_moment~1 {doc}
Second moment of area of the Beam. 

## Beam3D.area~1 {doc}
Cross-sectional area of the Beam. 

## Beam3D.load_vector {doc}

        Returns a three element list representing the load vector.
        

## Beam3D.moment_load_vector {doc}

        Returns a three element list representing moment loads on Beam.
        

## Beam3D.apply_load {doc}

        This method adds up the force load to a particular beam object.

        Parameters
        ==========
        value : Sympifyable
            The magnitude of an applied load.
        dir : String
            Axis along which load is applied.
        order : Integer
            The order of the applied load.
            - For point loads, order=-1
            - For constant distributed load, order=0
            - For ramp loads, order=1
            - For parabolic ramp loads, order=2
            - ... so on.
        

## Beam3D.apply_moment_load {doc}

        This method adds up the moment loads to a particular beam object.

        Parameters
        ==========
        value : Sympifyable
            The magnitude of an applied moment.
        dir : String
            Axis along which moment is applied.
        order : Integer
            The order of the applied load.
            - For point moments, order=-2
            - For constant distributed moment, order=-1
            - For ramp moments, order=0
            - For parabolic ramp moments, order=1
            - ... so on.
        

## Beam3D.solve_for_reaction_loads#for:i in range(3)/for:key in sol_dict {lead}
Check if any of the evaluated rection exists in another direction
and if it exists then it should have same value.

## Beam3D.shear_force {doc}

        Returns a list of three expressions which represents the shear force
        curve of the Beam object along all three axes.
        

## Beam3D.axial_force {doc}

        Returns expression of Axial shear force present inside the Beam object.
        

## Beam3D.shear_stress {doc}

        Returns a list of three expressions which represents the shear stress
        curve of the Beam object along all three axes.
        

## Beam3D.axial_stress {doc}

        Returns expression of Axial stress present inside the Beam object.
        

## Beam3D.bending_moment {doc}

        Returns a list of three expressions which represents the bending moment
        curve of the Beam object along all three axes.
        

## Beam3D.torsional_moment {doc}

        Returns expression of Torsional moment present inside the Beam object.
        

## Beam3D.solve_slope_deflection#assign:eq {lead}
Finding deflection along x-axis(and corresponding slope value by differentiating it)
Equation used: Derivative(E*A*Derivative(def_x(x), x), x) + load_x = 0

## Beam3D.solve_slope_deflection#assign:C1 {lead}
Solving constants originated from dsolve

## Beam3D.solve_slope_deflection#assign:C_i {lead}
Finding deflection along y-axis and slope across z-axis. System of equation involved:
1: Derivative(E*I_z*Derivative(theta_z(x), x), x) + G*A*(Derivative(defl_y(x), x) - theta_z(x)) + moment_z = 0
2: Derivative(G*A*(Derivative(defl_y(x), x) - theta_z(x)), x) + load_y = 0

## Beam3D.solve_slope_deflection#assign:eq1~1 {lead}
Substitute value of `G*A*(Derivative(defl_y(x), x) - theta_z(x))` from (2) in (1)

## Beam3D.solve_slope_deflection#assign:constants~2 {lead}
Solve for constants originated from using dsolve on eq1

## Beam3D.solve_slope_deflection#assign:eq2~1 {lead}
Put value of slope obtained back in (2) to solve for `C_i` and find deflection across y-axis

## Beam3D.solve_slope_deflection#assign:constants~3 {lead}
Solve for constants originated from using dsolve on eq2

## Beam3D.solve_slope_deflection#assign:eq1~2 {lead~1}
Finding deflection along z-axis and slope across y-axis. System of equation involved:
1: Derivative(E*I_y*Derivative(theta_y(x), x), x) - G*A*(Derivative(defl_z(x), x) + theta_y(x)) + moment_y = 0
2: Derivative(G*A*(Derivative(defl_z(x), x) + theta_y(x)), x) + load_z = 0

## Beam3D.solve_slope_deflection#assign:eq1~2 {lead~2}
Substitute value of `G*A*(Derivative(defl_y(x), x) + theta_z(x))` from (2) in (1)

## Beam3D.solve_slope_deflection#assign:constants~4 {lead}
Solve for constants originated from using dsolve on eq1

## Beam3D.solve_slope_deflection#assign:eq2~2 {lead}
Put value of slope obtained back in (2) to solve for `C_i` and find deflection across z-axis

## Beam3D.solve_slope_deflection#assign:constants~5 {lead}
Solve for constants originated from using dsolve on eq2

## Beam3D.slope {doc}

        Returns a three element list representing slope of deflection curve
        along all the three axes.
        

## Beam3D.deflection {doc}

        Returns a three element list representing deflection curve along all
        the three axes.
        

## Beam3D.plot_shear_force#if:dir == "x" {lead}
For shear force along x direction

## Beam3D.plot_shear_force#if:dir == "x"/elif:dir == "y" {lead}
For shear force along y direction

## Beam3D.plot_shear_force#if:dir == "x"/elif:dir == "z" {lead}
For shear force along z direction

## Beam3D.plot_shear_force#if:dir == "x"/else {lead}
For shear force along all direction

## Beam3D.plot_bending_moment#if:dir == "x" {lead}
For bending moment along x direction

## Beam3D.plot_bending_moment#if:dir == "x"/elif:dir == "y" {lead}
For bending moment along y direction

## Beam3D.plot_bending_moment#if:dir == "x"/elif:dir == "z" {lead}
For bending moment along z direction

## Beam3D.plot_bending_moment#if:dir == "x"/else {lead}
For bending moment along all direction

## Beam3D.plot_slope#if:dir == "x" {lead}
For Slope along x direction

## Beam3D.plot_slope#if:dir == "x"/elif:dir == "y" {lead}
For Slope along y direction

## Beam3D.plot_slope#if:dir == "x"/elif:dir == "z" {lead}
For Slope along z direction

## Beam3D.plot_slope#if:dir == "x"/else {lead}
For Slope along all direction

## Beam3D.plot_deflection#if:dir == "x" {lead}
For deflection along x direction

## Beam3D.plot_deflection#if:dir == "x"/elif:dir == "y" {lead}
For deflection along y direction

## Beam3D.plot_deflection#if:dir == "x"/elif:dir == "z" {lead}
For deflection along z direction

## Beam3D.plot_deflection#if:dir == "x"/else {lead}
For deflection along all direction

## Beam3D.plot_shear_stress#if:dir == "x" {lead}
For shear stress along x direction

## Beam3D.plot_shear_stress#if:dir == "x"/elif:dir == "y" {lead}
For shear stress along y direction

## Beam3D.plot_shear_stress#if:dir == "x"/elif:dir == "z" {lead}
For shear stress along z direction

## Beam3D.plot_shear_stress#if:dir == "x"/else {lead}
For shear stress along all direction

## Beam3D._max_shear_force {doc}

        Helper function for max_shear_force().
        

## Beam3D._max_shear_force#assign:load_curve {lead}
To restrict the range within length of the Beam

## Beam3D._max_bending_moment {doc}

        Helper function for max_bending_moment().
        

## Beam3D._max_bending_moment#assign:shear_curve {lead}
To restrict the range within length of the Beam

## Beam3D._max_deflection {doc}

        Helper function for max_Deflection()
        

## Beam3D._max_deflection#assign:slope_curve {lead}
To restrict the range within length of the Beam
