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


## G {trail}
acceleration due to gravity, in m/s^2

## L1 {trail}
length of pendulum 1 in m

## L2 {trail}
length of pendulum 2 in m

## M1 {trail}
mass of pendulum 1 in kg

## M2 {trail}
mass of pendulum 2 in kg

## dt {lead}
create a time array from 0..100 sampled at 0.05 second steps

## th1 {lead}
th1 and th2 are the initial angles (degrees)
w10 and w20 are the initial angular velocities (degrees per second)

## state {lead}
initial state

## y {lead}
integrate your ODE using scipy.integrate.
