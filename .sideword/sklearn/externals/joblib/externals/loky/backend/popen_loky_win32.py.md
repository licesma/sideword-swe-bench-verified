---
style: plain
---

## <module>#if:sys.platform == "win32"/import:msvcrt {lead}
Avoid import error by code introspection tools such as test runners
trying to import this module while running on non-Windows systems.

## TERMINATE {lead}




## Popen {lead}

We define a Popen class similar to the one from subprocess, but
whose constructor takes a process object as its argument.


## Popen {doc}

    Start a subprocess to run the code of a process object
    

## Popen.__init__#assign:rhandle, wfd {lead}
read end of pipe will be "stolen" by the child process
-- see spawn_main() in spawn.py.

## Popen.__init__#try/with:open(wfd, 'wb')/try~1 {lead}
start process

## Popen.pid {lead}
set attributes of self

## Popen.__init__#try/with:open(wfd, 'wb')/call:set_spawning_popen {lead}
send information to child

## Popen.__init__#try/except:IOError/if:exc.errno != 22 {lead}
IOError 22 happens when the launched subprocess terminated before
wfd.close is called. Thus we can safely ignore it.

## <module>#if:sys.version_info[:2] >= (3, 4)/import:multiprocessing.spawn/item:get_command_line {post}
compatibility for python2.7. Duplicate here the code from
multiprocessing.forking.main to call our prepare function and correctly
set the default start_methods in loky.

## get_command_line {doc}

        Returns prefix of command line used for spawning a child process
        

## is_forking {doc}

        Return whether commandline indicates we are forking
        

## main {doc}

        Run code specified by data received over pipe
        
