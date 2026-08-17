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

## system_default_viewer {doc}
 Open fname with the default system viewer.

    In practice, it is impossible for python to know when the system viewer is
    done. For this reason, we ensure the passed file will not be deleted under
    it, and this function does not attempt to block.
    

## system_default_viewer#with:tempfile.NamedTemporaryFile(prefix='sympy-preview-', suffix=os.path.splitext(fname)[1], delete=False) {lead}
copy to a new temporary file that will not be deleted

## _get_latex_main {doc}

    Generate string of a LaTeX document rendering ``expr``.
    

## preview#if:viewer is None and output == "png" {lead}
pyglet is the default for png

## preview#if:viewer is None~1 {lead}
look up a known application

## preview#if:viewer is None~1/assign:candidates {lead}
sorted in order from most pretty to most ugly
very discussable, but indeed 'gv' looks awful :)

## preview#if:viewer is None~2 {lead}
otherwise, use the system default for file association

## preview#with:tempfile.TemporaryDirectory()/if:output != "dvi"/assign:commandnames {lead}
in order of preference

## preview#with:tempfile.TemporaryDirectory()/if:output != "dvi"/for:cmd_variant in cmd_variants {lead}
find an appropriate command
