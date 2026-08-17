---
style: plain
---

## <module> {doc}

====================
Spine Placement Demo
====================

Adjusting the location and appearance of axis spines.


## fig {lead}
\##############################################################################

## adjust_spines {lead}
\##############################################################################
Define a method that adjusts the location of the axis spines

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

## <module>#assign:fig~2 {lead}
\##############################################################################
Create another figure using our new ``adjust_spines`` method
