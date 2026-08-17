---
style: plain
---

## <module> {lead}
These are versions of the functions in django.utils.translation.trans_real
that don't actually do anything. This is purely for performance, so that
settings.USE_I18N = False can use this module rather than trans_real.py.
