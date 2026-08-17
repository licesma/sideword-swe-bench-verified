---
style: plain
---

## <module>#try {lead}
NOTE: First try _dev.scm_version if it exists and setuptools_scm is installed
This file is not included in astropy wheels/tarballs, so otherwise it will
fall back on the generated _version module.

## split_version {lead}
We use Version to define major, minor, micro, but ignore any suffixes.

## <module>#del:split_version {trail}
clean up namespace.
