---
style: plain
---

## <module> {doc}

Form classes


## DeclarativeFieldsMetaclass {doc}
Collect Fields declared on the base classes.

## DeclarativeFieldsMetaclass.__new__#assign:attrs['declared_fields'] {lead}
Collect fields from current class and remove them from attrs.

## DeclarativeFieldsMetaclass.__new__#assign:declared_fields {lead}
Walk through the MRO.

## DeclarativeFieldsMetaclass.__new__#for:base in reversed(new_class.__mro__)/if:hasattr(base, 'declared_fields') {lead}
Collect fields from base class.

## DeclarativeFieldsMetaclass.__new__#for:base in reversed(new_class.__mro__)/for:attr, value in base.__dict__.items() {lead}
Field shadowing.

## BaseForm {doc}

    The main implementation of all the Form logic. Note that this class is
    different than Form. See the comments by the Form class for more info. Any
    improvements to the form API should be made to this class, not to the Form
    class.
    

## BaseForm._errors {trail}
Stores the errors after clean() has been called.

## BaseForm.fields {lead}
The base_fields class attribute is the *class-wide* definition of
fields. Because a particular *instance* of the class might want to
alter self.fields, we create self.fields here by copying base_fields.
Instances should always modify self.fields; they should not modify
self.base_fields.

## BaseForm.__init__#if:renderer is None {lead}
Initialize form renderer. Use a global default if not specified
either as an argument or as self.default_renderer.

## BaseForm.order_fields {doc}

        Rearrange the fields according to field_order.

        field_order is a list of field names specifying the order. Append fields
        not included in the list in the default order for backward compatibility
        with subclasses not overriding field_order. If field_order is None,
        keep all fields in the order defined in the class. Ignore unknown
        fields in field_order to allow disabling fields in form subclasses
        without redefining ordering.
        

## BaseForm.order_fields#for:key in field_order/try/except:KeyError {trail}
ignore unknown fields

## BaseForm.order_fields#call:fields.update/arg:self.fields {trail}
add remaining fields in original order

## BaseForm.__getitem__ {doc}
Return a BoundField with the given name.

## BaseForm.errors {doc}
Return an ErrorDict for the data provided for the form.

## BaseForm.is_valid {doc}
Return True if the form has no errors, or False otherwise.

## BaseForm.add_prefix {doc}

        Return the field name with a prefix appended, if this Form has a
        prefix set.

        Subclasses may wish to override.
        

## BaseForm.add_initial_prefix {doc}
Add an 'initial' prefix for checking dynamic initial values.

## BaseForm._widget_data_value#return {lead}
value_from_datadict() gets the data from the data dictionaries.
Each widget type knows how to retrieve its own data, because some
widgets split data over several HTML fields.

## BaseForm._html_output {doc}
Output HTML. Used by as_table(), as_ul(), as_p().

## BaseForm._html_output#assign:top_errors {lead}
Errors that should be displayed above all fields.

## BaseForm._html_output#for:name, field in self.fields.items()/if:bf.is_hidden/else/assign:css_classes {lead}
Create a 'class="..."' attribute if the row should have any
CSS classes applied.

## BaseForm._html_output#if:hidden_fields {trail}
Insert any hidden fields in the last row.

## BaseForm._html_output#if:hidden_fields/if:output/if:not last_row.endswith(row_ender) {lead}
Chop off the trailing row_ender (e.g. '</td></tr>') and
insert the hidden fields.

## BaseForm._html_output#if:hidden_fields/if:output/if:not last_row.endswith(row_ender)/assign:last_row {lead}
This can happen in the as_p() case (and possibly others
that users write): if there are only top errors, we may
not be able to conscript the last row for our purposes,
so insert a new, empty row.

## BaseForm._html_output#if:hidden_fields/if:output/else/call:output.append {lead}
If there aren't any rows in the output, just append the
hidden fields.

## BaseForm.as_table {doc}
Return this form rendered as HTML <tr>s -- excluding the <table></table>.

## BaseForm.as_ul {doc}
Return this form rendered as HTML <li>s -- excluding the <ul></ul>.

## BaseForm.as_p {doc}
Return this form rendered as HTML <p>s.

## BaseForm.non_field_errors {doc}

        Return an ErrorList of errors that aren't associated with a particular
        field -- i.e., from Form.clean(). Return an empty ErrorList if there
        are none.
        

## BaseForm.add_error {doc}

        Update the content of `self._errors`.

        The `field` argument is the name of the field to which the errors
        should be added. If it's None, treat the errors as NON_FIELD_ERRORS.

        The `error` argument can be a single error, a list of errors, or a
        dictionary that maps field names to lists of errors. An "error" can be
        either a simple string or an instance of ValidationError with its
        message attribute set and a "list or dictionary" can be an actual
        `list` or `dict` or an instance of ValidationError with its
        `error_list` or `error_dict` attribute set.

        If `error` is a dictionary, the `field` argument *must* be None and
        errors will be added to the fields that correspond to the keys of the
        dictionary.
        

## BaseForm.add_error#if:not isinstance(error, ValidationError)/assign:error {lead}
Normalize to ValidationError and let its constructor
do the hard work of making sense of the input.

## BaseForm.full_clean {doc}

        Clean all of self.data and populate self._errors and self.cleaned_data.
        

## BaseForm.full_clean#if:not self.is_bound {trail}
Stop further processing.

## BaseForm.full_clean#if:self.empty_permitted and not self.has_changed() {lead}
If the form is permitted to be empty, and none of the form data has
changed from the initial data, short circuit any validation.

## BaseForm._post_clean {doc}

        An internal hook for performing additional cleaning after form cleaning
        is complete. Used for model validation in model forms.
        

## BaseForm.clean {doc}

        Hook for doing any extra form-wide cleaning after Field.clean() has been
        called on every field. Any ValidationError raised by this method will
        not be associated with a particular field; it will have a special-case
        association with the field named '__all__'.
        

## BaseForm.has_changed {doc}
Return True if data differs from initial.

## BaseForm.changed_data#for:name, field in self.fields.items()/if:not field.show_hidden_initial/assign:initial_value {lead}
Use the BoundField's initial as this is the value passed to
the widget.

## BaseForm.changed_data#for:name, field in self.fields.items()/if:not field.show_hidden_initial/else/try/except:ValidationError/call:data.append {lead}
Always assume data has changed if validation fails.

## BaseForm.media {doc}
Return all media required to render the widgets on this form.

## BaseForm.is_multipart {doc}

        Return True if the form needs to be multipart-encoded, i.e. it has
        FileInput, or False otherwise.
        

## BaseForm.hidden_fields {doc}

        Return a list of all the BoundField objects that are hidden fields.
        Useful for manual form layout in templates.
        

## BaseForm.visible_fields {doc}

        Return a list of BoundField objects that aren't hidden fields.
        The opposite of the hidden_fields() method.
        

## BaseForm.get_initial_for_field {doc}

        Return initial data for field on form. Use initial data from the form
        or the field, in that order. Evaluate callable values.
        

## Form {doc}
A collection of Fields, plus their associated data.

## Form {post}
This is a separate class from BaseForm in order to abstract the way
self.fields is specified. This class (Form) is the one that does the
fancy metaclass stuff purely for the semantic sugar -- it allows one
to define a form using declarative syntax.
BaseForm itself has no way of designating self.fields.
