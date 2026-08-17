---
style: plain
---

## np {trail}
Matplotlib already has numpy as a compulsory dependency. No need to install it separately.

## _check_system {doc}
Function to check whether the dynamical system passed for plots is
    compatible or not.

## _check_system#if:sys.has(exp)/raise:NotImplementedError {lead}
Should test that exp is not part of a constant, in which case
no exception is required, compare exp(s) with s*exp(1)

## pole_zero_numerical_data#assign:system {trail}
Get the equivalent TransferFunction object.

## bode_magnitude_plot {doc}

    Returns the Bode magnitude plot of a continuous-time system.

    See ``bode_plot`` for all the parameters.
    

## bode_phase_plot {doc}

    Returns the Bode phase plot of a continuous-time system.

    See ``bode_plot`` for all the parameters.
    
