from __future__ import absolute_import
from __future__ import division
from __future__ import print_function

import os
import sys
from glob import glob


class FastFilesCompleter(object):

    def __init__(self, directories=True):
        self.directories = directories

    def __call__(self, prefix, **kwargs):
        if os.path.sep in prefix[1:]:
            prefix_dir = len(os.path.dirname(prefix) + os.path.sep)
        else:
            prefix_dir = 0
        completion = []
        globbed = []
        if "*" not in prefix and "?" not in prefix:
            if not prefix or prefix[-1] == os.path.sep:
                globbed.extend(glob(prefix + ".*"))
            prefix += "*"
        globbed.extend(glob(prefix))
        for x in sorted(globbed):
            if os.path.isdir(x):
                x += "/"
            completion.append(x[prefix_dir:])
        return completion


if os.environ.get("_ARGCOMPLETE"):
    try:
        import argcomplete.completers
    except ImportError:
        sys.exit(-1)
    filescompleter = FastFilesCompleter()

    def try_argcomplete(parser):
        argcomplete.autocomplete(parser, always_complete_options=False)


else:

    def try_argcomplete(parser):
        pass

    filescompleter = None
