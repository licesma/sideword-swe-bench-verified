---
style: plain
---

## <module> {doc}

===========
Basic Units
===========



## ConvertAllProxy.__call__#for:a in args/if:hasattr(a, 'get_unit') and not hasattr(a, 'convert_to')/return {lead}
If this argument has a unit type but no conversion ability,
this operation is prohibited.

## TaggedValue.__new__#assign:value_class {lead}
generate a new subclass for value

## TaggedValue.__iter__#return {lead}
Return a generator expression rather than use `yield`, so that
TypeError is raised by iter(self) if appropriate when checking for
iterability.

## rad_fn {lead}
radians formatting

## BasicUnitConverter.axisinfo {doc}
Return AxisInfo instance for x and unit.

## BasicUnitConverter.default_units {doc}
Return the default unit for x or None.
