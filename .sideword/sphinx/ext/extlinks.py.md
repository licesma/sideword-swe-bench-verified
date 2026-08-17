---
style: plain
---

## <module> {doc}
Extension to save typing and prevent hard-coding of base URLs in reST files.

This adds a new config value called ``extlinks`` that is created like this::

   extlinks = {'exmpl': ('https://example.invalid/%s.html', caption), ...}

Now you can use e.g. :exmpl:`foo` in your documents.  This will create a
link to ``https://example.invalid/foo.html``.  The link caption depends on
the *caption* value given:

- If it is ``None``, the caption will be the full URL.
- If it is a string, it must contain ``%s`` exactly once.  In this case the
  caption will be *caption* with the role content substituted for ``%s``.

You can also give an explicit caption, e.g. :exmpl:`Foo <foo>`.

Both, the url string and the caption string must escape ``%`` as ``%%``.


## ExternalLinksChecker {doc}

    For each external link, check if it can be replaced by an extlink.

    We treat each ``reference`` node without ``internal`` attribute as an external link.
    

## ExternalLinksChecker.check_uri {doc}

        If the URI in ``refnode`` has a replacement in ``extlinks``,
        emit a warning with a replacement suggestion.
        

## ExternalLinksChecker.check_uri#for:alias, (base_uri, _caption) in self.app.config.extlinks.items()/if:match and match.groupdict().get('value') and '/' not in match.groupdict()['value']/assign:msg {lead}
build a replacement suggestion

## make_link_role.role {lead}
Check whether we have base_url and caption strings have an '%s' for
expansion.  If not, fall back the the old behaviour and use the string as
a prefix.
Remark: It is an implementation detail that we use Pythons %-formatting.
So far we only expose ``%s`` and require quoting of ``%`` using ``%%``.
