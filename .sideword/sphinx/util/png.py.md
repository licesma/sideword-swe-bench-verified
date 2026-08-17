---
style: plain
---

## <module> {doc}

    sphinx.util.png
    ~~~~~~~~~~~~~~~

    PNG image manipulation helpers.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## read_png_depth {doc}
Read the special tEXt chunk indicating the depth from a PNG file.

## read_png_depth#with:open(filename, 'rb')/if:not depthchunk.startswith(DEPTH_CHUNK_LEN + DEPTH_CHUNK_START)/return {lead}
either not a PNG file or not containing the depth chunk

## write_png_depth {doc}
Write the special tEXt chunk indicating the depth to a PNG file.

    The chunk is placed immediately before the special IEND chunk.
    

## write_png_depth#with:open(filename, 'r+b')/call:f.seek {lead}
seek to the beginning of the IEND chunk

## write_png_depth#with:open(filename, 'r+b')/call:f.write~1 {lead}
overwrite it with the depth chunk

## write_png_depth#with:open(filename, 'r+b')/assign:crc {lead}
calculate the checksum over chunk name and data

## write_png_depth#with:open(filename, 'r+b')/call:f.write~3 {lead}
replace the IEND chunk
