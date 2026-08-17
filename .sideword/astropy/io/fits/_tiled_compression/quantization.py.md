---
style: numpy
---

## <module> {doc}

This file contains the code for Quantizing / Dequantizing floats.


## Quantize {doc}

    Quantization of floating-point data following the FITS standard.
    

## Quantize.quantize_level {lead}
TODO: pass dither method as a string instead of int?

## Quantize.decode_quantized {lead}
NOTE: below we use decode_quantized and encode_quantized instead of
decode and encode as we need to break with the numcodec API and take/return
scale and zero in addition to quantized value. We should figure out how
to properly use the numcodec API for this use case.

## Quantize.decode_quantized {doc}

        Unquantize data.

        Parameters
        ----------
        buf : bytes or array_like
            The buffer to unquantize.

        Returns
        -------
        np.ndarray
            The unquantized buffer.
        

## Quantize.decode_quantized#if:self.dither_method == -1 {lead}
TODO: figure out if we need to support null checking

## Quantize.decode_quantized#if:self.dither_method == -1/return {lead}
For NO_DITHER we should just use the scale and zero directly

## Quantize.encode_quantized {doc}

        Quantize data.

        Parameters
        ----------
        buf : bytes or array_like
            The buffer to quantize.

        Returns
        -------
        np.ndarray
            A buffer with quantized data.
        

## Quantize.encode_quantized#if:uarray.dtype.itemsize == 4 {lead}
TODO: figure out if we need to support null checking
