---
style: plain
---

## <module> {doc}
Prettyprinter by Jurjen Bos.
(I hate spammers: mail me at pietjepuk314 at the reverse of ku.oc.oohay).
All objects have a method that create a "stringPict",
that can be used in the str method for pretty printing.

Updates by Jason Gedge (email <my last name> at cs mun ca)
    - terminal_string() method
    - minor fixes and changes (mostly to prettyForm)

TODO:
    - Allow left/center/right alignment options for above/below and
      top/center/bottom alignment options for left/right


## stringPict {doc}
An ASCII picture.
    The pictures are represented as a list of equal length strings.
    

## stringPict.LINE {lead}
special value for stringPict.below

## stringPict.__init__ {doc}
Initialize from string.
        Multiline strings are centered.
        

## stringPict.picture {lead}
picture is a string that just can be printed

## stringPict.baseline {lead}
baseline is the line number of the "base line"

## stringPict.equalLengths#if:not lines {lead}
empty lines

## stringPict.height {doc}
The height of the picture in characters.

## stringPict.width {doc}
The width of the picture in characters.

## stringPict.next {doc}
Put a string of stringPicts next to each other.
        Returns string, baseline arguments for stringPict.
        

## stringPict.next#assign:objects {lead}
convert everything to stringPicts

## stringPict.next#assign:newBaseline {lead}
make a list of pictures, with equal height and baseline

## stringPict.left {doc}
Put pictures (left to right) at left.
        Returns string, baseline arguments for stringPict.
        

## stringPict.stack {doc}
Put pictures on top of each other,
        from top to bottom.
        Returns string, baseline arguments for stringPict.
        The baseline is the baseline of the second picture.
        Everything is centered.
        Baseline is the baseline of the second picture.
        Strings are allowed.
        The special value stringPict.LINE is a row of '-' extended to the width.
        

## stringPict.stack#assign:objects {lead}
convert everything to stringPicts; keep LINE

## stringPict.stack#assign:newWidth {lead}
compute new width

## stringPict.stack#for:i, obj in enumerate(objects) {lead}
replace LINE with proper lines

## stringPict.stack#assign:newPicture~1 {lead}
stack the pictures, and center the result

## stringPict.above {doc}
Put pictures above this picture.
        Returns string, baseline arguments for stringPict.
        Baseline is baseline of bottom picture.
        

## stringPict.parens {doc}
Put parentheses around self.
        Returns string, baseline arguments for stringPict.

        left or right can be None or empty string which means 'no paren from
        that side'
        

## stringPict.parens#if:ifascii_nougly and not pretty_use_unicode() {lead}
XXX this is a hack -- ascii parens are ugly!

## stringPict.leftslash {doc}
Precede object by a slash of the proper size.
        

## stringPict.leftslash#assign:height {lead}
XXX not used anywhere ?

## stringPict.root {doc}
Produce a nice root symbol.
        Produces ugly results for big n inserts.
        

## stringPict.root#assign:result {lead}
XXX not used anywhere
XXX duplicate of root drawing in pretty.py
put line over expression

## stringPict.root#assign:height {lead}
construct right half of root symbol

## stringPict.root#if:height > 2 {lead}
left half of root symbol

## stringPict.root#if:n is not None and n.width() > downline.width() {lead}
put n on top, as low as possible

## stringPict.root#assign:root {lead}
build root symbol

## stringPict.root#assign:root.baseline {lead}
glue it on at the proper height
normally, the root symbel is as high as self
which is one less than result
this moves the root symbol one down
if the root became higher, the baseline has to grow too

## stringPict.render {doc}
Return the string form of self.

           Unless the argument line_break is set to False, it will
           break the expression in a form that can be printed
           on the terminal without being broken up.
         

## stringPict.render#if:kwargs["num_columns"] is not None/assign:ncols {lead}
Read the argument num_columns if it is not None

## stringPict.render#if:kwargs["num_columns"] is not None/else/assign:ncols {lead}
Attempt to get a terminal width

## stringPict.render#if:self.width() <= ncols {lead}
If smaller than the terminal width, no need to correct

## stringPict.render#assign:i {lead}
for one-line pictures we don't need v-spacers. on the other hand, for
multiline-pictures, we need v-spacers between blocks, compare:

   2  2        3    | a*c*e + a*c*f + a*d  | a*c*e + a*c*f + a*d  | 3.14159265358979323
