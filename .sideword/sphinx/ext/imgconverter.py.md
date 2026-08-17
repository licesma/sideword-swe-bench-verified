---
style: plain
---

## <module> {doc}

    sphinx.ext.imgconverter
    ~~~~~~~~~~~~~~~~~~~~~~~

    Image converter extension for Sphinx

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## ImagemagickConverter.is_available {doc}
Confirms the converter is available or not.

## ImagemagickConverter.convert {doc}
Converts the image to expected one.

## ImagemagickConverter.convert#try/assign:_from {lead}
append an index 0 to source filename to pick up the first frame
(or first page) of image (ex. Animation GIF, PDF)

## setup#if:sys.platform == 'win32'/call:app.add_config_value~1 {lead}
On Windows, we use Imagemagik v7 by default to avoid the trouble for
convert.exe bundled with Windows.

## setup#if:sys.platform == 'win32'/else/call:app.add_config_value~1 {lead}
On other platform, we use Imagemagick v6 by default.  Especially,
Debian/Ubuntu are still based of v6.  So we can't use "magick" command
for these platforms.
