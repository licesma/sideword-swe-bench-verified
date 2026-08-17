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
Returns a Media object that only contains media of the given type

## media_property._media#assign:sup_cls {lead}
Get the media property of the superclass, if it exists

## media_property._media#assign:definition {lead}
Get the media definition for this class

## MediaDefiningClass {doc}

    Metaclass for classes that can have media definitions.
    

## SubWidget {doc}

    Some widgets are made of multiple HTML elements -- namely, RadioSelect.
    This is a class that represents the "inner" HTML element of a widget.
    

## Widget.needs_multipart_form {trail}
Determines does this widget need multipart form

## Widget.subwidgets {doc}

        Yields all "subwidgets" of this widget. Used only by RadioSelect to
        allow template access to individual <input type="radio"> buttons.

        Arguments are the same as for render().
        

## Widget.render {doc}

        Returns this Widget rendered as HTML, as a Unicode string.

        The 'value' given is not guaranteed to be valid input, so subclass
        implementations should program defensively.
        

## Widget.build_attrs {doc}
Helper function for building an attribute dictionary.

## Widget.value_from_datadict {doc}

        Given a dictionary of data and this widget's name, returns the value
        of this widget. Returns None if it's not provided.
        

## Widget.id_for_label {doc}

        Returns the HTML ID attribute of this Widget for use by a <label>,
        given the ID of the field. Returns None if no ID is available.

        This hook is necessary because some widgets have multiple HTML
        elements and, thus, multiple IDs. In that case, this method should
        return an ID value that corresponds to the first ID in the widget's
        tags.
        

## Input {doc}

    Base class for all <input> widgets (except type='checkbox' and
    type='radio', which are special).
    

## Input.input_type {trail}
Subclasses must define this.

## Input.render#if:value != ''/assign:final_attrs['value'] {lead}
Only add the 'value' attribute if a value is non-empty.

## MultipleHiddenInput {doc}

    A widget that handles <input type="hidden"> for fields that have a list
    of values.
    

## MultipleHiddenInput.render#for:i, v in enumerate(value)/if:id_/assign:input_attrs['id'] {lead}
An ID attribute was given. Add a numeric index as a suffix
so that the inputs don't all have the same ID attribute.

## FileInput.value_from_datadict {doc}
File widgets take data from FILES, not POST

## ClearableFileInput.clear_checkbox_name {doc}

        Given the name of the file input, return the name of the clear checkbox
        input.
        

## ClearableFileInput.clear_checkbox_id {doc}

        Given the name of the clear checkbox input, return the HTML id for it.
        

## ClearableFileInput.is_initial {doc}

        Return whether value is considered to be initial value.
        

## ClearableFileInput.get_template_substitution_values {doc}

        Return value-related substitutions.
        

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

## CheckboxInput.render#if:not (value is True or value is False or value is None or value == '')/assign:final_attrs['value'] {lead}
Only add the 'value' attribute if a value is non-empty.

## CheckboxInput.value_from_datadict#if:name not in data/return {lead}
A missing value means False because HTML form submission does not
send results for unselected checkboxes.

## CheckboxInput.value_from_datadict#assign:values {lead}
Translate true and false strings to boolean values.

## CheckboxInput.value_omitted_from_data#return {lead}
HTML checkboxes don't appear in POST data if not checked, so it's
never known if the value is actually omitted.

## Select.choices {lead}
choices can be any iterable, but we may need to render this widget
multiple times. Thus, collapse it into a list so it can be consumed
more than once.

## Select.render_option#if:option_value in selected_choices/if:not self.allow_multiple_selected/call:selected_choices.remove {lead}
Only allow for a single selection.

## Select.render_options#assign:selected_choices {lead}
Normalize to strings.

## NullBooleanSelect {doc}

    A Select Widget intended to be used with NullBooleanField.
    

## ChoiceInput {doc}

    An object used by ChoiceFieldRenderer that represents a single
    <input type='$input_type'>.
    

## ChoiceInput.input_type {trail}
Subclasses must define this

## ChoiceFieldRenderer {doc}

    An object used by RadioSelect to enable customization of radio widgets.
    

## ChoiceFieldRenderer.render {doc}

        Outputs a <ul> for this set of choice fields.
        If an id was given to the field, it is applied to the <ul> (each
        item in the list will get an id of `$id_$i`).
        

## RendererMixin.renderer {trail}
subclasses must define this

## RendererMixin.__init__#assign:renderer {lead}
Override the default renderer if we were passed one.

## RendererMixin.get_renderer {doc}
Returns an instance of the renderer.

## RendererMixin.id_for_label#if:id_ {lead}
Widgets using this RendererMixin are made of a collection of
subwidgets, each with their own <label>, and distinct ID.
The IDs are made distinct by a "_X" suffix, where X is the zero-based
index of the choice field. Thus, the label for the main widget should
reference the first subwidget, hence the "_0" suffix.

## CheckboxSelectMultiple.use_required_attribute#return {lead}
Don't use the 'required' attribute because browser validation would
require all checkboxes to be checked instead of at least one.

## CheckboxSelectMultiple.value_omitted_from_data#return {lead}
HTML checkboxes don't appear in POST data if not checked, so it's
never known if the value is actually omitted.

## MultiWidget {doc}

    A widget that is composed of multiple widgets.

    Its render() method is different than other widgets', because it has to
    figure out how to split a single value for display in multiple widgets.
    The ``value`` argument can be one of two things:

        * A list.
        * A normal value (e.g., a string) that has been "compressed" from
          a list of values.

    In the second case -- i.e., if the value is NOT a list -- render() will
    first "decompress" the value into a list before rendering it. It does so by
    calling the decompress() method, which MultiWidget subclasses must
    implement. This method takes a single "compressed" value and returns a
    list.

    When render() does its HTML rendering, each value in the list is rendered
    with the corresponding widget -- the first value is rendered in the first
    widget, the second value is rendered in the second widget, etc.

    Subclasses may implement format_output(), which takes the list of rendered
    widgets and returns a string of HTML that formats them any way you'd like.

    You'll probably want to use this class with MultiValueField.
    

## MultiWidget.render#if:not isinstance(value, list) {lead}
value is a list of values, each corresponding to a widget
in self.widgets.

## MultiWidget.id_for_label#if:id_ {lead}
See the comment for RadioSelect.id_for_label()

## MultiWidget.format_output {doc}

        Given a list of rendered widgets (as strings), returns a Unicode string
        representing the HTML for the whole lot.

        This hook allows you to format the HTML design of the widgets, if
        needed.
        

## MultiWidget.decompress {doc}

        Returns a list of decompressed values for the given compressed value.
        The given value can be assumed to be valid, but not necessarily
        non-empty.
        

## MultiWidget._get_media {doc}
Media for a multiwidget is the combination of all media of the subwidgets

## SplitDateTimeWidget {doc}

    A Widget that splits datetime input into two <input type="text"> boxes.
    

## SplitHiddenDateTimeWidget {doc}

    A Widget that splits datetime input into two <input type="hidden"> inputs.
    

## SelectDateWidget {doc}

    A Widget that splits date input into three <select> boxes.

    This also serves as an example of a Widget that has more than one HTML
    element and hence implements value_from_datadict.
    

## SelectDateWidget.__init__#if:years {lead}
Optional list or tuple of years to use in the "year" select box.

## SelectDateWidget.__init__#if:months {lead}
Optional dict of months to use in the "month" select box.

## SelectDateWidget.__init__#if:isinstance(empty_label, (list, tuple)) {lead}
Optional string, list, or tuple to use as empty_label.
