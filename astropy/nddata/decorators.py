

import warnings
from copy import deepcopy
from functools import wraps
from inspect import signature
from itertools import islice

from astropy.utils.exceptions import AstropyUserWarning

from .nddata import NDData

__all__ = ["support_nddata"]


SUPPORTED_PROPERTIES = ["data", "uncertainty", "mask", "meta", "unit", "wcs", "flags"]


def support_nddata(
    _func=None,
    accepts=NDData,
    repack=False,
    returns=None,
    keeps=None,
    **attribute_argument_mapping
):
    if (returns is not None or keeps is not None) and not repack:
        raise ValueError("returns or keeps should only be set if repack=True.")
    elif returns is None and repack:
        raise ValueError("returns should be set if repack=True.")
    else:
        if returns is None:
            returns = []
        if keeps is None:
            keeps = []

    attr_arg_map = attribute_argument_mapping
    if any(keep in returns for keep in keeps):
        raise ValueError("cannot specify the same attribute in `returns` and `keeps`.")
    all_returns = returns + keeps

    def support_nddata_decorator(func):
        func_args, func_kwargs = [], []
        sig = signature(func).parameters
        for param_name, param in sig.items():
            if param.kind in (param.VAR_POSITIONAL, param.VAR_KEYWORD):
                raise ValueError("func may not have *args or **kwargs.")
            try:
                if param.default == param.empty:
                    func_args.append(param_name)
                else:
                    func_kwargs.append(param_name)
            except ValueError as exc:
                if (
                    "The truth value of an array with more than one element "
                    "is ambiguous." in str(exc)
                ):
                    func_kwargs.append(param_name)
                else:
                    raise

        if not func_args or func_args[0] != attr_arg_map.get("data", "data"):
            raise ValueError(
                "Can only wrap functions whose first positional "
                "argument is `{}`"
                "".format(attr_arg_map.get("data", "data"))
            )

        @wraps(func)
        def wrapper(data, *args, **kwargs):
            bound_args = signature(func).bind(data, *args, **kwargs)
            unpack = isinstance(data, accepts)
            input_data = data
            ignored = []
            if not unpack and isinstance(data, NDData):
                raise TypeError(
                    "Only NDData sub-classes that inherit from {}"
                    " can be used by this function"
                    "".format(accepts.__name__)
                )

            if unpack:
                for prop in islice(SUPPORTED_PROPERTIES, 1, None):
                    try:
                        value = getattr(data, prop)
                    except AttributeError:
                        continue
                    if prop == "meta" and not value:
                        continue
                    elif value is None:
                        continue
                    propmatch = attr_arg_map.get(prop, prop)
                    if propmatch not in func_kwargs:
                        ignored.append(prop)
                        continue

                    if propmatch in bound_args.arguments:
                        if propmatch in func_args or (
                            propmatch in func_kwargs
                            and (
                                bound_args.arguments[propmatch]
                                is not sig[propmatch].default
                            )
                        ):
                            warnings.warn(
                                "Property {} has been passed explicitly and "
                                "as an NDData property{}, using explicitly "
                                "specified value"
                                "".format(
                                    propmatch, "" if prop == propmatch else " " + prop
                                ),
                                AstropyUserWarning,
                            )
                            continue
                    kwargs[propmatch] = value
                data = data.data

                if ignored:
                    warnings.warn(
                        "The following attributes were set on the "
                        "data object, but will be ignored by the "
                        "function: " + ", ".join(ignored),
                        AstropyUserWarning,
                    )

            result = func(data, *args, **kwargs)

            if unpack and repack:
                if len(returns) > 1:
                    if not isinstance(result, tuple) or len(returns) != len(result):
                        raise ValueError(
                            "Function did not return the expected number of arguments."
                        )
                elif len(returns) == 1:
                    result = [result]
                if keeps is not None:
                    for keep in keeps:
                        result.append(deepcopy(getattr(input_data, keep)))
                resultdata = result[all_returns.index("data")]
                resultkwargs = {
                    ret: res for ret, res in zip(all_returns, result) if ret != "data"
                }
                return input_data.__class__(resultdata, **resultkwargs)
            else:
                return result

        return wrapper

    if _func is not None:
        return support_nddata_decorator(_func)
    else:
        return support_nddata_decorator
