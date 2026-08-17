---
style: numpy
---

## _get_alpha#param:com {post}
pandas defines in terms of com (converting to alpha in the algo)
so use its function to get a com and then convert to alpha

## move_exp_nanmean#if:axis == () {lead}
No longer needed in numbag > 0.2.0; remove in time

## move_exp_nansum#if:Version(getattr(numbagg, "__version__", "0.1.0")) < Version("0.2.0") {lead}
numbagg <= 0.2.0 did not have a __version__ attribute

## _get_center_of_mass {doc}

    Vendored from pandas.core.window.common._get_center_of_mass

    See licenses/PANDAS_LICENSE for the function's license
    

## _get_center_of_mass#if:comass is not None {lead}
Convert to center of mass; domain checks ensure 0 < alpha <= 1

## RollingExp {doc}

    Exponentially-weighted moving window object.
    Similar to EWM in pandas

    Parameters
    ----------
    obj : Dataset or DataArray
        Object to window.
    windows : mapping of hashable to int (or float for alpha type)
        A mapping from the name of the dimension to create the rolling
        exponential window along (e.g. `time`) to the size of the moving window.
    window_type : {"span", "com", "halflife", "alpha"}, default: "span"
        The format of the previously supplied window. Each is a simple
        numerical transformation of the others. Described in detail:
        https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.ewm.html

    Returns
    -------
    RollingExp : type of input argument
    
