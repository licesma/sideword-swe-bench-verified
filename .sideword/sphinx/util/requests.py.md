---
style: plain
---

## <module> {doc}

    sphinx.util.requests
    ~~~~~~~~~~~~~~~~~~~~

    Simple requests package loader

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#try~1/except:ImportError/import:urllib3.exceptions {lead}
python-requests package in Debian jessie does not provide ``requests.packages.urllib3``.
So try to import the exceptions from urllib3 package.

## <module>#try~2/except:ImportError/try/import:urllib3.exceptions {lead}
for Debian-jessie

## InsecureRequestWarning {lead}
for requests < 2.4.0

## is_ssl_error {doc}
Check an exception is SSLError.

## ignore_insecure_warning#with:warnings.catch_warnings()/if:not kwargs.get('verify') and InsecureRequestWarning/call:warnings.filterwarnings {lead}
ignore InsecureRequestWarning if verify=False

## _get_tls_cacert {doc}
Get additional CA cert for a specific URL.

    This also returns ``False`` if verification is disabled.
    And returns ``True`` if additional CA cert not found.
    

## get {doc}
Sends a GET request like requests.get().

    This sets up User-Agent header and TLS verification automatically.

## head {doc}
Sends a HEAD request like requests.head().

    This sets up User-Agent header and TLS verification automatically.
