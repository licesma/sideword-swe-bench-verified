---
style: plain
---

## <module>#import:os {lead}
\##############################################################################
Launch a subprocess using forkexec and make sure only the needed fd are
shared in the two process.

author: Thomas Moreau and Olivier Grisel


## close_fds {doc}
Close all the file descriptors except those in keep_fds.

## close_fds#assign:keep_fds {lead}
Make sure to keep stdout and stderr open for logging purpose

## close_fds#try {lead}
We try to retrieve all the open fds
