---
style: plain
---

## <module> {doc}

Timezone-related classes and functions.


## ZERO {lead}
UTC and local time zones

## FixedOffset {doc}

    Fixed offset in minutes east from UTC. Taken from Python's docs.

    Kept as close as possible to the reference version. __init__ was changed
    to make its arguments optional, according to Python's requirement that
    tzinfo subclasses can be instantiated without arguments.
    

## get_fixed_timezone {doc}

    Returns a tzinfo instance with a fixed offset from UTC.
    

## get_default_timezone#decorator:lru_cache.lru_cache {lead}
In order to avoid accessing settings at compile time,
wrap the logic in a function and cache the result.

## get_default_timezone {doc}

    Returns the default time zone as a tzinfo instance.

    This is the time zone defined by settings.TIME_ZONE.
    

## get_default_timezone_name {lead}
This function exists for consistency with get_current_timezone_name

## get_default_timezone_name {doc}

    Returns the name of the default time zone.
    

## get_current_timezone {doc}

    Returns the currently active time zone as a tzinfo instance.
    

## get_current_timezone_name {doc}

    Returns the name of the currently active time zone.
    

## _get_timezone_name {doc}

    Returns the name of ``timezone``.
    

## _get_timezone_name#try/return {lead}
for pytz timezones

## _get_timezone_name#try/except:AttributeError/return {lead}
for regular tzinfo objects

## activate {lead~1}
Timezone selection functions.

## activate {lead~2}
These functions don't change os.environ['TZ'] and call time.tzset()
because it isn't thread safe.

## activate {doc}

    Sets the time zone for the current thread.

    The ``timezone`` argument must be an instance of a tzinfo subclass or a
    time zone name.
    

## deactivate {doc}

    Unsets the time zone for the current thread.

    Django will then use the time zone defined by settings.TIME_ZONE.
    

## override {doc}

    Temporarily set the time zone for the current thread.

    This is a context manager that uses ``~django.utils.timezone.activate()``
    to set the timezone on entry, and restores the previously active timezone
    on exit.

    The ``timezone`` argument must be an instance of a ``tzinfo`` subclass, a
    time zone name, or ``None``. If it is ``None``, Django enables the default
    time zone.
    

## template_localtime {lead}
Templates

## template_localtime {doc}

    Checks if value is a datetime and converts it to local time if necessary.

    If use_tz is provided and is not None, that will force the value to
    be converted (or not), overriding the value of settings.USE_TZ.

    This function is designed for use by the template engine.
    

## localtime {lead}
Utilities

## localtime {doc}

    Converts an aware datetime.datetime to local time.

    Only aware datetimes are allowed. When value is omitted, it defaults to
    now().

    Local time is defined by the current time zone, unless another time zone
    is specified.
    

## localtime#if:is_naive(value) {lead}
Emulate the behavior of astimezone() on Python < 3.6.

## localtime#if:hasattr(timezone, 'normalize')/assign:value {lead}
This method is available for pytz time zones.

## localdate {doc}

    Convert an aware datetime to local time and return the value's date.

    Only aware datetimes are allowed. When value is omitted, it defaults to
    now().

    Local time is defined by the current time zone, unless another time zone is
    specified.
    

## now {doc}

    Returns an aware or naive datetime.datetime, depending on settings.USE_TZ.
    

## now#if:settings.USE_TZ/return {lead}
timeit shows that datetime.now(tz=utc) is 24% slower

## is_aware {lead}
By design, these four functions don't perform any checks on their arguments.
The caller should ensure that they don't receive an invalid value like None.

## is_aware {doc}

    Determines if a given datetime.datetime is aware.

    The concept is defined in Python's docs:
    http://docs.python.org/library/datetime.html#datetime.tzinfo

    Assuming value.tzinfo is either None or a proper datetime.tzinfo,
    value.utcoffset() implements the appropriate logic.
    

## is_naive {doc}

    Determines if a given datetime.datetime is naive.

    The concept is defined in Python's docs:
    http://docs.python.org/library/datetime.html#datetime.tzinfo

    Assuming value.tzinfo is either None or a proper datetime.tzinfo,
    value.utcoffset() implements the appropriate logic.
    

## make_aware {doc}

    Makes a naive datetime.datetime in a given time zone aware.
    

## make_aware#if:hasattr(timezone, 'localize')/return {lead}
This method is available for pytz time zones.

## make_aware#if:hasattr(timezone, 'localize')/else/if:is_aware(value) {lead}
Check that we won't overwrite the timezone of an aware datetime.

## make_aware#if:hasattr(timezone, 'localize')/else/return {lead}
This may be wrong around DST changes!

## make_naive {doc}

    Makes an aware datetime.datetime naive in a given time zone.
    

## make_naive#if:is_naive(value) {lead}
Emulate the behavior of astimezone() on Python < 3.6.

## make_naive#if:hasattr(timezone, 'normalize')/assign:value {lead}
This method is available for pytz time zones.
