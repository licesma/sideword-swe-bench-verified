#!/usr/bin/env python
from setuptools import setup

try:
    setup(use_scm_version=True)
except LookupError as e:
    if not str(e).startswith("setuptools-scm was unable to detect version"):
        raise
    setup(version="999")
