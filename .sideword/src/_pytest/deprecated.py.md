---
style: plain
---

## <module> {doc}
Deprecation messages and bits of code used elsewhere in the codebase that
is planned to be removed in the next pytest release.

Keeping it in a central location makes it easy to track what is deprecated and should
be removed when the time comes.

All constants defined in this module should be either instances of
:class:`PytestWarning`, or :class:`UnformattedWarning`
in case of warnings which need to format their messages.


## DEPRECATED_EXTERNAL_PLUGINS {lead}
set of plugins which have been integrated into the core; we use this list to ignore
them during registration to avoid conflicts

## YIELD_FIXTURE {lead}
This can be* removed pytest 8, but it's harmless and common, so no rush to remove.
* If you're in the future: "could have been".

## PRIVATE {lead}
This deprecation is never really meant to be removed.

## check_ispytest {lead}
You want to make some `__init__` or function "private".

  def my_private_function(some, args):
      ...

Do this:

  def my_private_function(some, args, *, _ispytest: bool = False):
      check_ispytest(_ispytest)
      ...

Change all internal/allowed calls to

  my_private_function(some, args, _ispytest=True)

All other calls will get the default _ispytest=False and trigger
the warning (possibly error in the future).
