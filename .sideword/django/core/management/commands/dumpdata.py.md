---
style: plain
---

## Command.handle#if:not app_labels/else/for:label in app_labels/try/if:app_list_value is not None and model not in app_list_value {lead}
We may have previously seen an "all-models" request for
this app (no model qualifier was given). In this case
there is no need adding specific models to the list.

## Command.handle#if:not app_labels/else/for:label in app_labels/try/except:ValueError/assign:app_label {lead}
This is just an app - no model qualifier

## Command.handle#if:format not in serializers.get_public_serializer_formats() {lead}
Check that the serialization format exists; this is a shortcut to
avoid collating all the objects and _then_ failing.

## Command.handle.get_objects {doc}

            Collate the objects to be serialized. If count_only is True, just
            count the number of objects to be serialized.
            

## Command.handle.get_objects#if:use_natural_foreign_keys/else/assign:models {lead}
There is no need to sort dependencies when natural foreign
keys are not used.

## Command.handle#try/if:output and self.stdout.isatty() and options['verbosity'] > 0 {lead}
If dumpdata is outputting to stdout, there is no way to display progress
