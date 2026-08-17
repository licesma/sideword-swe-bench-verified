#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os.path

try:
    from certifi import where
except ImportError:
    def where():
        return os.path.join(os.path.dirname(__file__), 'cacert.pem')

if __name__ == '__main__':
    print(where())
