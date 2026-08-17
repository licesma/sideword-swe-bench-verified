---
style: plain
---

## <module> {doc}

Field classes.


## <module>#import:django.core.validators {lead}
Provide this import for backwards compatibility.

## Field.widget {trail}
Default widget to use when rendering this type of Field.

## Field.hidden_widget {trail}
Default widget to use when rendering this as "hidden".

## Field.default_validators {trail}
Default set of validators

## Field.default_error_messages {lead}
Add an 'invalid' entry to default_error_message if you want a specific
field error message not raised by the field validators.

## Field.creation_counter {lead}
Tracks each time a Field instance is created. Used to retain order.

## Field.__init__#assign:self.required, self.label, self.initial {lead}
required -- Boolean that specifies whether the field is required.
            True by default.
widget -- A Widget class, or instance of a Widget class, that should
          be used for this Field when displaying it. Each Field has a
          default Widget that it'll use if you don't specify this. In
          most cases, the default widget is TextInput.
label -- A verbose name for this field, for use in displaying this
         field in a form. By default, Django will use a "pretty"
         version of the form field name, if the Field is part of a
         Form.
initial -- A value to use in this Field's initial display. This value
           is *not* used as a fallback if data isn't given.
help_text -- An optional string to use as "help text" for this Field.
error_messages -- An optional dictionary to override the default
                  messages that the field will raise.
show_hidden_initial -- Boolean that specifies if it is needed to render a
                       hidden widget with initial value after widget.
validators -- List of additional validators to use
localize -- Boolean that specifies if the field should be localized.
disabled -- Boolean that specifies whether the field is disabled, that
            is its widget is shown in the form but not editable.
label_suffix -- Suffix to be added to the label. Overrides
                form's label_suffix.

## Field.localize {lead}
Trigger the localization machinery if needed.

## Field.__init__#assign:widget.is_required {lead}
Let the widget know whether it should display as required.

## Field.__init__#assign:extra_attrs {lead}
Hook into self.widget_attrs() for any Field-specific HTML attributes.

## Field.__init__#assign:self.creation_counter {lead}
Increase the creation counter, and save our local copy.

## Field.clean {doc}

        Validates the given value and returns its "cleaned" value as an
        appropriate Python object.

        Raises ValidationError for any errors.
        

## Field.bound_data {doc}

        Return the value that should be shown for this field on render of a
        bound form, given the submitted POST data for the field and the initial
        data, if any.

        For most fields, this will simply be data; FileFields need to handle it
        a bit differently.
        

## Field.widget_attrs {doc}

        Given a Widget instance (*not* a Widget class), returns a dictionary of
        any HTML attributes that should be added to the Widget, based on this
        Field.
        

## Field.has_changed {doc}

        Return True if data differs from initial.
        

## Field.has_changed#assign:initial_value {lead}
For purposes of seeing whether something has changed, None is
the same as an empty string, if the data or initial value we get
is None, replace it with ''.

## Field.get_bound_field {doc}

        Return a BoundField instance that will be used when accessing the form
        field in a template.
        

## CharField.to_python {doc}
Returns a Unicode object.

## CharField.widget_attrs#if:self.max_length is not None and not widget.is_hidden/assign:attrs['maxlength'] {lead}
The HTML attribute is maxlength, not max_length.

## CharField.widget_attrs#if:self.min_length is not None and not widget.is_hidden/assign:attrs['minlength'] {lead}
The HTML attribute is minlength, not min_length.

## IntegerField.__init__#if:kwargs.get('localize') and self.widget == NumberInput/call:kwargs.setdefault {lead}
Localized number input is not well supported on most browsers

## IntegerField.to_python {doc}

        Validates that int() can be called on the input. Returns the result
        of int(). Returns None for empty values.
        

## IntegerField.to_python#try {lead}
Strip trailing decimal and zeros.

## FloatField.to_python {doc}

        Validates that float() can be called on the input. Returns the result
        of float(). Returns None for empty values.
        

## FloatField.validate#if:value != value or value in (Decimal('Inf'), Decimal('-Inf')) {lead}
Check for NaN (which is the only thing not equal to itself) and +/- infinity

## DecimalField.to_python {doc}

        Validates that the input is a decimal number. Returns a Decimal
        instance. Returns None for empty values. Ensures that there are no more
        than max_digits in the number, and no more than decimal_places digits
        after the decimal point.
        

