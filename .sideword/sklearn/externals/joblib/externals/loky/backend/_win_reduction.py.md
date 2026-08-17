---
style: plain
---

## <module>#import:os {lead}
\##############################################################################
Extra reducers for Windows system and connections objects

author: Thomas Moreau and Olivier Grisel

adapted from multiprocessing/reduction.py (17/02/2017)
 * Add adapted reduction for LokyProcesses and socket/PipeConnection


## DupHandle.__init__#if:pid is None {lead}
duplicate handle for process with given pid

## DupHandle.detach#if:self._pid == os.getpid() {lead}
retrieve handle from process which currently owns it

## <module>#if:sys.version_info[:2] >= (3, 4) and sys.platform == 'win32'/elif:sys.platform == 'win32'/import:multiprocessing.reduction {lead}
Older Python versions
