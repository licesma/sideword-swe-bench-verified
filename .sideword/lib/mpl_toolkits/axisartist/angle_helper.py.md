---
style: plain
---

## select_step_sub#assign:tmp {lead}
subarcsec or degree

## select_step#if:dv > 1./threshold_factor {lead}
for degree

## select_step#assign:n {lead}
n : number of valid levels. If there is a cycle, e.g., [0, 90, 180,
270, 360], the grid line needs to be extended from 0 to 360, so
we need to return the whole array. However, the last level (360)
needs to be ignored often. In this case, so we return n=4.

## select_step#if:factor == 1. and levs[-1] >= levs[0]+cycle {lead}
we need to check the range of values
for example, -90 to 90, 0 to 360,

## select_step#if:factor == 1. and levs[-1] >= levs[0]+cycle {trail}
check for cycle

## FormatterDMS.fmt_d_m {lead}
%s for sign

## FormatterDMS._get_number_fraction#assign:number_fraction {lead}
\# check for fractional numbers

## FormatterDMS._get_number_fraction#assign:number_fraction {post}
check for 60

## FormatterDMS.__call__#if:factor == 1/else {trail}
factor > 3600.

## FormatterHMS.fmt_d_m {lead}
%s for sign

## FormatterHMS.__call__ {trail}
hour

## ExtremeFinderCycle {doc}

    When there is a cycle, e.g., longitude goes from 0-360.
    

## ExtremeFinderCycle.__call__ {doc}

        get extreme values.

        x1, y1, x2, y2 in image coordinates (0-based)
        nx, ny : number of divisions in each axis
        

## ExtremeFinderCycle.__call__#with:np.errstate(invalid='ignore') {lead}
iron out jumps, but algorithm should be improved.
This is just naive way of doing and my fail for some cases.
Consider replacing this with numpy.unwrap
We are ignoring invalid warnings. They are triggered when
comparing arrays with NaNs using > We are already handling
that correctly using np.nanmin and np.nanmax

## ExtremeFinderCycle._adjust_extremes#if:self.lon_cycle {lead}
check cycle