## DecimalField.validate#if:value != value or value == Decimal("Inf") or value == Decimal("-Inf") {lead}
Check for NaN, Inf and -Inf values. We can't compare directly for NaN,
since it is never equal to itself. However, NaN is the only value that
isn't equal to itself, so we can use this to identify NaN

## DecimalField.widget_attrs#if:isinstance(widget, NumberInput) and 'step' not in widget.attrs/if:self.decimal_places is not None/assign:step {lead}
Use exponential notation for small values since they might
be parsed as 0 otherwise. ref #20765

## BaseTemporalField.to_python#assign:unicode_value {lead}
Try to coerce the value to unicode.

## BaseTemporalField.to_python#if:isinstance(value, six.text_type) {lead}
If unicode, try to strptime against each input format.

## DateField.to_python {doc}

        Validates that the input can be converted to a date. Returns a Python
        datetime.date object.
        

## TimeField.to_python {doc}

        Validates that the input can be converted to a time. Returns a Python
        datetime.time object.
        

## DateTimeField.to_python {doc}

        Validates that the input can be converted to a datetime. Returns a
        Python datetime.datetime object.
        

## RegexField.__init__ {doc}

        regex can be either a string or a compiled regular expression object.
        error_message is an optional error message to use, if
        'Enter a valid value' is too generic for you.
        

## FileField.to_python#try {lead}
UploadedFile objects should have name and size attributes.

## FileField.clean#if:data is FILE_INPUT_CONTRADICTION {lead}
If the widget got contradictory inputs, we raise a validation error

## FileField.clean#if:data is False {lead}
False means the field value should be cleared; further validation is
not needed.

