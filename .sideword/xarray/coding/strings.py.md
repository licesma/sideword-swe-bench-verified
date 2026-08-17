---
style: numpy
---

## <module> {doc}
Coders for strings.

## create_vlen_dtype#return {lead}
based on h5py.special_dtype

## EncodedStringCoder {doc}
Transforms between unicode strings and fixed-width UTF-8 bytes.

## EncodedStringCoder.encode#if:encode_as_char/del:encoding["dtype"] {trail}
no longer relevant

## EncodedStringCoder.encode#if:contains_unicode and (encode_as_char or not self.allows_unicode)/assign:data {lead}
TODO: figure out how to handle this in a lazy way with dask

## decode_bytes_array#assign:bytes_array {lead}
This is faster than using np.char.decode() or np.vectorize()

## ensure_fixed_length_bytes {doc}
Ensure that a variable with vlen bytes is converted to fixed width.

## ensure_fixed_length_bytes#if:check_vlen_dtype(data.dtype) == bytes/assign:data {lead}
TODO: figure out how to handle this with dask

## CharacterArrayCoder {doc}
Transforms between arrays containing bytes and character arrays.

## bytes_to_char {doc}
Convert numpy/dask arrays from fixed width bytes to characters.

## _numpy_bytes_to_char {doc}
Like netCDF4.stringtochar, but faster and more flexible.
    

## _numpy_bytes_to_char#assign:arr {lead}
ensure the array is contiguous

## char_to_bytes {doc}
Convert numpy/dask arrays from characters to fixed width bytes.

## char_to_bytes#if:not arr.ndim/return {lead}
no dimension to concatenate along

## char_to_bytes#if:not size/return {lead}
can't make an S0 dtype

## _numpy_char_to_bytes {doc}
Like netCDF4.chartostring, but faster and more flexible.
    

## _numpy_char_to_bytes#assign:arr {lead}
based on: http://stackoverflow.com/a/10984878/809705

## StackedBytesArray.__init__ {doc}

        Parameters
        ----------
        array : array-like
            Original array of values to wrap.
        

## StackedBytesArray.__getitem__#assign:key {lead}
require slicing the last dimension completely
