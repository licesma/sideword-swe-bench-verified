---
style: plain
---

## <module> {doc}

================
The Bayes update
================

This animation displays the posterior estimate updates as it is refitted when
new data arrives.
The vertical line represents the theoretical value to which the plotted
distribution should converge.

Output generated via `matplotlib.animation.Animation.to_jshtml`.


## UpdateDist.__init__#call:self.ax.set_xlim {lead}
Set up plot parameters

## UpdateDist.__init__#call:self.ax.axvline {lead}
This vertical line represents the theoretical value, to
which the plotted distribution should converge.

## UpdateDist.__call__#if:i == 0 {lead}
This way the plot can continuously run and we just keep
watching new realizations of the process

## UpdateDist.__call__#if:np.random.rand() < self.prob {lead}
Choose success based on exceed a threshold with a uniform pick

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility
