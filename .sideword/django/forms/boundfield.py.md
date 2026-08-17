---
style: plain
---

## BoundField {doc}
A Field plus data

## BoundField.__str__ {doc}
Renders this field as an HTML widget.

## BoundField.subwidgets {doc}

        Most widgets yield a single subwidget, but others like RadioSelect and
        CheckboxSelectMultiple produce one subwidget for each choice.

        This property is cached so that only one database query occurs when
        rendering ModelChoiceFields.
        

## BoundField.__getitem__#if:not isinstance(idx, six.integer_types + (slice,)) {lead}
Prevent unnecessary reevaluation when accessing BoundField's attrs
from templates.

## BoundField.errors {doc}

        Returns an ErrorList for this field. Returns an empty ErrorList
        if there are none.
        

## BoundField.as_widget {doc}

        Renders the field by rendering the passed widget, adding any HTML
        attributes passed as attrs.  If no widget is specified, then the
        field's default widget will be used.
        

## BoundField.as_text {doc}

        Returns a string of HTML for representing this as an <input type="text">.
        

## BoundField.as_textarea {doc}
Returns a string of HTML for representing this as a <textarea>.

## BoundField.as_hidden {doc}

        Returns a string of HTML for representing this as an <input type="hidden">.
        

## BoundField.data {doc}

        Returns the data for this BoundField, or None if it wasn't given.
        

## BoundField.value {doc}

        Returns the value for this BoundField, using the initial value if
        the form is not bound or the data otherwise.
        

## BoundField.label_tag {doc}

        Wraps the given contents in a <label>, if the field has an ID attribute.
        contents should be 'mark_safe'd to avoid HTML escaping. If contents
        aren't given, uses the field's HTML-escaped label.

        If attrs are given, they're used as HTML attributes on the <label> tag.

        label_suffix allows overriding the form's label_suffix.
        

## BoundField.label_tag#if:label_suffix and contents and contents[-1] not in _(':?.!') {lead~1}
Only add the suffix if the label does not end in punctuation.

## BoundField.label_tag#if:label_suffix and contents and contents[-1] not in _(':?.!') {lead~2}
characters will prevent the default label_suffix to be appended to the label

## BoundField.css_classes {doc}

        Returns a string of space-separated CSS classes for this field.
        

## BoundField.is_hidden {doc}
Returns True if this BoundField's widget is hidden.

## BoundField.auto_id {doc}

        Calculates and returns the ID attribute for this BoundField, if the
        associated Form has specified auto_id. Returns an empty string otherwise.
        

## BoundField.id_for_label {doc}

        Wrapper around the field widget's `id_for_label` method.
        Useful, for example, for focusing on this field regardless of whether
        it has a single widget or a MultiWidget.
        

## BoundField.initial#if:isinstance(data, (datetime.datetime, datetime.time)) and not self.field.widget.supports_microseconds {lead}
If this is an auto-generated default date, nix the microseconds for
standardized handling. See #22502.

## BoundField.build_widget_attrs#assign:attrs/arg:attrs {trail}
Copy attrs to avoid modifying the argument.
