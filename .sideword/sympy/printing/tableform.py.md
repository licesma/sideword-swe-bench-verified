---
style: plain
---

## TableForm.__init__#if:isinstance(data, Matrix) {lead}
We only support 2D data. Check the consistency:

## TableForm.__init__#assign:pad~1 {lead}
fill out any short lines

## TableForm.as_str#return {lead}
XXX obsolete ?

## TableForm._sympystr#for:line in self._lines/for:i in range(self._w)/assign:s {lead}
Format the item somehow if needed:

## TableForm._sympystr#if:self._headings[0]~1 {lead}
Check heading:

## TableForm._sympystr#if:self._headings[1]~1/for:i in range(self._w)/assign:s {lead}
Format the item somehow if needed:

## TableForm._sympystr#return/arg:s {trail}
don't include trailing newline

## TableForm._latex {doc}

        Returns the string representation of 'self'.
        

## TableForm._latex#if:self._headings[1]~1 {lead}
Check heading:

## TableForm._latex#if:self._headings[1]~1/for:i in range(self._w)/call:new_line.append {lead}
Format the item somehow if needed:
