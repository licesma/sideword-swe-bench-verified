---
style: plain
---

## <module> {doc}

HTML Widget classes


## Media.render_css#assign:media {lead}
To keep rendering order consistent, we can't just iterate over items().
We need to sort the keys, and iterate over the sorted list.

## Media.absolute_path {doc}

        Given a relative or absolute path to a static asset, return an absolute
        path. An absolute path will be returned unchanged while a relative path
        will be passed to django.templatetags.static.static().
        

## Media.__getitem__ {doc}
Return a Media object that only contains media of the given type.

## Media.merge {doc}

        Merge lists while trying to keep the relative order of the elements.
        Warn if the lists have the same elements in a different relative order.

        For static assets it can be important to have them included in the DOM
        in a certain order. In JavaScript you may not be able to reference a
        global or in CSS you might want to override a style.
        

## Media.merge#for:list_ in filter(None, lists)/call:dependency_graph.setdefault {lead}
The first items depend on nothing but have to be part of the
dependency graph to be included in the result.

## Media.merge#for:list_ in filter(None, lists)/for:item in list_/if:head != item {lead}
No self dependencies

## media_property._media#assign:sup_cls {lead}
Get the media property of the superclass, if it exists

## media_property._media#assign:definition {lead}
Get the media definition for this class

## MediaDefiningClass {doc}

    Metaclass for classes that can have media definitions.
    

## Widget.needs_multipart_form {trail}
Determines does this widget need multipart form

## Widget.format_value {doc}

        Return a value as it should appear when rendered in a template.
        

## Widget.render {doc}
Render the widget as an HTML string.

## Widget.build_attrs {doc}
Build an attribute dictionary.

## Widget.value_from_datadict {doc}

        Given a dictionary of data and this widget's name, return the value
        of this widget or None if it's not provided.
        

## Widget.id_for_label {doc}

        Return the HTML ID attribute of this Widget for use by a <label>,
        given the ID of the field. Return None if no ID is available.

        This hook is necessary because some widgets have multiple HTML
        elements and, thus, multiple IDs. In that case, this method should
        return an ID value that corresponds to the first ID in the widget's
        tags.
        

## Input {doc}

    Base class for all <input> widgets.
    

## Input.input_type {trail}
Subclasses must define this.

## MultipleHiddenInput {doc}

    Handle <input type="hidden"> for fields that have a list
    of values.
    

## MultipleHiddenInput.get_context#for:index, value_ in enumerate(context['widget']['value'])/if:id_/assign:widget_attrs['id'] {lead}
An ID attribute was given. Add a numeric index as a suffix
so that the inputs don't all have the same ID attribute.

## FileInput.format_value {doc}
File input never renders a value.

## FileInput.value_from_datadict {doc}
File widgets take data from FILES, not POST

## ClearableFileInput.clear_checkbox_name {doc}

        Given the name of the file input, return the name of the clear checkbox
        input.
        

## ClearableFileInput.clear_checkbox_id {doc}

        Given the name of the clear checkbox input, return the HTML id for it.
        

## ClearableFileInput.is_initial {doc}

        Return whether value is considered to be initial value.
        

## ClearableFileInput.format_value {doc}

        Return the file object if it has a defined url attribute.
        

## ClearableFileInput.value_from_datadict#if:not self.is_required and CheckboxInput().value_from_datadict( data, files, self.clear_checkbox_name(name))/if:upload/return {lead}
If the user contradicts themselves (uploads a new file AND
checks the "clear" checkbox), we return a unique marker
object that FileField will turn into a ValidationError.

## ClearableFileInput.value_from_datadict#if:not self.is_required and CheckboxInput().value_from_datadict( data, files, self.clear_checkbox_name(name))/return {lead}
False signals to clear any existing value, as opposed to just None

## Textarea.__init__#assign:default_attrs {lead}
Use slightly better defaults than HTML's 20x2 box

## boolean_check {lead}
Defined at module level so that CheckboxInput is picklable (#17976)

## CheckboxInput.check_test {lead}
check_test is a callable that takes a value and returns True
if the checkbox should be checked for that value.

## CheckboxInput.format_value {doc}
Only return the 'value' attribute if value isn't empty.

## CheckboxInput.value_from_datadict#if:name not in data/return {lead}
A missing value means False because HTML form submission does not
send results for unselected checkboxes.

## CheckboxInput.value_from_datadict#assign:values {lead}
Translate true and false strings to boolean values.

## CheckboxInput.value_omitted_from_data#return {lead}
HTML checkboxes don't appear in POST data if not checked, so it's
never known if the value is actually omitted.

## ChoiceWidget.choices {lead}
choices can be any iterable, but we may need to render this widget
multiple times. Thus, collapse it into a list so it can be consumed
more than once.

## ChoiceWidget.subwidgets {doc}

        Yield all "subwidgets" of this widget. Used to enable iterating
        options from a BoundField for choice widgets.
        

## ChoiceWidget.options {doc}
Yield a flat list of options for this widgets.

## ChoiceWidget.optgroups {doc}
Return a list of optgroups for this widget.

## ChoiceWidget.id_for_label {doc}

        Use an incremented id for each option where the main widget
        references the zero index.
        

## ChoiceWidget.format_value {doc}
Return selected values as a list.

## Select._choice_has_empty_value {doc}
Return True if the choice's value is empty string or None.

## Select.use_required_attribute {doc}

        Don't render 'required' if the first <option> has a value, as that's
        invalid HTML.
        

## Select.use_required_attribute#if:self.allow_multiple_selected {lead}
'required' is always okay for <select multiple>.

## NullBooleanSelect {doc}

    A Select Widget intended to be used with NullBooleanField.
    

## NullBooleanSelect.format_value#try/return/key:2 {lead}
For backwards compatibility with Django < 2.2.

## NullBooleanSelect.value_from_datadict#return/key:2 {lead}
For backwards compatibility with Django < 2.2.

## SelectMultiple.value_omitted_from_data#return {lead}
An unselected <select multiple> doesn't appear in POST data, so it's
never known if the value is actually omitted.

## RadioSelect.id_for_label {doc}

        Don't include for="field_0" in <label> to improve accessibility when
        using a screen reader, in addition clicking such a label would toggle
        the first input.
        

## CheckboxSelectMultiple.use_required_attribute#return {lead}
Don't use the 'required' attribute because browser validation would
require all checkboxes to be checked instead of at least one.

## CheckboxSelectMultiple.value_omitted_from_data#return {lead}
HTML checkboxes don't appear in POST data if not checked, so it's
never known if the value is actually omitted.

## MultiWidget {doc}

    A widget that is composed of multiple widgets.

    In addition to the values added by Widget.get_context(), this widget
    adds a list of subwidgets to the context as widget['subwidgets'].
    These can be looped over and rendered like normal widgets.

    You'll probably want to use this class with MultiValueField.
    

## MultiWidget.get_context#if:not isinstance(value, list) {lead}
value is a list of values, each corresponding to a widget
in self.widgets.

## MultiWidget.decompress {doc}

        Return a list of decompressed values for the given compressed value.
        The given value can be assumed to be valid, but not necessarily
        non-empty.
        

## MultiWidget._get_media {doc}

        Media for a multiwidget is the combination of all media of the
        subwidgets.
        

## SplitDateTimeWidget {doc}

    A widget that splits datetime input into two <input type="text"> boxes.
    

## SplitHiddenDateTimeWidget {doc}

    A widget that splits datetime input into two <input type="hidden"> inputs.
    

## SelectDateWidget {doc}

    A widget that splits date input into three <select> boxes.

    This also serves as an example of a Widget that has more than one HTML
    element and hence implements value_from_datadict.
    

## SelectDateWidget.__init__#if:years {lead}
Optional list or tuple of years to use in the "year" select box.

## SelectDateWidget.__init__#if:months {lead}
Optional dict of months to use in the "month" select box.

## SelectDateWidget.__init__#if:isinstance(empty_label, (list, tuple)) {lead}
Optional string, list, or tuple to use as empty_label.

## SelectDateWidget.format_value {doc}

        Return a dict containing the year, month, and day of the current value.
        Use dict instead of a datetime to allow invalid dates such as February
        31 to display correctly.
        

## SelectDateWidget.format_value#if:isinstance(value, (datetime.date, datetime.datetime))/elif:isinstance(value, str)/if:match/assign:year, month, day {lead}
Convert any zeros in the date to empty strings to match the
empty option value.

## SelectDateWidget.value_from_datadict#if:y is not None and m is not None and d is not None/try/except:ValueError/return {lead}
Return pseudo-ISO dates with zeros for any unselected values,
e.g. '2017-0-23'.
