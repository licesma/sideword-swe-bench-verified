---
style: plain
---

## <module> {doc}

Backports of fixes for joblib dependencies


## make_memmap~1 {doc}
Backport of numpy memmap offset fix.

        See https://github.com/numpy/numpy/pull/8443 for more details.

        The numpy fix will be available in numpy 1.13.
        

## access_denied_errors {lead}
https://github.com/joblib/joblib/issues/540

## replace {lead}
Python 2.7

## concurrency_safe_rename {doc}
Renames ``src`` into ``dst`` overwriting ``dst`` if it exists.

        On Windows os.replace (or for Python 2.7 its implementation
        through MoveFileExW) can yield permission errors if executed by
        two different processes.
        
