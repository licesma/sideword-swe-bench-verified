---
style: plain
---

## <module> {doc}

=================================
Different scales on the same axes
=================================

Demo of how to display two scales on the left and right y axis.

This example uses the Fahrenheit and Celsius scales.


## fahrenheit2celsius {doc}

    Returns temperature in Celsius given Fahrenheit temperature.
    

## make_plot.convert_ax_c_to_celsius {lead}
Define a closure function to register as a callback

## make_plot.convert_ax_c_to_celsius {doc}

        Update second axis according with first axis.
        

## make_plot#call:ax_f.callbacks.connect {lead}
automatically update ylim of ax2 when ylim of ax1 changes.
