---
style: plain
---

## <module> {doc}
Elliptical geometrical entities.

Contains
* Ellipse
* Circle



## Ellipse.__eq__ {doc}
Is the other GeometryEntity the same as this ellipse?

## Ellipse._svg {doc}
Returns SVG ellipse element for the Ellipse.

        Parameters
        ==========

        scale_factor : float
            Multiplication factor for the SVG stroke-width.  Default is 1.
        fill_color : str, optional
            Hex string for fill color. Default is "#66cc99".
        

## Ellipse.bounds {doc}
Return a tuple (xmin, ymin, xmax, ymax) representing the bounding
        rectangle for the geometric figure.

        

## Ellipse.circumference#if:self.eccentricity == 1/return {lead}
degenerate

## Ellipse.circumference#if:self.eccentricity == 1/elif:self.eccentricity == 0/return {lead}
circle

## Ellipse.encloses_point#if:len(self.foci) == 2/assign:h1, h2 {lead}
if the combined distance from the foci to p (h1 + h2) is less
than the combined distance from the foci to the minor axis
(which is the same as the major axis length) then p is inside
the ellipse

## Ellipse.foci#assign:fd {lead}
calculate focus distance manually, since focus_distance calls this
routine

## Ellipse.foci#if:hr == self.minor/return {lead}
foci on the y-axis

## Ellipse.foci#if:hr == self.minor/elif:hr == self.major/return {lead}
foci on the x-axis

## Ellipse.intersection#assign:x {lead}
TODO: Replace solve with nonlinsolve, when nonlinsolve will be able to solve in real domain

## Ellipse.is_tangent#if:isinstance(o, Point2D)/elif:isinstance(o, Line2D)/return {lead}
might return None if it can't decide

## Ellipse.normal_lines#if:True {lead}
XXX change True to something like self.angle == 0 if the arbitrarily
rotated ellipse is introduced.
https://github.com/sympy/sympy/issues/2815)

## Ellipse.normal_lines#if:True/if:rv/return {lead}
at these special orientations of p either 1 or 2 normals
exist and we are done

## Ellipse.normal_lines#assign:x, y {lead}
find the 4 normal points and construct lines through them with
the corresponding slope

## Ellipse.normal_lines#assign:yis {lead}
TODO: Replace solve with solveset, when this line is tested

## Ellipse.normal_lines#if:len(xeq.free_symbols) == 1/try/assign:xsol {lead}
this is so much faster, it's worth a try

## Ellipse.normal_lines#if:len(xeq.free_symbols) == 1/try/except:(DomainError, PolynomialError, NotImplementedError)/assign:xsol {lead}
TODO: Replace solve with solveset, when these lines are tested

## Ellipse.random_point#if:seed is not None {lead}
get a random value in [-1, 1) corresponding to cos(t)
and confirm that it will test as being in the ellipse

## Ellipse.random_point#assign:r {lead}
simplify this now or else the Float will turn s into a Float

## Ellipse.rotate#raise:NotImplementedError {lead}
XXX see https://github.com/sympy/sympy/issues/2815 for general ellipes

## Ellipse.tangent_lines#if:p in self/else/assign:x, y {lead}
else p is outside the ellipse or we can't tell. In case of the
latter, the solutions returned will only be valid if
the point is not inside the ellipse; if it is, nan will result.

## Ellipse.tangent_lines#if:p in self/else/assign:tangent_points {lead}
TODO: Replace solve with solveset, when this line is tested

## Ellipse.tangent_lines#if:p in self/else/if:len(tangent_points) == 1 {lead}
handle horizontal and vertical tangent lines

## Ellipse.tangent_lines#if:p in self/else/return {lead}
others

## Ellipse.second_moment_of_area#assign:I_xx~2 {lead}
parallel axis theorem

## Ellipse.section_modulus#if:point is None/assign:x_min, y_min, x_max, y_max {lead}
taking x and y as maximum distances from centroid

## Ellipse.section_modulus#if:point is None/else/assign:point {lead}
taking x and y as distances of the given point from the center

## Circle.__new__#if:len(args) == 1 and isinstance(args[0], (Expr, Eq))/else/if:len(args) == 3/elif:len(args) == 2/assign:c {lead}
Assume (center, radius) pair

## Circle.__new__#if:len(args) == 1 and isinstance(args[0], (Expr, Eq))/else/if:len(args) == 3/elif:len(args) == 2/try {lead}
this will prohibit imaginary radius
