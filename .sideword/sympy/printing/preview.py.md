---
style: plain
---

## preview#if:viewer is None/if:output == "png"/else/assign:candidates {lead}
sorted in order from most pretty to most ugly
very discussable, but indeed 'gv' looks awful :)
TODO add candidates for windows to list

## preview#try/try/if:os.name == 'nt' {lead}
Avoid showing a cmd.exe window when running this
on Windows

## preview#try/try/if:os.name == 'nt'/assign:creation_flag {trail}
CREATE_NO_WINDOW

## preview#try/try/if:os.name == 'nt'/else/assign:creation_flag {trail}
Default value

## preview#try/if:output != "dvi"/try~2/if:os.name == 'nt' {lead}
Avoid showing a cmd.exe window when running this
on Windows

## preview#try/if:output != "dvi"/try~2/if:os.name == 'nt'/assign:creation_flag {trail}
CREATE_NO_WINDOW

## preview#try/if:output != "dvi"/try~2/if:os.name == 'nt'/else/assign:creation_flag {trail}
Default value

## preview#try/if:viewer == "file"/else/try/if:os.name == 'nt' {lead}
Avoid showing a cmd.exe window when running this
on Windows

## preview#try/if:viewer == "file"/else/try/if:os.name == 'nt'/assign:creation_flag {trail}
CREATE_NO_WINDOW

## preview#try/if:viewer == "file"/else/try/if:os.name == 'nt'/else/assign:creation_flag {trail}
Default value

## preview#try/finally/try/call:shutil.rmtree/arg:workdir {trail}
delete directory

## preview#try/finally/try/except:OSError/if:e.errno != 2 {trail}
code 2 - no such file or directory
