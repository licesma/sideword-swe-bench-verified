---
style: plain
---

## RangeField.__init__#if:hasattr(self, 'base_field') {lead}
Initializing base_field here ensures that its model matches the model for self.

## RangeField.to_python#if:isinstance(value, six.string_types)/assign:vals {lead}
Assume we're deserializing
