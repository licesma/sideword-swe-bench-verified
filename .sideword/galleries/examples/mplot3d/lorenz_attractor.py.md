---
style: numpy
---

## <module> {doc}

================
Lorenz attractor
================

This is an example of plotting Edward Lorenz's 1963 `"Deterministic Nonperiodic
Flow"`_ in a 3-dimensional space using mplot3d.

.. _"Deterministic Nonperiodic Flow":
   https://journals.ametsoc.org/view/journals/atsc/20/2/1520-0469_1963_020_0130_dnf_2_0_co_2.xml

.. note::
   Because this is a simple non-linear ODE, it would be more easily done using
   SciPy's ODE solver, but this approach depends only upon NumPy.


## lorenz {doc}

    Parameters
    ----------
    xyz : array-like, shape (3,)
       Point of interest in three-dimensional space.
    s, r, b : float
       Parameters defining the Lorenz attractor.

    Returns
    -------
    xyz_dot : array, shape (3,)
       Values of the Lorenz attractor's partial derivatives at *xyz*.
    

## xyzs#arg:(num_steps + 1, 3)/item:num_steps + 1 {trail}
Need one more for the initial values

## <module>#assign:xyzs[0]/item:0. {trail}
Set initial values

## <module>#for:i in range(num_steps) {lead}
Step through "time", calculating the partial derivatives at the current point
and using them to estimate the next point

## ax {lead}
Plot
