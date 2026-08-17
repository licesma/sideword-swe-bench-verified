---
style: sphinx
---

## <module> {doc}

Tagged JSON
~~~~~~~~~~~

A compact representation for lossless serialization of non-standard JSON
types. :class:`~flask.sessions.SecureCookieSessionInterface` uses this
to serialize the session data, but it may be useful in other places. It
can be extended to support other types.

.. autoclass:: TaggedJSONSerializer
    :members:

.. autoclass:: JSONTag
    :members:

Let's see an example that adds support for
:class:`~collections.OrderedDict`. Dicts don't have an order in JSON, so
to handle this we will dump the items as a list of ``[key, value]``
pairs. Subclass :class:`JSONTag` and give it the new key ``' od'`` to
identify the type. The session serializer processes dicts first, so
insert the new tag at the front of the order since ``OrderedDict`` must
be processed before ``dict``.

.. code-block:: python

    from flask.json.tag import JSONTag

    class TagOrderedDict(JSONTag):
        __slots__ = ('serializer',)
        key = ' od'

        def check(self, value):
            return isinstance(value, OrderedDict)

        def to_json(self, value):
            return [[k, self.serializer.tag(v)] for k, v in iteritems(value)]

        def to_python(self, value):
            return OrderedDict(value)

    app.session_interface.serializer.register(TagOrderedDict, index=0)


## JSONTag {doc}
Base class for defining type tags for :class:`TaggedJSONSerializer`.

## JSONTag.key {lead}
: The tag to mark the serialized object with. If ``None``, this tag is
: only used as an intermediate step during tagging.

## JSONTag.__init__ {doc}
Create a tagger for the given serializer.

## JSONTag.check {doc}
Check if the given value should be tagged by this tag.

## JSONTag.to_json {doc}
Convert the Python object to an object that is a valid JSON type.
        The tag will be added later.

## JSONTag.to_python {doc}
Convert the JSON representation back to the correct type. The tag
        will already be removed.

## JSONTag.tag {doc}
Convert the value to a valid JSON type and add the tag structure
        around it.

## TagDict {doc}
Tag for 1-item dicts whose only key matches a registered tag.

    Internally, the dict key is suffixed with `__`, and the suffix is removed
    when deserializing.
    

## PassDict.to_json#return {lead}
JSON objects may only have string keys, so don't bother tagging the
key here.

## TagMarkup {doc}
Serialize anything matching the :class:`~markupsafe.Markup` API by
    having a ``__html__`` method to the result of that method. Always
    deserializes to an instance of :class:`~markupsafe.Markup`.

## TaggedJSONSerializer {doc}
Serializer that uses a tag system to compactly represent objects that
    are not JSON types. Passed as the intermediate serializer to
    :class:`itsdangerous.Serializer`.

    The following extra types are supported:

    * :class:`dict`
    * :class:`tuple`
    * :class:`bytes`
    * :class:`~markupsafe.Markup`
    * :class:`~uuid.UUID`
    * :class:`~datetime.datetime`
    

## TaggedJSONSerializer.default_tags {lead}
: Tag classes to bind when creating the serializer. Other tags can be
: added later using :meth:`~register`.

## TaggedJSONSerializer.register {doc}
Register a new tag with this serializer.

        :param tag_class: tag class to register. Will be instantiated with this
            serializer instance.
        :param force: overwrite an existing tag. If false (default), a
            :exc:`KeyError` is raised.
        :param index: index to insert the new tag in the tag order. Useful when
            the new tag is a special case of an existing tag. If ``None``
            (default), the tag is appended to the end of the order.

        :raise KeyError: if the tag key is already registered and ``force`` is
            not true.
        

## TaggedJSONSerializer.tag {doc}
Convert a value to a tagged representation if necessary.

## TaggedJSONSerializer.untag {doc}
Convert a tagged representation back to the original type.

## TaggedJSONSerializer.dumps {doc}
Tag the value and dump it to a compact JSON string.

## TaggedJSONSerializer.loads {doc}
Load data from a JSON string and deserialized any tagged objects.
