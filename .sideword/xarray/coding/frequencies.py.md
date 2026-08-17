---
style: numpy
---

## <module> {doc}
FrequencyInferer analog for cftime.datetime objects

## <module> {lead~1}
The infer_freq method and the _CFTimeFrequencyInferer
subclass defined here were copied and adapted for
use with cftime.datetime objects based on the source code in
pandas.tseries.Frequencies._FrequencyInferer

## <module> {lead~2}
For reference, here is a copy of the pandas copyright notice:

## <module> {lead~3}
(c) 2011-2012, Lambda Foundry, Inc. and PyData Development Team
All rights reserved.

## <module> {lead~4}
Copyright (c) 2008-2011 AQR Capital Management, LLC
All rights reserved.

## <module>#import:__future__ {lead~1}
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are
met:

## <module>#import:__future__ {lead~2}
    * Redistributions of source code must retain the above copyright
       notice, this list of conditions and the following disclaimer.

## <module>#import:__future__ {lead~3}
    * Redistributions in binary form must reproduce the above
       copyright notice, this list of conditions and the following
       disclaimer in the documentation and/or other materials provided
       with the distribution.

## <module>#import:__future__ {lead~4}
    * Neither the name of the copyright holder nor the names of any
       contributors may be used to endorse or promote products derived
       from this software without specific prior written permission.

## <module>#import:__future__ {lead~5}
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDER AND CONTRIBUTORS
"AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

## infer_freq {doc}

    Infer the most likely frequency given the input index.

    Parameters
    ----------
    index : CFTimeIndex, DataArray, DatetimeIndex, TimedeltaIndex, Series
        If not passed a CFTimeIndex, this simply calls `pandas.infer_freq`.
        If passed a Series or a DataArray will use the values of the series (NOT THE INDEX).

    Returns
    -------
    str or None
        None if no discernible frequency.

    Raises
    ------
    TypeError
        If the index is not datetime-like.
    ValueError
        If there are fewer than three values or the index is not 1D.
    

## _CFTimeFrequencyInferer {trail}
(pd.tseries.frequencies._FrequencyInferer):

## _CFTimeFrequencyInferer.get_freq {doc}
Find the appropriate frequency string to describe the inferred frequency of self.index

        Adapted from `pandas.tsseries.frequencies._FrequencyInferer.get_freq` for CFTimeIndexes.

        Returns
        -------
        str or None
        

## _CFTimeFrequencyInferer.get_freq#assign:delta {trail}
Smallest delta

## _CFTimeFrequencyInferer.get_freq#if:_is_multiple(delta, _ONE_DAY)/elif:not len(self.deltas) == 1 {lead}
There is no possible intraday frequency with a non-unique delta
Different from pandas: we don't need to manage DST and business offsets in cftime

## _CFTimeFrequencyInferer._infer_daily_rule#if:len(self.deltas) == 1/assign:days {lead}
Daily as there is no "Weekly" offsets with CFTime

## _CFTimeFrequencyInferer._infer_daily_rule#return {lead}
CFTime has no business freq and no "week of month" (WOM)

## _CFTimeFrequencyInferer.deltas {doc}
Sorted unique timedeltas as microseconds.

## _CFTimeFrequencyInferer.year_deltas {doc}
Sorted unique year deltas.

## _CFTimeFrequencyInferer.month_deltas {doc}
Sorted unique month deltas.

## _unique_deltas {doc}
Sorted unique deltas of numpy array

## _is_multiple {doc}
Whether us is a multiple of mult

## _maybe_add_count {doc}
If count is greater than 1, add it to the base offset string

## month_anchor_check {doc}
Return the monthly offset string.

    Return "cs" if all dates are the first days of the month,
    "ce" if all dates are the last day of the month,
    None otherwise.

    Replicated pandas._libs.tslibs.resolution.month_position_check
    but without business offset handling.
    
