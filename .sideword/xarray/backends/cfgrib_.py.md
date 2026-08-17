---
style: plain
---

## ECCODES_LOCK {lead}
FIXME: Add a dedicated lock, even if ecCodes is supposed to be thread-safe
  in most circumstances. See:
      https://confluence.ecmwf.int/display/ECC/Frequently+Asked+Questions

## CfGribDataStore {doc}

    Implements the ``xr.AbstractDataStore`` read-only API for a GRIB file.
    

## CfGribDataStore.__init__#try/except:(ImportError, RuntimeError) {lead}
cfgrib throws a RuntimeError if eccodes is not installed
