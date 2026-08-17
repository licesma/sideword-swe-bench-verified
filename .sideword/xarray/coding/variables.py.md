---
style: numpy
---

## <module> {doc}
Coders for individual Variable objects.

## SerializationWarning {doc}
Warnings about encoding/decoding issues in serialization.

## VariableCoder {doc}
Base class for encoding and decoding transformations on variables.

    We use coders for transforming variables between xarray's data model and
    a format suitable for serialization. For example, coders apply CF
    conventions for how data should be represented in netCDF files.

    Subclasses should implement encode() and decode(), which should satisfy
    the identity ``coder.decode(coder.encode(variable)) == variable``. If any
    options are necessary, they should be implemented as arguments to the
    __init__ method.

    The optional name argument to encode() and decode() exists solely for the
    sake of better error messages, and should correspond to the name of
    variables in the underlying store.
    

## VariableCoder.encode {doc}
Convert an encoded variable to a decoded variable
        

## VariableCoder.decode {doc}
Convert an decoded variable to a encoded variable
        

## _ElementwiseFunctionArray {doc}
Lazily computed array holding values of elemwise-function.

    Do not construct this object directly: call lazy_elemwise_func instead.

    Values are computed upon indexing or coercion to a NumPy array.
    

## lazy_elemwise_func {doc}
Lazily apply an element-wise function to an array.

    Parameters
    ----------
    array : any valid value of Variable._data
    func : callable
        Function to apply to indexed slices of an array. For use with dask,
        this should be a pickle-able object.
    dtype : coercible to np.dtype
        Dtype for the result of this function.

    Returns
    -------
    Either a dask.array.Array or _ElementwiseFunctionArray.
    

## pop_to {doc}

    A convenience function which pops a key k from source to dest.
    None values are not passed on.  If k already exists in dest an
    error is raised.
    

## _apply_mask {doc}
Mask all matching values in a NumPy arrays.

## CFMaskCoder {doc}
Mask or unmask fill values according to CF conventions.

## CFMaskCoder.encode#if:fv is not None/assign:encoding["_FillValue"] {lead}
Ensure _FillValue is cast to same dtype as data's

## CFMaskCoder.encode#if:mv is not None/assign:encoding["missing_value"] {lead}
Ensure missing_value is cast to same dtype as data's

## _choose_float_dtype {doc}
Return a float dtype that can losslessly represent `dtype` values.

## _choose_float_dtype#if:dtype.itemsize <= 4 and np.issubdtype(dtype, np.floating) {lead}
Keep float32 as-is.  Upcast half-precision to single-precision,
because float16 is "intended for storage but not computation"

## _choose_float_dtype#if:dtype.itemsize <= 2 and np.issubdtype(dtype, np.integer) {lead}
float32 can exactly represent all integers up to 24 bits

## _choose_float_dtype#if:dtype.itemsize <= 2 and np.issubdtype(dtype, np.integer)/if:not has_offset {lead}
A scale factor is entirely safe (vanishing into the mantissa),
but a large integer offset could lead to loss of precision.
Sensitivity analysis can be tricky, so we just use a float64
if there's any offset at all - better unoptimised than wrong!

## _choose_float_dtype#return {lead}
For all other types and circumstances, we just use float64.
(safe because eg. complex numbers are not supported in NetCDF)

## CFScaleOffsetCoder {doc}
Scale and offset variables according to CF conventions.

    Follows the formula:
        decode_values = encoded_values * scale_factor + add_offset
    

## UnsignedIntegerCoder.encode#if:encoding.get("_Unsigned", "false") == "true" {lead}
from netCDF best practices
https://www.unidata.ucar.edu/software/netcdf/docs/BestPractices.html
    "_Unsigned = "true" to indicate that
     integer data should be treated as unsigned"
