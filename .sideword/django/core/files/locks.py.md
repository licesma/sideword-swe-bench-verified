---
style: plain
---

## _fd {doc}
Get a filedescriptor from something which could be a file or an fd.

## LOCK_SH {trail}
the default

## LOCK_NB {trail}
LOCKFILE_FAIL_IMMEDIATELY

## LOCK_EX {trail}
LOCKFILE_EXCLUSIVE_LOCK

## <module>#if:os.name == 'nt'/if:sizeof(c_ulong) != sizeof(c_void_p) {lead}
--- Adapted from the pyserial project ---
detect size of ULONG_PTR

## _OFFSET {lead}
--- Union inside Structure by stackoverflow:3480240 ---

## LockFileEx {lead}
--- Define function prototypes for extra safety ---

## <module>#if:os.name == 'nt'/else/try/assign:LOCK_SH {trail}
shared lock

## <module>#if:os.name == 'nt'/else/try/assign:LOCK_NB {trail}
non-blocking

## <module>#if:os.name == 'nt'/else/try/except:(ImportError, AttributeError)/assign:LOCK_EX {lead}
File locking is not supported.

## lock~2 {lead}
Dummy functions that don't do anything.

## lock~2#return {lead}
File is not locked

## unlock~2#return {lead}
File is unlocked
