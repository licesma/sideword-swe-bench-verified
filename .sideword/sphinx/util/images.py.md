---
style: plain
---

## <module> {doc}

    sphinx.util.images
    ~~~~~~~~~~~~~~~~~~

    Image utility functions for Sphinx.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## get_image_size#try/if:size is None and Image {trail}
fallback to Pillow

## parse_data_uri#assign:mimetype {lead}
data:[<MIME-type>][;charset=<encoding>][;base64],<data>

## parse_data_uri#for:prop in properties.split(';')/if:prop == 'base64'/pass {trail}
skip

## test_svg {doc}
An additional imghdr library helper; test the header is SVG's or not.

## <module>#call:imghdr.tests.append {lead}
install test_svg() to imghdr
refs: https://docs.python.org/3.6/library/imghdr.html#imghdr.tests
