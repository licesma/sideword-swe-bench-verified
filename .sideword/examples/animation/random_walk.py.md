---
style: plain
---

## <module> {doc}

=======================
Animated 3D random walk
=======================



## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## Gen_RandLine {doc}

    Create a line using a random walk algorithm

    length is the number of points for the line.
    dims is the number of dimensions the line has.
    

## Gen_RandLine#for:index in range(1, length)/assign:step {lead}
scaling the random numbers by 0.1 so
movement is small compared to position.
subtraction by 0.5 is to change the range to [-0.5, 0.5]
to allow a line to move backwards.

## update_lines#for:line, data in zip(lines, dataLines)/call:line.set_data {lead}
NOTE: there is no .set_data() for 3 dim data...

## fig {lead}
Attaching 3D axis to the figure

## data {lead}
Fifty lines of random 3-D lines

## lines {lead}
Creating fifty line objects.
NOTE: Can't pass empty arrays into 3d version of plot()

## <module>#call:ax.set_xlim3d {lead}
Setting the axes properties

## line_ani {lead}
Creating the Animation object
