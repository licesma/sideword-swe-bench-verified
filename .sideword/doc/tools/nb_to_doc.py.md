---
style: plain
---

## <module> {doc}
Execute a .ipynb file, write out a processed .rst and clean .ipynb.

Some functions in this script were copied from the nbstripout tool:

Copyright (c) 2015 Min RK, Florian Rathgeber, Michael McNeil Forbes
2019 Casper da Costa-Luis

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.



## strip_output {doc}

    Strip the outputs, execution count/prompt number and miscellaneous
    metadata from a notebook object, unless specified to keep either the
    outputs or counts.
    

## strip_output#for:cell in nb.cells/for:output_style in ['collapsed', 'scrolled'] {lead}
Always remove this metadata

## <module>#if:__name__ == "__main__"/assign:_, fpath, outdir {lead}
Get the desired ipynb file path and parse into components

## <module>#if:__name__ == "__main__"/with:open(fpath) {lead}
Read the notebook

## kernel {lead}
Run the notebook

## <module>#if:__name__ == "__main__"/for:cell in nb.get("cells", {}) {lead}
Remove plain text execution result outputs

## exp {lead}
Convert to .rst formats

## <module>#if:__name__ == "__main__"/assign:nb {lead}
Clean the output on the notebook and save a .ipynb back to disk

## rst_path {lead}
Write the .rst file

## imdir {lead}
Write the individual image outputs
