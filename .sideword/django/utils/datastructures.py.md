---
style: plain
---

## OrderedSet {doc}

    A set which keeps the ordering of the inserted items.
    Currently backs onto OrderedDict.
    

## OrderedSet.__nonzero__ {trail}
Python 2 compatibility

## MultiValueDict.__getitem__ {doc}

        Returns the last data value for this key, or [] if it's an empty list;
        raises KeyError if not found.
        

## MultiValueDict.get {doc}

        Returns the last data value for the passed key. If key doesn't exist
        or value is an empty list, then default is returned.
        

## MultiValueDict._getlist {doc}

        Return a list of values for the key.

        Used internally to manipulate values list. If force_list is True,
        return a new copy of values.
        

## MultiValueDict.getlist {doc}

        Return the list of values for the key. If key doesn't exist, return a
        default value.
        

## MultiValueDict.setdefault#if:key not in self/assign:self[key] {post}
Do not return default here because __setitem__() may store
another value -- QueryDict.__setitem__() does. Look it up.

## MultiValueDict.setlistdefault#if:key not in self/call:self.setlist/arg:key {post}
Do not return default_list here because setlist() may store
another value -- QueryDict.setlist() does. Look it up.

## MultiValueDict.appendlist {doc}
Appends an item to the internal list associated with key.

## MultiValueDict._iteritems {doc}

        Yields (key, value) pairs, where value is the last item in the list
        associated with the key.
        

## MultiValueDict._iterlists {doc}
Yields (key, list) pairs.

## MultiValueDict._itervalues {doc}
Yield the last value on every key list.

## MultiValueDict.copy {doc}
Returns a shallow copy of this object.

## MultiValueDict.update {doc}

        update() extends rather than replaces existing key lists.
        Also accepts keyword args.
        

## MultiValueDict.dict {doc}

        Returns current object as a dict with singular values.
        

## ImmutableList.__delitem__ {lead}
All list mutation functions complain.

## DictWrapper {doc}

    Wraps accesses to a dictionary so that certain values (those starting with
    the specified prefix) are passed through a function before being returned.
    The prefix is removed before looking up the real value.

    Used by the SQL construction code to ensure that values are correctly
    quoted before being used.
    

## DictWrapper.__getitem__ {doc}

        Retrieves the real value after stripping the prefix string (if
        present). If the prefix is present, pass the value through self.func
        before returning, otherwise return the raw value.
        
