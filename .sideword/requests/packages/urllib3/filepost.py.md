---
style: sphinx
---

## choose_boundary {doc}

    Our embarassingly-simple replacement for mimetools.choose_boundary.
    

## iter_field_objects {doc}

    Iterate over fields.

    Supports list of (k, v) tuples and dicts, and lists of
    :class:`~urllib3.fields.RequestField`.

    

## iter_fields {doc}

    .. deprecated:: 1.6

    Iterate over fields.

    The addition of :class:`~urllib3.fields.RequestField` makes this function
    obsolete. Instead, use :func:`iter_field_objects`, which returns
    :class:`~urllib3.fields.RequestField` objects.

    Supports list of (k, v) tuples and dicts.
    

## encode_multipart_formdata {doc}

    Encode a dictionary of ``fields`` using the multipart/form-data MIME format.

    :param fields:
        Dictionary of fields or list of (key, :class:`~urllib3.fields.RequestField`).

    :param boundary:
        If not specified, then a random boundary will be generated using
        :func:`mimetools.choose_boundary`.
    

## encode_multipart_formdata#for:field in iter_field_objects(fields)/if:isinstance(data, int)/assign:data/arg:data {trail}
Backwards compatibility
