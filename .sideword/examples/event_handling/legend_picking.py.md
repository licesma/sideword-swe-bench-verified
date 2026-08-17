---
style: plain
---

## <module> {doc}

==============
Legend Picking
==============

Enable picking on the legend to toggle the original line on and off


## lines {lead}
we will set up a dict mapping legend line to orig line, and enable
picking on the legend line

## <module>#for:legline, origline in zip(leg.get_lines(), lines)/call:legline.set_picker/arg:5 {trail}
5 pts tolerance

## onpick#assign:legline {lead}
on the pick event, find the orig line corresponding to the
legend proxy line, and toggle the visibility

## onpick#if:vis {lead}
Change the alpha on the line in the legend so we can see what lines
have been toggled
