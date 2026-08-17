---
style: plain
---

## <module> {doc}

=============
Multipage PDF
=============

This is a demo of creating a pdf file with several pages,
as well as adding metadata and annotations to pdf files.

If you want to use a multipage pdf file using LaTeX, you need
to use `from matplotlib.backends.backend_pgf import PdfPages`.
This version however does not support `attach_note`.


## <module>#with:PdfPages('multipage_pdf.pdf') {lead}
Create the PdfPages object to which we will save the pages:
The with statement makes sure that the PdfPages object is closed properly at
the end of the block, even if an Exception occurs.

## <module>#with:PdfPages('multipage_pdf.pdf')/call:pdf.savefig~1 {trail}
saves the current figure into a pdf page

## <module>#with:PdfPages('multipage_pdf.pdf')/call:plt.rc~1 {lead}
if LaTeX is not installed or error caught, change to `usetex=False`

## <module>#with:PdfPages('multipage_pdf.pdf')/call:pdf.attach_note/arg:"plot of sin(x)" {trail}
you can add a pdf note to

## <module>#with:PdfPages('multipage_pdf.pdf')/call:pdf.attach_note/arg:"plot of sin(x)" {post}
attach metadata to a page

## <module>#with:PdfPages('multipage_pdf.pdf')/call:pdf.savefig~3/arg:fig {trail}
or you can pass a Figure object to pdf.savefig

## d {lead}
We can also set the file's metadata via the PdfPages object:
