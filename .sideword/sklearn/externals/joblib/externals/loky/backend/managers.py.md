---
style: plain
---

## <module> {lead}
\##############################################################################
compat for UNIX 2.7 and 3.3
Manager with LokyContext server.
This avoids having a Manager using fork and breaks the fd.

author: Thomas Moreau and Olivier Grisel

based on multiprocessing/managers.py (17/02/2017)
 * Overload the start method to use LokyContext and launch a loky subprocess


## LokyManager.start {doc}
Spawn a server process for this manager object

## LokyManager.start#assign:reader, writer {lead}
pipe over which we will retrieve address of server

## LokyManager._process {lead}
spawn process which runs a server

## LokyManager.start#call:writer.close {lead}
get address of server

## LokyManager.start#assign:self._state.value {lead}
register a finalizer
