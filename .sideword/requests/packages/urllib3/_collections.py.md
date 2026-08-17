---
style: sphinx
---

## <module>#try~1/except:ImportError {trail}
Platform-specific: No threads available

## <module>#try~2 {trail}
Python 2.7+

## RecentlyUsedContainer {doc}

    Provides a thread-safe dict-like container which maintains up to
    ``maxsize`` keys while throwing away the least-recently-used keys beyond
    ``maxsize``.

    :param maxsize:
        Maximum number of recent elements to retain.

    :param dispose_func:
        Every time an item is evicted from the container,
        ``dispose_func(value)`` is called.  Callback which will get called
    

## RecentlyUsedContainer.__getitem__#with:self.lock {lead}
Re-insert the item, moving it to the end of the eviction line.

## RecentlyUsedContainer.__setitem__#with:self.lock/assign:evicted_value {lead}
Possibly evict the existing value of 'key'

## RecentlyUsedContainer.__setitem__#with:self.lock/if:len(self._container) > self._maxsize {lead}
If we didn't evict an existing value, we might have to evict the
least recently used item from the beginning of the container.

## RecentlyUsedContainer.clear#with:self.lock/assign:values {lead}
Copy pointers to all values, then wipe the mapping

## HTTPHeaderDict#if:not PY3 {trail}
Python 2

## HTTPHeaderDict.__iter__#for:vals in self._container.values() {lead}
Only provide the originally cased names

## HTTPHeaderDict.pop {doc}
D.pop(k[,d]) -> v, remove specified key and return the corresponding value.
          If key is not found, d is returned if given, otherwise KeyError is raised.
        

## HTTPHeaderDict.pop#try {lead}
Using the MutableMapping function directly fails due to the private marker.
Using ordinary dict.pop would expose the internal structures.
So let's reinvent the wheel.

## HTTPHeaderDict.add#assign:vals {lead}
Keep the common case aka no item present as fast as possible

## HTTPHeaderDict.add#if:new_vals is not vals/if:isinstance(vals, list) {lead}
new_vals was not inserted, as there was a previous one

## HTTPHeaderDict.add#if:new_vals is not vals/if:isinstance(vals, list)/call:vals.append {lead}
If already several items got inserted, we have a list

## HTTPHeaderDict.add#if:new_vals is not vals/if:isinstance(vals, list)/else/assign:self._container[key_lower] {lead}
vals should be a tuple then, i.e. only one item so far
Need to convert the tuple to list for further extension

## HTTPHeaderDict.extend {doc}
Generic import function for any type of header-like object.
        Adapted version of MutableMapping.update in order to insert items
        with self.add instead of self.__setitem__
        

## HTTPHeaderDict.getlist {doc}
Returns a list of all the values for the named field. Returns an
        empty list if the key doesn't exist.

## HTTPHeaderDict.getheaders {lead}
Backwards compatibility for httplib

## HTTPHeaderDict._copy_from#for:key in other/if:isinstance(val, list)/assign:val {lead}
Don't need to convert tuples

## HTTPHeaderDict.iteritems {doc}
Iterate over all header lines, including duplicate ones.

## HTTPHeaderDict.itermerged {doc}
Iterate over all headers, merging duplicate ones together.

## HTTPHeaderDict.from_httplib {trail}
Python 2

## HTTPHeaderDict.from_httplib {doc}
Read headers from a Python 2 httplib message object.

## HTTPHeaderDict.from_httplib#assign:headers {lead}
python2.7 does not expose a proper API for exporting multiheaders
efficiently. This function re-reads raw lines from the message
object and extracts the multiheaders properly.
