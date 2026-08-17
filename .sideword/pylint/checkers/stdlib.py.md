---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Checkers for various standard library functions.

## LRU_CACHE#item:"functools.lru_cache" {trail}
Inferred for @lru_cache

## LRU_CACHE#item:"functools._lru_cache_wrapper.wrapper" {trail}
Inferred for @lru_cache() on >= Python 3.8

## LRU_CACHE#item:"functools.lru_cache.decorating_function" {trail}
Inferred for @lru_cache() on <= Python 3.7

## DEPRECATED_ARGUMENTS {lead}
For modules, see ImportsChecker

## _check_mode_str#if:not isinstance(mode, str) {lead}
check type

## _check_mode_str#assign:modes {lead}
check syntax

## _check_mode_str#assign:reading {lead}
check logic

## StdlibChecker.__init__#for:since_vers, decorator_list in DEPRECATED_DECORATORS.items() {post}
Modules are checked by the ImportsChecker, because the list is
synced with the config argument deprecated-modules

## StdlibChecker.visit_call {doc}
Visit a Call node.

## StdlibChecker._check_lru_cache_decorators {doc}
Check if instance methods are decorated with functools.lru_cache.

## StdlibChecker._check_lru_cache_decorators#for:d_node in decorators.nodes/try/for:infered_node in d_node.infer()/if:q_name in LRU_CACHE and isinstance(d_node, nodes.Call) {lead}
Check if there is a maxsize argument set to None in the call

## StdlibChecker._check_datetime {doc}
Check that a datetime was inferred, if so, emit boolean-datetime warning.

## StdlibChecker._check_open_call {doc}
Various checks for an open call.
