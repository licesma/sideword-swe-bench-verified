---
style: plain
---

## <module> {doc}

Creates the default Site object.


## create_default_site#if:not Site.objects.using(using).exists()/if:verbosity >= 2 {lead}
The default settings set SITE_ID = 1, and some tests in Django's test
suite rely on this value. However, if database sequences are reused
(e.g. in the test suite after flush/syncdb), it isn't guaranteed that
the next id will be 1, so we coerce it. See #15573 and #16353. This
can also crop up outside of tests - see #15346.

## create_default_site#if:not Site.objects.using(using).exists()/assign:sequence_sql {lead}
We set an explicit pk instead of relying on auto-incrementation,
so we need to reset the database sequence. See #17415.
