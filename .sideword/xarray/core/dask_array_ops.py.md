---
style: plain
---

## dask_rolling_wrapper {doc}
Wrapper to apply bottleneck moving window funcs on dask arrays
    

## dask_rolling_wrapper#if:axis < 0 {lead}
inputs for overlap

## dask_rolling_wrapper#assign:ag {lead}
Create overlap array.

## dask_rolling_wrapper#assign:out {lead}
apply rolling func

## dask_rolling_wrapper#assign:result {lead}
trim array

## rolling_window {doc}
Dask's equivalence to np.utils.rolling_window
    

## rolling_window#for:ax, win, cent in zip(axis, window, center)/assign:offset[ax] {lead}
For evenly sized window, we need to crop the first point of each block.

## rolling_window#for:ax, win, cent in zip(axis, window, center)/if:cent {lead}
Although da.overlap pads values to boundaries of the array,
the size of the generated array is smaller than what we want
if center == False.

## rolling_window#for:ax, win, cent in zip(axis, window, center)/if:cent/assign:start/arg:win / 2 {trail}
10 -> 5,  9 -> 4

## rolling_window#for:ax, win, cent in zip(axis, window, center)/if:pad_size[ax] > 0 {lead}
pad_size becomes more than 0 when the overlapped array is smaller than
needed. In this case, we need to enlarge the original array by padding
before overlapping.

## rolling_window#for:ax, win, cent in zip(axis, window, center)/if:pad_size[ax] > 0/if:pad_size[ax] < depth[ax]/assign:drop_size[ax] {lead}
overlapping requires each chunk larger than depth. If pad_size is
smaller than the depth, we enlarge this and truncate it later.

## rolling_window#assign:a {lead}
TODO maybe following two lines can be summarized.

## rolling_window#assign:ag {lead}
create overlap arrays

## rolling_window#assign:index {lead}
crop boundary.
