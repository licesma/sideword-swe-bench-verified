---
style: plain
---

## <module> {doc}

===========================
The double pendulum problem
===========================

This animation illustrates the double pendulum problem.

Double pendulum formula translated from the C code at
http://www.physics.usyd.edu.au/~wheat/dpend_html/solve_dpend.c

Output generated via `matplotlib.animation.Animation.to_jshtml`.


## G {trail}
acceleration due to gravity, in m/s^2

## L1 {trail}
length of pendulum 1 in m

## L2 {trail}
length of pendulum 2 in m

## L {trail}
maximal length of the combined pendulum

## M1 {trail}
mass of pendulum 1 in kg

## M2 {trail}
mass of pendulum 2 in kg

## t_stop {trail}
how many seconds to simulate

## history_len {trail}
how many trajectory points to display

## dt {lead}
create a time array from 0..t_stop sampled at 0.02 second steps

## th1 {lead}
th1 and th2 are the initial angles (degrees)
w10 and w20 are the initial angular velocities (degrees per second)

## state {lead}
initial state

## y {lead}
integrate the ODE using Euler's method

## x1 {lead}
A more accurate estimate could be obtained e.g. using scipy:

  y = scipy.integrate.solve_ivp(derivs, t[[0, -1]], state, t_eval=t).y.T
