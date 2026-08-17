---
style: plain
---

## <module> {doc}

Form Widget classes specific to the Django admin site.


## FilteredSelectMultiple {doc}

    A SelectMultiple with a JavaScript filter interface.

    Note that the resulting JavaScript assumes that the jsi18n
    catalog has been loaded in the page
    

## AdminSplitDateTime {doc}

    A SplitDateTime Widget that has some admin-specific styling.
    

## AdminSplitDateTime.__init__#call:forms.MultiWidget.__init__ {lead}
Note that we're calling MultiWidget, not SplitDateTimeWidget, because
we want to define widgets.

## AdminRadioFieldRenderer.render {doc}
Outputs a <ul> for this set of radio fields.

## url_params_from_lookup_dict {doc}

    Converts the type of lookups specified in a ForeignKey limit_choices_to
    attribute to a dictionary of query parameters
    

## ForeignKeyRawIdWidget {doc}

    A Widget for displaying ForeignKeys in the "raw_id" interface rather than
    in a <select> box.
    

## ForeignKeyRawIdWidget.render#if:rel_to in self.admin_site._registry/assign:related_url {lead}
The related object is registered with the same AdminSite

## ForeignKeyRawIdWidget.render#if:rel_to in self.admin_site._registry/if:"class" not in attrs/assign:attrs['class'] {trail}
The JavaScript code looks for this hook.

## ForeignKeyRawIdWidget.render#if:rel_to in self.admin_site._registry/call:extra.append {lead}
TODO: "lookup_id_" is hard-coded here. This should instead use
the correct API to determine the ID dynamically.

## ForeignKeyRawIdWidget.label_for_value#try~2/except:NoReverseMatch/pass {trail}
Admin not registered for target model.

## ManyToManyRawIdWidget {doc}

    A Widget for displaying ManyToMany ids in the "raw_id" interface rather than
    in a <select multiple> box.
    

## ManyToManyRawIdWidget.render#if:self.rel.model in self.admin_site._registry/assign:attrs['class'] {lead}
The related object is registered with the same AdminSite

## RelatedFieldWidgetWrapper {doc}

    This class is a wrapper to a given widget to add the add icon for the
    admin interface.
    

## RelatedFieldWidgetWrapper.__init__#if:can_add_related is None {lead}
Backwards compatible check for whether a user can add related
objects.

## RelatedFieldWidgetWrapper.__init__#assign:multiple {lead}
XXX: The UX does not support multiple selected values.

## RelatedFieldWidgetWrapper.__init__#assign:cascade {lead}
XXX: The deletion UX can be confusing when dealing with cascading deletion.

## RelatedFieldWidgetWrapper.admin_site {lead}
so we can check if the related object is registered with this AdminSite

## RelatedFieldWidgetWrapper.build_attrs {doc}
Helper function for building an attribute dictionary.
