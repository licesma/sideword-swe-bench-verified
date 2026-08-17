---
style: plain
---

## <module> {doc}

Check that all .whl files in the dist folder have the correct LICENSE files
included.

To run:
    $ python3 setup.py bdist_wheel
    $ ./ci/check_wheel_licenses.py

