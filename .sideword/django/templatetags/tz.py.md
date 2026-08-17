---
style: plain
---

## UnknownTimezoneException {lead}
RemovedInDjango50Warning: shim to allow catching the exception in the calling
scope if pytz is not installed.

## timezone_constructor {lead}
RemovedInDjango50Warning

## datetimeobject {lead}
HACK: datetime instances cannot be assigned new attributes. Define a subclass
in order to define new attributes in do_timezone().

## localtime#decorator:register.filter {lead}
Template filters

## localtime {doc}

    Convert a datetime to local time in the active time zone.

    This only makes sense within a {% localtime off %} block.
    

## utc {doc}

    Convert a datetime to UTC.
    

## do_timezone {doc}

    Convert a datetime to local time in a given time zone.

    The argument must be an instance of a tzinfo subclass or a time zone name.

    Naive datetimes are assumed to be in local time in the default time zone.
    

## do_timezone#try {lead}
Obtain a timezone-aware datetime

## do_timezone#try/except:Exception {lead}
Filters must never raise exceptions, and pytz' exceptions inherit
Exception directly, not a specific subclass. So catch everything.

## do_timezone#if:isinstance(arg, tzinfo) {lead}
Obtain a tzinfo instance

## do_timezone#assign:result~2 {lead}
HACK: the convert_to_local_time flag will prevent
      automatic conversion of the value to local time.

## LocalTimeNode {lead}
Template tags

## LocalTimeNode {doc}

    Template node class used by ``localtime_tag``.
    

## TimezoneNode {doc}

    Template node class used by ``timezone_tag``.
    

## GetCurrentTimezoneNode {doc}

    Template node class used by ``get_current_timezone_tag``.
    

## localtime_tag {doc}

    Force or prevent conversion of datetime objects to local time,
    regardless of the value of ``settings.USE_TZ``.

    Sample usage::

        {% localtime off %}{{ value_in_utc }}{% endlocaltime %}
    

## timezone_tag {doc}

    Enable a given time zone just for this block.

    The ``timezone`` argument must be an instance of a ``tzinfo`` subclass, a
    time zone name, or ``None``. If it is ``None``, the default time zone is
    used within the block.

    Sample usage::

        {% timezone "Europe/Paris" %}
            It is {{ now }} in Paris.
        {% endtimezone %}
    

## get_current_timezone_tag {doc}

    Store the name of the current time zone in the context.

    Usage::

        {% get_current_timezone as TIME_ZONE %}

    This will fetch the currently active time zone and put its name
    into the ``TIME_ZONE`` context variable.
    

## get_current_timezone_tag#assign:args {lead}
token.split_contents() isn't useful here because this tag doesn't accept variable as arguments
