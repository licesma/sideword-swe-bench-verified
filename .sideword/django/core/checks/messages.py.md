---
style: plain
---

## DEBUG {lead}
Levels

## CheckMessage.__str__#if:self.obj is None/elif:isinstance(self.obj, models.base.ModelBase)/assign:obj {lead}
We need to hardcode ModelBase and Field cases because its __str__
method doesn't return "applabel.modellabel" and cannot be changed.
