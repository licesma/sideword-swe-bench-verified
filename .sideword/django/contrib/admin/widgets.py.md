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

## url_params_from_lookup_dict {doc}

    Convert the type of lookups specified in a ForeignKey limit_choices_to
    attribute to a dictionary of query parameters
    

## ForeignKeyRawIdWidget {doc}

    A Widget for displaying ForeignKeys in the "raw_id" interface rather than
    in a <select> box.
    

## ForeignKeyRawIdWidget.get_context#if:rel_to in self.admin_site._registry/assign:related_url {lead}
The related object is registered with the same AdminSite

## ForeignKeyRawIdWidget.get_context#if:rel_to in self.admin_site._registry/call:context['widget']['attrs'].setdefault {lead}
The JavaScript code looks for this class.

## ForeignKeyRawIdWidget.label_and_url_for_value#try~2/except:NoReverseMatch/assign:url {trail}
Admin not registered for target model.

## ManyToManyRawIdWidget {doc}

    A Widget for displaying ManyToMany ids in the "raw_id" interface rather than
    in a <select multiple> box.
    

## ManyToManyRawIdWidget.get_context#if:self.rel.model in self.admin_site._registry/assign:context['widget']['attrs']['class'] {lead}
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

## SELECT2_TRANSLATIONS {lead}
Mapping of lowercase language codes [returned by Django's get_language()] to
language codes supported by select2.
See django/contrib/admin/static/admin/js/vendor/select2/i18n/*

## AutocompleteMixin {doc}

    Select widget mixin that loads options from AutocompleteJsonView via AJAX.

    Renders the necessary data attributes for select2 and adds the static form
    media.
    

## AutocompleteMixin.build_attrs {doc}

        Set select2's AJAX attributes.

        Attributes can be set using the html5 data attribute.
        Nested attributes require a double dash as per
        https://select2.org/configuration/data-attributes#nested-subkey-options
        

## AutocompleteMixin.build_attrs#call:attrs.update/arg:{ 'data-ajax--cache': 'true', 'data-ajax--delay': 250, 'data-ajax--type': 'GET', 'data-ajax--url': self.get_url(), 'data-app-label': self.field.model._meta.app_label, 'data-model-name': self.field.model._meta.model_name, 'data-field-name': self.field.name, 'data-theme': 'admin-autocomplete', 'data-allow-clear': json.dumps(not self.is_required), 'data-placeholder': '', 'lang': self.i18n_name, 'class': attrs['class'] + (' ' if attrs['class'] else '') + 'admin-autocomplete', }/key:data-placeholder {trail}
Allows clearing of the input.

## AutocompleteMixin.optgroups {doc}
Return selected options based on the ModelChoiceIterator.