6*x *y  + 4*x*y  +  |                      | *e + a*d*f + b*c*e   | 84626433832795
                    | *e + a*d*f + b*c*e   | + b*c*f + b*d*e + b  |
     3    4    4    |                      | *d*f                 |
4*y*x  + x  + y     | + b*c*f + b*d*e + b  |                      |
                    |                      |                      |
                    | *d*f

## stringPict.render#while:i < self.width()/if:do_vspacers/call:svals.append/arg:"" {trail}
a vertical spacer

## stringPict.render#if:svals[-1] == ''/del:svals[-1] {trail}
Get rid of the last spacer

## stringPict.terminal_width {doc}
Return the terminal width if possible, otherwise return 0.
        

## stringPict.terminal_width#try/try/except:AttributeError/import:ctypes {lead}
windows curses doesn't implement setupterm or tigetnum
code below from
http://aspn.activestate.com/ASPN/Cookbook/Python/Recipe/440694

## stringPict.terminal_width#try/try/except:AttributeError/assign:h {lead}
stdin handle is -10
stdout handle is -11
stderr handle is -12

## prettyForm {doc}

    Extension of the stringPict class that knows about basic math applications,
    optimizing double minus signs.

    "Binding" is interpreted as follows::

        ATOM this is an atom: never needs to be parenthesized
        FUNC this is a function application: parenthesize if added (?)
        DIV  this is a division: make wider division if divided
        POW  this is a power: only parenthesize if exponent
        MUL  this is a multiplication: parenthesize if powered
        ADD  this is an addition: parenthesize if multiplied or powered
        NEG  this is a negative number: optimize if added, parenthesize if
             multiplied or powered
        OPEN this is an open object: parenthesize if added, multiplied, or
             powered (example: Piecewise)
    

## prettyForm.__init__ {doc}
Initialize from stringPict and binding power.

## prettyForm.__add__ {lead}
Note: code to handle subtraction is in _print_Add

## prettyForm.__add__ {doc}
Make a pretty addition.
        Addition of negative numbers is simplified.
        

## prettyForm.__add__#for:arg in others/if:arg.binding > prettyForm.NEG {lead}
add parentheses for weak binders

## prettyForm.__add__#for:arg in others/if:arg.binding != prettyForm.NEG {lead}
use existing minus sign if available

## prettyForm.__truediv__ {doc}
Make a pretty division; stacked or slashed.
        

## prettyForm.__mul__ {doc}
Make a pretty multiplication.
        Parentheses are needed around +, - and neg.
        

## prettyForm.__mul__#if:len(others) == 0/return {trail}
We aren't actually multiplying... So nothing to do here.

## prettyForm.__mul__#assign:arg {lead}
add parens on args that need them

## prettyForm.__mul__#for:arg in others/if:arg.binding > prettyForm.MUL and arg.binding != prettyForm.NEG {lead}
add parentheses for weak binders

## prettyForm.__mul__#for:i in range(len_res)/if:i < len_res - 1 and result[i] == '-1' and result[i + 1] == xsym('*')/call:result.pop~1 {lead}
substitute -1 by -, like in -1*x -> -x

## prettyForm.__mul__#if:result[0][0] == '-'/assign:bin {lead}
if there is a - sign in front of all
This test was failing to catch a prettyForm.__mul__(prettyForm("-1", 0, 6)) being negative

## prettyForm.__pow__ {doc}
Make a pretty power.
        

## prettyForm.__pow__#if:a.binding > prettyForm.FUNC/elif:a.binding == prettyForm.FUNC/if:b.height() > 1 {lead}
heuristic for when to use inline power

## prettyForm.__pow__#if:use_inline_func_form/assign:b.baseline {lead}
        2
 sin  +   + (x)

## prettyForm.__pow__#if:use_inline_func_form/else/assign:top {lead}
     2    <-- top
(x+y)     <-- bot

## prettyForm.apply {doc}
Functions of one or more variables.
        

## prettyForm.apply#if:function in prettyForm.simpleFunctions/assert:len( args) == 1 {lead}
simple function: use only space if possible

## prettyForm.apply#if:function in prettyForm.simpleFunctions/if:arg.binding <= prettyForm.DIV/return {lead}
optimization: no parentheses necessary
