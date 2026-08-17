---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Handles the "VOUnit" unit format.


## VOUnit {doc}

    The IVOA standard for units used by the VO.

    This is an implementation of `Units in the VO 1.0
    <http://www.ivoa.net/documents/VOUnits/>`_.
    

## VOUnit.parse#if:s.count('/') > 1 and s.count('/') - len(re.findall(r'\(\d+/\d+\)', s)) > 1 {lead}
Check for excess solidi, but exclude fractional exponents (allowed)

## VOUnit._get_unit_name#if:isinstance(unit, core.PrefixUnit) {lead}
The da- and d- prefixes are discouraged.  This has the
effect of adding a scale to value in the result.

## VOUnit.to_string#assign:unit {lead}
Remove units that aren't known to the format