## FileField.clean#if:data is False/assign:data {lead}
If the field is required, clearing is not possible (the widget
shouldn't return False data in that case anyway). False is not
in self.empty_value; if a False value makes it this far
it should be validated from here on out as None (so it will be
caught by the required check).

## ImageField.to_python {doc}

        Checks that the file-upload field data contains a valid image (GIF, JPG,
        PNG, possibly others -- whatever the Python Imaging Library supports).
        

## ImageField.to_python#if:hasattr(data, 'temporary_file_path') {lead}
We need to get a file object for Pillow. We might have a path or we might
have to read the data into memory.

## ImageField.to_python#try/assign:image {lead}
load() could spot a truncated JPEG, but it loads the entire
image in memory, which is a DoS vector. See #3848 and #18520.

## ImageField.to_python#try/call:image.verify {lead}
verify() must be called immediately after the constructor.

## ImageField.to_python#try/assign:f.image {lead}
Annotating so subclasses can reuse it for their own validation

## ImageField.to_python#try/assign:f.content_type {lead}
Pillow doesn't detect the MIME type of all formats. In those
cases, content_type will be None.

## ImageField.to_python#try/except:Exception/call:six.reraise {lead}
Pillow doesn't recognize it as an image.

## URLField.to_python.split_url {doc}

            Returns a list of url parts via ``urlparse.urlsplit`` (or raises a
            ``ValidationError`` exception for certain).
            

## URLField.to_python.split_url#try/except:ValueError/raise:ValidationError {lead}
urlparse.urlsplit can raise a ValueError with some
misformatted URLs.

## URLField.to_python#if:value/if:not url_fields[0]/assign:url_fields[0] {lead}
If no URL scheme given, assume http://

## URLField.to_python#if:value/if:not url_fields[1]/assign:url_fields[1] {lead}
Assume that if no domain is provided, that the path segment
contains the domain.

## URLField.to_python#if:value/if:not url_fields[1]/assign:url_fields {lead}
Rebuild the url_fields list, since the domain segment may now
contain the path too.

## BooleanField.to_python {doc}
Returns a Python boolean object.

## BooleanField.to_python#if:isinstance(value, six.string_types) and value.lower() in ('false', '0') {lead}
Explicitly check for the string 'False', which is what a hidden field
will submit for False. Also check for '0', since this is what
RadioSelect will provide. Because bool("True") == bool('1') == True,
we don't need to handle that explicitly.

## BooleanField.has_changed#return {lead}
Sometimes data or initial may be a string equivalent of a boolean
so we should run it through to_python first to get a boolean value

## NullBooleanField {doc}

    A field whose valid values are None, True and False. Invalid values are
    cleaned to None.
    

## NullBooleanField.to_python {doc}

        Explicitly checks for the string 'True' and 'False', which is what a
        hidden field will submit for True and False, for 'true' and 'false',
        which are likely to be returned by JavaScript serializations of forms,
        and for '1' and '0', which is what a RadioField will submit. Unlike
        the Booleanfield we need to explicitly check for True, because we are
        not using the bool() function
        

## ChoiceField._set_choices#if:callable(value) {lead}
Setting choices also sets the choices on the widget.
choices can be any iterable, but we call list() on it because
it will be consumed more than once.

## ChoiceField.to_python {doc}
Returns a Unicode object.

## ChoiceField.validate {doc}

        Validates that the input is in self.choices.
        

## ChoiceField.valid_value {doc}
Check to see if the provided value is a valid choice

## ChoiceField.valid_value#for:k, v in self.choices/if:isinstance(v, (list, tuple))/for:k2, v2 in v {lead}
This is an optgroup, so look inside the group for options

## TypedChoiceField._coerce {doc}

        Validate that the value can be coerced to the right type (if not empty).
        

## MultipleChoiceField.validate {doc}

        Validates that the input is a list or tuple.
        

## MultipleChoiceField.validate#for:val in value {lead}
Validate that each value in the value list is in self.choices.

## TypedMultipleChoiceField._coerce {doc}

        Validates that the values are in self.choices and can be coerced to the
        right type.
        

## ComboField {doc}

    A Field whose clean() method calls multiple Field clean() methods.
    

## ComboField.__init__#for:f in fields {lead}
Set 'required' to False on the individual fields, because the
required validation will be handled by ComboField, not by those
individual fields.

## ComboField.clean {doc}

        Validates the given value against all of self.fields, which is a
        list of Field instances.
        

## MultiValueField {doc}

    A Field that aggregates the logic of multiple Fields.

    Its clean() method takes a "decompressed" list of values, which are then
    cleaned into a single value according to self.fields. Each value in
    this list is cleaned by the corresponding field -- the first value is
    cleaned by the first field, the second value is cleaned by the second
    field, etc. Once all fields are cleaned, the list of clean values is
    "compressed" into a single value.

    Subclasses should not have to implement clean(). Instead, they must
    implement compress(), which takes a list of valid values and returns a
    "compressed" version of those values -- a single value.

    You'll probably want to use this with MultiWidget.
    

## MultiValueField.__init__#for:f in fields/if:self.require_all_fields/assign:f.required {lead}
Set 'required' to False on the individual fields, because the
required validation will be handled by MultiValueField, not
by those individual fields.

## MultiValueField.clean {doc}

        Validates every value in the given list. A value is validated against
        the corresponding Field in self.fields.

        For example, if this MultiValueField was instantiated with
        fields=(DateField(), TimeField()), clean() would call
        DateField.clean(value[0]) and TimeField.clean(value[1]).
        

## MultiValueField.clean#for:i, field in enumerate(self.fields)/if:field_value in self.empty_values/if:self.require_all_fields/if:self.required {lead}
Raise a 'required' error if the MultiValueField is
required and any field is empty.

## MultiValueField.clean#for:i, field in enumerate(self.fields)/if:field_value in self.empty_values/if:self.require_all_fields/elif:field.required/if:field.error_messages['incomplete'] not in errors {lead}
Otherwise, add an 'incomplete' error to the list of
collected errors and skip field cleaning, if a required
field is empty.

## MultiValueField.clean#for:i, field in enumerate(self.fields)/try~2/except:ValidationError/call:errors.extend {lead}
Collect all validation errors in a single list, which we'll
raise at the end of clean(), rather than raising a single
exception for the first error we encounter. Skip duplicates.

## MultiValueField.compress {doc}

        Returns a single value for the given list of values. The values can be
        assumed to be valid.

        For example, if this MultiValueField was instantiated with
        fields=(DateField(), TimeField()), this might return a datetime
        object created by combining the date and time in data_list.
        

## SplitDateTimeField.compress#if:data_list/if:data_list[0] in self.empty_values {lead}
Raise a validation error if time or date is empty
(possible if SplitDateTimeField has required=False).
