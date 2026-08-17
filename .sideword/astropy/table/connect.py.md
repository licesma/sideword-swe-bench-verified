---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## TableRead.__init__#call:super().__init__/arg:instance {post}
uses default global registry

## TableRead.__call__#if:cls is not out.__class__ {lead}
For some readers (e.g., ascii.ecsv), the returned `out` class is not
guaranteed to be the same as the desired output `cls`.  If so,
try coercing to desired class without copying (io.registry.read
would normally do a copy).  The normal case here is swapping
Table <=> QTable.

## TableWrite.__init__#call:super().__init__/arg:instance {post}
uses default global registry
