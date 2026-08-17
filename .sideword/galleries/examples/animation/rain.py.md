---
style: plain
---

## <module> {doc}

===============
Rain simulation
===============

Simulates rain drops on a surface by animating the scale and opacity
of 50 scatter points.

Author: Nicolas P. Rougier

Output generated via `matplotlib.animation.Animation.to_jshtml`.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## fig {lead}
Create new Figure and an Axes which fills it.

## n_drops {lead}
Create rain data

## <module>#assign:rain_drops['position'] {lead}
Initialize the raindrops in random positions and with
random growth rates.

## scat {lead}
Construct the scatter which we will update during animation
as the raindrops develop.

## update#assign:current_index {lead}
Get an index which we can use to re-spawn the oldest raindrop.

## update#assign:rain_drops['color'][:, 3]~1 {lead}
Make all colors more transparent as time progresses.

## update#assign:rain_drops['size'] {lead}
Make all circles bigger.

## update#assign:rain_drops['position'][current_index] {lead}
Pick a new position for oldest rain drop, resetting its size,
color and growth factor.

## update#call:scat.set_edgecolors {lead}
Update the scatter collection, with the new colors, sizes and positions.

## animation {lead}
Construct the animation, using the update function as the animation director.
