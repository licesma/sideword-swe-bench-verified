---
style: plain
---

## BoundField {doc}
A Field plus data

## BoundField.__str__ {doc}
Render this field as an HTML widget.

## BoundField.subwidgets {doc}

        Most widgets yield a single subwidget, but others like RadioSelect and
        CheckboxSelectMultiple produce one subwidget for each choice.

        This property is cached so that only one database query occurs when
        rendering ModelChoiceFields.
        

## BoundField.__bool__#return {lead}
BoundField evaluates to True even if it doesn't have subwidgets.

## BoundField.__getitem__#if:not isinstance(idx, (int, slice)) {lead}
Prevent unnecessary reevaluation when accessing BoundField's attrs
from templates.

## BoundField.errors {doc}

        Return an ErrorList (empty if there are no errors) for this field.
        

## BoundField.as_widget {doc}

        Render the field by rendering the passed widget, adding any HTML
        attributes passed as attrs. If a widget isn't specified, use the
        field's default widget.
        

## BoundField.as_text {doc}

        Return a string of HTML for representing this as an <input type="text">.
        

## BoundField.as_textarea {doc}
Return a string of HTML for representing this as a <textarea>.

## BoundField.as_hidden {doc}

        Return a string of HTML for representing this as an <input type="hidden">.
        

## BoundField.data {doc}

        Return the data for this BoundField, or None if it wasn't given.
        

## BoundField.value {doc}

        Return the value for this BoundField, using the initial value if
        the form is not bound or the data otherwise.
        

## BoundField._has_changed#if:field.show_hidden_initial/try/except:ValidationError/return {lead}
Always assume data has changed if validation fails.

## BoundField.label_tag {doc}

        Wrap the given contents in a <label>, if the field has an ID attribute.
        contents should be mark_safe'd to avoid HTML escaping. If contents
        aren't given, use the field's HTML-escaped label.

        If attrs are given, use them as HTML attributes on the <label> tag.

        label_suffix overrides the form's label_suffix.
        

## BoundField.label_tag#if:label_suffix and contents and contents[-1] not in _(':?.!') {lead~1}
Only add the suffix if the label does not end in punctuation.

## BoundField.label_tag#if:label_suffix and contents and contents[-1] not in _(':?.!') {lead~2}
characters will prevent the default label_suffix to be appended to the label

## BoundField.css_classes {doc}

        Return a string of space-separated CSS classes for this field.
        

## BoundField.is_hidden {doc}
Return True if this BoundField's widget is hidden.

## BoundField.auto_id {doc}

        Calculate and return the ID attribute for this BoundField, if the
        associated Form has specified auto_id. Return an empty string otherwise.
        

## BoundField.auto_id#assign:auto_id {trail}
Boolean or string

## BoundField.id_for_label {doc}

        Wrapper around the field widget's `id_for_label` method.
        Useful, for example, for focusing on this field regardless of whether
        it has a single widget or a MultiWidget.
        

## BoundField.build_widget_attrs#assign:attrs/arg:attrs {trail}
Copy attrs to avoid modifying the argument.

## BoundField.build_widget_attrs#if:widget.use_required_attribute(self.initial) and self.field.required and self.form.use_required_attribute/if:hasattr(self.field, 'require_all_fields') and not self.field.require_all_fields and isinstance(self.field.widget, MultiWidget) {lead}
MultiValueField has require_all_fields: if False, fall back
on subfields.

## BoundWidget {doc}

    A container class used for iterating over widgets. This is useful for
    widgets that have choices. For example, the following can be used in a
    template:

    {% for radio in myform.beatles %}
      <label for="{{ radio.id_for_label }}">
        {{ radio.choice_label }}
        <span class="radio">{{ radio.tag }}</span>
      </label>
    {% endfor %}
    
