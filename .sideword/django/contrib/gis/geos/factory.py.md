---
style: plain
---

## fromfile {doc}

    Given a string file name, returns a GEOSGeometry. The file may contain WKB,
    WKT, or HEX.
    

## fromfile#if:isinstance(file_h, str) {lead}
If given a file name, get a real handle.

## fromfile#if:isinstance(buf, bytes) {lead}
If we get WKB need to wrap in memoryview(), so run through regexes.

## fromstr {doc}
Given a string value, return a GEOSGeometry object.
