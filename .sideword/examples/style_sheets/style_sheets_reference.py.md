---
style: plain
---

## <module> {doc}

======================
Style sheets reference
======================

This script demonstrates the different available style sheets on a
common set of example plots: scatter plot, image, bar graph, patches,
line plot and histogram,



## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## plot_scatter {doc}
Scatter plot.
    

## plot_colored_sinusoidal_lines {doc}
Plot sinusoidal lines with colors following the style color cycle.
    

## plot_bar_graphs {doc}
Plot two bar graphs side by side, with letters as x-tick labels.
    

## plot_colored_circles {doc}
Plot circle patches.

    NB: draws a fixed amount of samples, rather than using the length of
    the color cycle, because different styles may have different numbers
    of colors.
    

## plot_colored_circles#call:ax.set_xlim {lead}
Force the limits to be the same across the styles (because different
styles may have different numbers of available colors).

## plot_colored_circles#call:ax.set_aspect/arg:'equal' {trail}
to plot circles as circles

## plot_image_and_patch {doc}
Plot an image with random values and superimpose a circular patch.
    

## plot_image_and_patch#call:ax.set_xticks {lead}
Remove ticks

## plot_histograms {doc}
Plot 4 histograms and a text annotation.
    

## plot_histograms#call:ax.annotate {lead}
Add a small annotation.

## plot_figure {doc}
Setup and plot the demonstration figure with a given style.
    

## plot_figure#assign:prng {lead}
Use a dedicated RandomState instance to draw the same "random" values
across the different figures.

## plot_figure#assign:(fig_width, fig_height) {lead}
Tweak the figure size to be better suited for a row of numerous plots:
double the width and halve the height. NB: use relative changes because
some styles may have a figure size different from the default one.

## style_list {lead}
Setup a list of all available styles, in alphabetical order but
the `default` and `classic` ones, which will be forced resp. in
first and second position.

## <module>#if:__name__ == "__main__"/for:style_label in style_list {lead}
Plot a demonstration figure for every available style sheet.
