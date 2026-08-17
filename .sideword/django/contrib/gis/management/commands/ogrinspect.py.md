---
style: plain
---

## LayerOptionAction {doc}

    Custom argparse action for the `ogrinspect` `layer_key` keyword option
    which may be an integer or a string.
    

## ListOptionAction {doc}

    Custom argparse action for `ogrinspect` keywords that require
    a string list. If the string is 'True'/'true' then the option
    value will be a boolean instead.
    

## Command.handle#try {lead}
Getting the OGR DataSource from the string parameter.

## Command.handle#import:django.contrib.gis.utils.ogrinspect {lead}
Returning the output of ogrinspect with the given arguments
and options.

## Command.handle#assign:ogr_options {lead}
Filter options to params accepted by `_ogrinspect`

## Command.handle#if:options['mapping']/assign:kwargs {lead}
Constructing the keyword arguments for `mapping`, and
calling it on the data source.

## Command.handle#if:options['mapping']/assign:rev_mapping {lead}
This extra legwork is so that the dictionary definition comes
out in the same order as the fields in the model definition.
