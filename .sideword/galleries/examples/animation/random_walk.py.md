---
style: plain
---

## <module> {doc}

=======================
Animated 3D random walk
=======================

Output generated via `matplotlib.animation.Animation.to_jshtml`.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## random_walk {doc}
Return a 3D random walk as (num_steps, 3) array.

## update_lines#for:line, walk in zip(lines, walks)/call:line.set_data {lead}
NOTE: there is no .set_data() for 3 dim data...

## num_steps {lead}
Data: 40 random walks as (num_steps, 3) arrays

## fig {lead}
Attaching 3D axis to the figure

## lines {lead}
Create lines initially without data

## <module>#call:ax.set~1 {lead}
Setting the axes properties

## ani {lead}
Creating the Animation object
