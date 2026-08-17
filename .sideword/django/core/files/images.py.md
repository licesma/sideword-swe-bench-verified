---
style: plain
---

## <module> {doc}

Utility functions for handling images.

Requires Pillow as you might imagine.


## ImageFile {doc}

    A mixin for use alongside django.core.files.base.File, which provides
    additional features for dealing with images.
    

## get_image_dimensions {doc}

    Return the (width, height) of an image, given an open file or a path.  Set
    'close' to True to close the file at the end if it is initially in an open
    state.
    

## get_image_dimensions#try/assign:chunk_size {lead}
Most of the time Pillow only needs a small chunk to parse the image
and get the dimensions, but with some TIFF files Pillow needs to
parse the whole file.

## get_image_dimensions#try/while:1/try/except:zlib.error/if:e.args[0].startswith("Error -5") {lead}
ignore zlib complaining on truncated stream, just feed more
data to parser (ticket #19457).

## get_image_dimensions#try/while:1/try/except:struct.error/pass {lead}
Ignore PIL failing on a too short buffer when reads return
less bytes than expected. Skip and feed more data to the
parser (ticket #24544).

## get_image_dimensions#try/while:1/try/except:RuntimeError/pass {lead}
e.g. "RuntimeError: could not create decoder object" for
WebP files. A different chunk_size may work.
