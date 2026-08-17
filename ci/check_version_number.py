#!/usr/bin/env python3

import matplotlib

import sys

EXIT_SUCCESS = 0
EXIT_FAILURE = 1


print(f"Version {matplotlib.__version__} installed")
if matplotlib.__version__[0] == "0":
    sys.exit(EXIT_FAILURE)
sys.exit(EXIT_SUCCESS)
