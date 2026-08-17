---
style: numpy
---

## select_step_sub#assign:tmp {lead}
subarcsec or degree

## select_step#if:dv > 1 / threshold_factor {lead}
for degree

## select_step#assign:n {lead}
n : number of valid levels. If there is a cycle, e.g., [0, 90, 180,
270, 360], the grid line needs to be extended from 0 to 360, so
we need to return the whole array. However, the last level (360)
needs to be ignored often. In this case, so we return n=4.

## select_step#if:factor == 1. and levs[-1] >= levs[0] + cycle {lead}
we need to check the range of values
for example, -90 to 90, 0 to 360,

## select_step#if:factor == 1. and levs[-1] >= levs[0] + cycle {trail}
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

## ExtremeFinderCycle.__init__ {lead}
docstring inherited

## ExtremeFinderCycle.__init__ {doc}

        This subclass handles the case where one or both coordinates should be
        taken modulo 360, or be restricted to not exceed a specific range.

        Parameters
        ----------
        nx, ny : int
            The number of samples in each direction.

        lon_cycle, lat_cycle : 360 or None
            If not None, values in the corresponding direction are taken modulo
            *lon_cycle* or *lat_cycle*; in theory this can be any number but
            the implementation actually assumes that it is 360 (if not None);
            other values give nonsensical results.

            This is done by "unwrapping" the transformed grid coordinates so
            that jumps are less than a half-cycle; then normalizing the span to
            no more than a full cycle.

            For example, if values are in the union of the [0, 2] and
            [358, 360] intervals (typically, angles measured modulo 360), the
            values in the second interval are normalized to [-2, 0] instead so
            that the values now cover [-2, 2].  If values are in a range of
            [5, 1000], this gets normalized to [5, 365].

        lon_minmax, lat_minmax : (float, float) or None
            If not None, the computed bounding box is clipped to the given
            range in the corresponding direction.
        

## ExtremeFinderCycle.__call__#assign:x, y {lead}
docstring inherited

## ExtremeFinderCycle.__call__#with:np.errstate(invalid='ignore') {lead}
iron out jumps, but algorithm should be improved.
This is just naive way of doing and my fail for some cases.
Consider replacing this with numpy.unwrap
We are ignoring invalid warnings. They are triggered when
comparing arrays with NaNs using > We are already handling
that correctly using np.nanmin and np.nanmax

## ExtremeFinderCycle.__call__#if:self.lon_cycle {lead}
check cycle
