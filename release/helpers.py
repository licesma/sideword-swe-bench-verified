#!/usr/bin/env python

from subprocess import check_call

def run(*cmdline, cwd=None, env=None):
    return check_call(cmdline, encoding='utf-8', cwd=cwd, env=env)
