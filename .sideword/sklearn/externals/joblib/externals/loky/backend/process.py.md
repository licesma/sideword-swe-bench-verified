---
style: plain
---

## <module>#import:os {lead}
\##############################################################################
LokyProcess implementation

authors: Thomas Moreau and Olivier Grisel

based on multiprocessing/process.py  (17/02/2017)
* Add some compatibility function for python2.7 and 3.3


## LokyProcess.start {doc}

            Start child process
            

## LokyProcess.sentinel {doc}

            Return a file descriptor (Unix) or handle (Windows) suitable for
            waiting for process termination.
            

## LokyProcess.authkey~2 {doc}

            Set authorization key of process
            

## AuthenticationKey {lead}

We subclass bytes to avoid accidental transmission of auth keys over network

