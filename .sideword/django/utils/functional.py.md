---
style: plain
---

## cached_property {doc}

    Decorator that converts a method with a single self argument into a
    property cached on the instance.

    A cached property can be made out of an existing method:
    (e.g. ``url = cached_property(get_absolute_url)``).
    The optional ``name`` argument is obsolete as of Python 3.6 and will be
    deprecated in Django 4.0 (#30127).
    

## cached_property.__get__ {doc}

        Call the function and put the return value in instance.__dict__ so that
        subsequent attribute access on the instance returns the cached value
        instead of calling cached_property.__get__().
        

## classproperty {doc}

    Decorator that converts a method with a single cls argument into a property
    that can be accessed directly from the class.
    

## Promise {doc}

    Base class for the proxy class created in the closure of the lazy function.
    It's used to recognize promises in code.
    

## lazy {doc}

    Turn any callable into a lazy evaluated callable. result classes or types
    is required -- at least one is needed so that the automatic forcing of
    the lazy evaluation code is triggered. Results are not memoized; the
    function is evaluated on every access.
    

## lazy.__proxy__ {doc}

        Encapsulate a function call and act as a proxy for methods that are
        called on the result of that function. The function is not evaluated
        until one of the methods on the result is called.
        

## lazy.__proxy__.__prepare_class__#for:resultclass in resultclasses/for:type_ in resultclass.mro()/for:method_name in type_.__dict__/if:hasattr(cls, method_name) {lead}
All __promise__ return the same wrapper method, they
look up the correct implementation when called.

## lazy.__proxy__.__promise__.__wrapper__ {lead}
Builds a wrapper around some magic method

## lazy.__proxy__.__promise__.__wrapper__#assign:res {lead}
Automatically triggers the evaluation of a lazy value and
applies the given magic method of the result type.

## lazy.__proxy__.__str__#return {lead}
object defines __str__(), so __prepare_class__() won't overload
a __str__() method from the proxied class.

## lazy.__proxy__.__deepcopy__#assign:memo[id(self)] {lead}
Instances of this class are effectively immutable. It's just a
collection of functions. So we don't need to do anything
complicated for copying.

## lazy.__wrapper__#return {lead}
Creates the proxy object, instead of the actual value.

## lazystr {doc}

    Shortcut for the common case of a lazy callable that returns str.
    

## keep_lazy {doc}

    A decorator that allows a function to be called with one or more lazy
    arguments. If none of the args are lazy, the function is evaluated
    immediately, otherwise a __proxy__ is returned that will evaluate the
    function when needed.
    

## keep_lazy_text {doc}

    A decorator for functions that accept lazy arguments and return text.
    

## LazyObject {doc}

    A wrapper for another class that can be used to delay instantiation of the
    wrapped class.

    By subclassing, you have the opportunity to intercept and alter the
    instantiation. If you don't need to do that, use SimpleLazyObject.
    

## LazyObject._wrapped {lead}
Avoid infinite recursion when tracing __init__ (#19456).

## LazyObject.__init__#assign:self._wrapped {lead}
Note: if a subclass overrides __init__(), it will likely need to
override __copy__() and __deepcopy__() as well.

## LazyObject.__setattr__#if:name == "_wrapped"/assign:self.__dict__["_wrapped"] {lead}
Assign to __dict__ to avoid infinite __setattr__ loops.

## LazyObject._setup {doc}

        Must be implemented by subclasses to initialize the wrapped object.
        

## LazyObject.__reduce__ {lead}
Because we have messed with __class__ below, we confuse pickle as to what
class we are pickling. We're going to have to initialize the wrapped
object to successfully pickle it, so we might as well just pickle the
wrapped object since they're supposed to act the same way.

Unfortunately, if we try to simply act like the wrapped object, the ruse
will break down when pickle gets our id(). Thus we end up with pickle
thinking, in effect, that we are a distinct object from the wrapped
object, but with the same __dict__. This can cause problems (see #25389).

So instead, we define our own __reduce__ method and custom unpickler. We
pickle the wrapped object as the unpickler's argument, so that pickle
will pickle it normally, and then the unpickler simply returns its
argument.

## LazyObject.__copy__#if:self._wrapped is empty/return {lead}
If uninitialized, copy the wrapper. Use type(self), not
self.__class__, because the latter is proxied.

## LazyObject.__copy__#if:self._wrapped is empty/else/return {lead}
If initialized, return a copy of the wrapped object.

## LazyObject.__deepcopy__#if:self._wrapped is empty/assign:result {lead}
We have to use type(self), not self.__class__, because the
latter is proxied.

## LazyObject.__dir__ {lead}
Introspection support

## LazyObject.__class__ {lead}
Need to pretend to be the wrapped class, for the sake of objects that
care about this (especially in equality tests)

## LazyObject.__getitem__ {lead}
List/Tuple/Dictionary methods support

## unpickle_lazyobject {doc}

    Used to unpickle lazy objects. Just return its argument, which will be the
    wrapped object.
    

## SimpleLazyObject {doc}

    A lazy object initialized from any function.

    Designed for compound objects of unknown type. For builtins or objects of
    known type, use django.utils.functional.lazy.
    

## SimpleLazyObject.__init__ {doc}

        Pass in a callable that returns the object to be wrapped.

        If copies are made of the resulting SimpleLazyObject, which can happen
        in various circumstances within Django, then you must ensure that the
        callable can be safely run more than once and will return the same
        value.
        

## SimpleLazyObject.__repr__ {lead}
Return a meaningful representation of the lazy object for debugging
without evaluating the wrapped object.

## SimpleLazyObject.__copy__#if:self._wrapped is empty/return {lead}
If uninitialized, copy the wrapper. Use SimpleLazyObject, not
self.__class__, because the latter is proxied.

## SimpleLazyObject.__copy__#if:self._wrapped is empty/else/return {lead}
If initialized, return a copy of the wrapped object.

## SimpleLazyObject.__deepcopy__#if:self._wrapped is empty/assign:result {lead}
We have to use SimpleLazyObject, not self.__class__, because the
latter is proxied.
