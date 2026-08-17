---
style: plain
---

## <module> {doc}

========================
MATPLOTLIB **UNCHAINED**
========================

Comparative path demonstration of frequency from a fake signal of a pulsar
(mostly known because of the cover for Joy Division's Unknown Pleasures).

Author: Nicolas P. Rougier

Output generated via `matplotlib.animation.Animation.to_jshtml`.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## fig {lead}
Create new Figure with black background

## ax {lead}
Add a subplot with no frame

## data {lead}
Generate random data

## lines {lead}
Generate line plots

## xscale {lead}
Small reduction of the X extents to get a cheap perspective effect

## lw {lead}
Same for linewidth (thicker strokes on bottom)

## <module>#call:ax.set_ylim {lead}
Set y limit (or first line is cropped because of thickness)

## <module>#call:ax.set_xticks {lead}
No ticks

## <module>#call:ax.text~1 {lead}
2 part titles to get different font weights

## update#assign:data[:, 1:] {lead}
Shift all data to the right

## update#assign:data[:, 0] {lead}
Fill-in new values

## update#for:i in range(len(data)) {lead}
Update data

## update#return {lead}
Return modified artists

## anim {lead}
Construct the animation, using the update function as the animation director.
