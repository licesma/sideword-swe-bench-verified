---
style: plain
---

## <module>#import:os {lead}
We need the absolute_import to avoid the local joblib to override the
site one

## <module>#if:_os.environ.get('SKLEARN_SITE_JOBLIB', False) {lead}
An environment variable to use the site joblib

## <module>#if:_os.environ.get('SKLEARN_SITE_JOBLIB', False)/with:_warnings.catch_warnings()/import:joblib~1 {lead}
joblib imports may raise DeprecationWarning on certain Python
versions
