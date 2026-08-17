---
style: plain
---

## <module> {doc}

========================================================================
Transforming positions and velocities to and from a Galactocentric frame
========================================================================

This document shows a few examples of how to use and customize the
`~astropy.coordinates.Galactocentric` frame to transform Heliocentric sky
positions, distance, proper motions, and radial velocities to a Galactocentric,
Cartesian frame, and the same in reverse.

The main configurable parameters of the `~astropy.coordinates.Galactocentric`
frame control the position and velocity of the solar system barycenter within
the Galaxy. These are specified by setting the ICRS coordinates of the
Galactic center, the distance to the Galactic center (the sun-galactic center
line is always assumed to be the x-axis of the Galactocentric frame), and the
Cartesian 3-velocity of the sun in the Galactocentric frame. We'll first
demonstrate how to customize these values, then show how to set the solar motion
instead by inputting the proper motion of Sgr A*.

Note that, for brevity, we may refer to the solar system barycenter as just "the
sun" in the examples below.


*By: Adrian Price-Whelan*

*License: BSD*




## <module>#import:matplotlib.pyplot {lead}
\#############################################################################
Make `print` work the same in all versions of Python, set up numpy,
matplotlib, and use a nicer set of plot parameters:

## <module>#import:astropy.coordinates {lead}
\#############################################################################
Import the necessary astropy subpackages

## c1 {lead}
\#############################################################################
Let's first define a barycentric coordinate and velocity in the ICRS frame.
We'll use the data for the star HD 39881 from the `Simbad
<https://simbad.u-strasbg.fr/simbad/>`_ database:

## gc1 {lead}
\#############################################################################
This is a high proper-motion star; suppose we'd like to transform its position
and velocity to a Galactocentric frame to see if it has a large 3D velocity
as well. To use the Astropy default solar position and motion parameters, we
can simply do:

## <module>#call:print~1 {lead}
\#############################################################################
From here, we can access the components of the resulting
`~astropy.coordinates.Galactocentric` instance to see the 3D Cartesian
velocity components:

## v_sun {lead}
\#############################################################################
The default parameters for the `~astropy.coordinates.Galactocentric` frame
are detailed in the linked documentation, but we can modify the most commonly
changes values using the keywords ``galcen_distance``, ``galcen_v_sun``, and
``z_sun`` which set the sun-Galactic center distance, the 3D velocity vector
of the sun, and the height of the sun above the Galactic midplane,
respectively. The velocity of the sun can be specified as an
`~astropy.units.Quantity` object with velocity units and is interpreted as a
Cartesian velocity, as in the example below. Note that, as with the positions,
the Galactocentric frame is a right-handed system (i.e., the Sun is at negative
x values) so ``v_x`` is opposite of the Galactocentric radial velocity:

## v_sun {trail}
[vx, vy, vz]

## gc2 {lead}
\#############################################################################
We can then transform to this frame instead, with our custom parameters:

## galcen_distance {lead}
\#############################################################################
It's sometimes useful to specify the solar motion using the `proper motion
of Sgr A* <https://arxiv.org/abs/astro-ph/0408107>`_ instead of Cartesian
velocity components. With an assumed distance, we can convert proper motion
components to Cartesian velocity components using `astropy.units`:

## pm_gal_sgrA {trail}
from Reid & Brunthaler 2004

## vx {lead}
\#############################################################################
We still have to assume a line-of-sight velocity for the Galactic center,
which we will again take to be 11 km/s:

## v_sun2#arg:[vx, vy, vz]/item:vx {trail}
List of Quantity -> a single Quantity

## ring_distances {lead}
\#############################################################################
The transformations also work in the opposite direction. This can be useful
for transforming simulated or theoretical data to observable quantities. As
an example, we'll generate 4 theoretical circular orbits at different
Galactocentric radii with the same circular velocity, and transform them to
Heliocentric coordinates:

## phi_grid {trail}
grid of azimuths

## <module>#assign:fig,axes {lead}
\#############################################################################
First, let's visualize the geometry in Galactocentric coordinates. Here are
the positions and velocities of the rings; note that in the velocity plot,
the velocities of the 4 rings are identical and thus overlaid under the same
curve:

## <module>#call:axes[0].plot {lead}
Positions

## <module>#call:axes[1].plot {lead}
Velocities

## gal_rings {lead}
\#############################################################################
Now we can transform to Galactic coordinates and visualize the rings in
observable coordinates:
