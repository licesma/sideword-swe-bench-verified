---
style: plain
---

## _check_output_no_window#if:os.name == 'nt' {lead}
Avoid showing a cmd.exe window when running this
on Windows

## _check_output_no_window#if:os.name == 'nt'/assign:creation_flag {trail}
CREATE_NO_WINDOW

## _check_output_no_window#if:os.name == 'nt'/else/assign:creation_flag {trail}
Default value

## preview#if:viewer is None/if:output == "png"/else/assign:candidates {lead}
sorted in order from most pretty to most ugly
very discussable, but indeed 'gv' looks awful :)
TODO add candidates for windows to list

## preview#with:tempfile.TemporaryDirectory()/if:output != "dvi"/assign:commandnames {lead}
in order of preference

## preview#with:tempfile.TemporaryDirectory()/if:output != "dvi"/for:cmd_variant in cmd_variants {lead}
find an appropriate command
