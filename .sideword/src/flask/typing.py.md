---
style: plain
---

## ResponseValue {lead}
The possible types that are directly convertible or are a Response object.

## ResponseValue#item:t.Mapping[str, t.Any] {lead}
Only dict is actually accepted, but Mapping allows for TypedDict.

## HeaderValue {lead}
the possible types for an individual HTTP header
This should be a Union, but mypy doesn't pass unless it's a TypeVar.

## HeadersValue {lead}
the possible types for HTTP headers

## ResponseReturnValue {lead}
The possible types returned by a route function.

## ResponseClass {lead}
Allow any subclass of werkzeug.Response, such as the one from Flask,
as a callback argument. Using werkzeug.Response directly makes a
callback annotated with flask.Response fail type checking.

## AppOrBlueprintKey {trail}
The App key is None, whereas blueprints are named

## ErrorHandlerCallable {lead}
This should take Exception, but that either breaks typing the argument
with a specific exception, or decorating multiple times with different
exceptions (and using a union type on the argument).
https://github.com/pallets/flask/issues/4095
https://github.com/pallets/flask/issues/4295
https://github.com/pallets/flask/issues/4297
