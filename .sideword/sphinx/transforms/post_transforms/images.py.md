---
style: plain
---

## <module> {doc}
Docutils transforms used by Sphinx.

## ImageDownloader.handle#try/if:r.status_code >= 400/else/if:mimetype != '*' and os.path.splitext(basename)[1] == ''/assign:ext {lead}
append a suffix if URI does not contain suffix

## ImageConverter {doc}
A base class for image converters.

    An image converter is kind of Docutils transform module.  It is used to
    convert image files which are not supported by a builder to the
    appropriate format for that builder.

    For example, :py:class:`LaTeX builder <.LaTeXBuilder>` supports PDF,
    PNG and JPEG as image formats.  However it does not support SVG images.
    For such case, using image converters allows to embed these
    unsupported images into the document.  One of the image converters;
    :ref:`sphinx.ext.imgconverter <sphinx.ext.imgconverter>` can convert
    a SVG image to PNG format using Imagemagick internally.

    There are three steps to make your custom image converter:

    1. Make a subclass of ``ImageConverter`` class
    2. Override ``conversion_rules``, ``is_available()`` and ``convert()``
    3. Register your image converter to Sphinx using
       :py:meth:`.Sphinx.add_post_transform`
    

## ImageConverter.available {lead}
: The converter is available or not.  Will be filled at the first call of
: the build.  The result is shared in the same process.
:
: .. todo:: This should be refactored not to store the state without class
:           variable.

## ImageConverter.conversion_rules {lead}
: A conversion rules the image converter supports.
: It is represented as a list of pair of source image format (mimetype) and
: destination one::
:
:     conversion_rules = [
:         ('image/svg+xml', 'image/png'),
:         ('image/gif', 'image/png'),
:         ('application/pdf', 'image/png'),
:     ]

## ImageConverter.match#if:set(self.guess_mimetypes(node)) & set(self.app.builder.supported_image_types)/return {lead}
builder supports the image; no need to convert

## ImageConverter.match#if:self.available is None/assign:self.__class__.available {lead}
store the value to the class variable to share it during the build

## ImageConverter.is_available {doc}
Return the image converter is available or not.

## ImageConverter.convert {doc}
Convert an image file to the expected format.

        *_from* is a path of the source image file, and *_to* is a path
        of the destination file.
        
