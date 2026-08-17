---
style: plain
---

## Command.handle#if:len(app_labels) == 0/else/for:label in app_labels/try/if:app_list_value is not None {lead}
We may have previously seen a "all-models" request for
this app (no model qualifier was given). In this case
there is no need adding specific models to the list.

## Command.handle#if:len(app_labels) == 0/else/for:label in app_labels/try/except:ValueError/assign:app_label {lead}
This is just an app - no model qualifier

## Command.handle#if:format not in serializers.get_public_serializer_formats() {lead}
Check that the serialization format exists; this is a shortcut to
avoid collating all the objects and _then_ failing.

## Command.handle.get_objects {doc}

            Collate the objects to be serialized. If count_only is True, just
            count the number of objects to be serialized.
            

## Command.handle#try/if:output and self.stdout.isatty() and options['verbosity'] > 0 {lead}
If dumpdata is outputting to stdout, there is no way to display progress
