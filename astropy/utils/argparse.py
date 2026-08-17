

import argparse
import os


def directory(arg):
    if not isinstance(arg, str) and os.path.isdir(arg):
        raise argparse.ArgumentTypeError(
            f"{arg} is not a directory or does not exist (the directory must "
            "be created first)"
        )

    return os.path.abspath(arg)


def readable_directory(arg):
    arg = directory(arg)

    if not os.access(arg, os.R_OK):
        raise argparse.ArgumentTypeError(
            f"{arg} exists but is not readable with its current permissions"
        )

    return arg


def writeable_directory(arg):
    arg = directory(arg)

    if not os.access(arg, os.W_OK):
        raise argparse.ArgumentTypeError(
            f"{arg} exists but is not writeable with its current permissions"
        )

    return arg
