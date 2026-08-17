---
style: plain
---

## <module>#import:os {lead}
\##############################################################################
Popen for LokyProcess.

author: Thomas Moreau and Olivier Grisel


## _DupFd {lead}

Wrapper for an fd used while launching a process


## <module>#if:sys.platform != "win32"~2/call:__all__.append {lead}

Start child process using subprocess.Popen


## Popen.poll#if:self.returncode is None/while:True/try/except:OSError/return {lead}
Child process not yet created. See #1731717
e.errno == errno.ECHILD == 10

## Popen.wait#if:self.returncode is None/return {lead}
This shouldn't block if wait() returned successfully.

## Popen._launch#try~2/assign:child_r, parent_w {post}
for fd in self._fds:
    _mk_inheritable(fd)
