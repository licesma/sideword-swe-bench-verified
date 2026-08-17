---
style: plain
---

## <module> {doc}

=====================
Whats New 0.99 Spines
=====================



## adjust_spines#for:loc, spine in ax.spines.items()/if:loc in spines/call:spine.set_position/arg:('outward', 10)/item:'outward' {trail}
outward by 10 points

## adjust_spines#for:loc, spine in ax.spines.items()/if:loc in spines/else/call:spine.set_color/arg:'none' {trail}
don't draw spine

## adjust_spines#if:'left' in spines {lead}
turn off ticks where there is no spine

## adjust_spines#if:'left' in spines/else/call:ax.yaxis.set_ticks {lead}
no yaxis ticks

## adjust_spines#if:'bottom' in spines/else/call:ax.xaxis.set_ticks {lead}
no xaxis ticks

## <module>#import:matplotlib {lead}
\############################################################################

------------

References
""""""""""

The use of the following functions, methods, classes and modules is shown
in this example:
