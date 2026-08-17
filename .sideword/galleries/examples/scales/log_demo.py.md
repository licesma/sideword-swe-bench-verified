---
style: plain
---

## <module> {doc}

========
Log Demo
========

Examples of plots with logarithmic axes.


## t {lead}
Data for plotting

## <module>#assign:fig, ((ax1, ax2), (ax3, ax4)) {lead}
Create figure

## <module>#call:ax1.semilogy {lead}
log y axis

## <module>#call:ax2.semilogx {lead}
log x axis

## <module>#call:ax3.loglog {lead}
log x and y axis

## x {lead}
With errorbars: clip non-positive values
Use new data for plotting

## <module>#call:ax4.set_ylim {lead}
ylim must be set after errorbar to allow errorbar to autoscale limits
