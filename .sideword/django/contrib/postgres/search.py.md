---
style: plain
---

## SearchQueryCombinable.__or__ {lead}
On Combinable, these are not implemented to reduce confusion with Q. In
this case we are actually (ab)using them to do logical combination so
it's consistent with other usage in Django.

## SearchHeadline.as_sql#if:self.options/call:options_params.append {lead}
getquoted() returns a quoted bytestring of the adapted value.
