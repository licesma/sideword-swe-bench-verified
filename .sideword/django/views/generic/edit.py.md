---
style: plain
---

## FormMixin {doc}
Provide a way to show and handle a form in a request.

## FormMixin.get_initial {doc}
Return the initial data to use for forms on this view.

## FormMixin.get_prefix {doc}
Return the prefix to use for forms.

## FormMixin.get_form_class {doc}
Return the form class to use.

## FormMixin.get_form {doc}
Return an instance of the form to be used in this view.

## FormMixin.get_form_kwargs {doc}
Return the keyword arguments for instantiating the form.

## FormMixin.get_success_url {doc}
Return the URL to redirect to after processing a valid form.

## FormMixin.get_success_url#return/arg:self.success_url {trail}
success_url may be lazy

## FormMixin.form_valid {doc}
If the form is valid, redirect to the supplied URL.

## FormMixin.form_invalid {doc}
If the form is invalid, render the invalid form.

## FormMixin.get_context_data {doc}
Insert the form into the context dict.

## ModelFormMixin {doc}
Provide a way to show and handle a ModelForm in a request.

## ModelFormMixin.get_form_class {doc}
Return the form class to use in this view.

## ModelFormMixin.get_form_class#if:self.form_class/else/if:self.model is not None/assign:model {lead}
If a model has been explicitly provided, use it

## ModelFormMixin.get_form_class#if:self.form_class/else/if:self.model is not None/elif:getattr(self, 'object', None) is not None/assign:model {lead}
If this view is operating on a single object, use
the class of that object

## ModelFormMixin.get_form_class#if:self.form_class/else/if:self.model is not None/else/assign:model {lead}
Try to get a queryset and extract the model class
from that

## ModelFormMixin.get_form_kwargs {doc}
Return the keyword arguments for instantiating the form.

## ModelFormMixin.get_success_url {doc}
Return the URL to redirect to after processing a valid form.

## ModelFormMixin.form_valid {doc}
If the form is valid, save the associated model.

## ProcessFormView {doc}
Render a form on GET and processes it on POST.

## ProcessFormView.get {doc}
Handle GET requests: instantiate a blank version of the form.

## ProcessFormView.post {doc}

        Handle POST requests: instantiate a form instance with the passed
        POST variables and then check if it's valid.
        

## ProcessFormView.put {lead}
PUT is a valid HTTP verb for creating (with a known URL) or editing an
object, note that browsers only support POST for now.

## BaseFormView {doc}
A base view for displaying a form.

## FormView {doc}
A view for displaying a form and rendering a template response.

## BaseCreateView {doc}

    Base view for creating a new object instance.

    Using this base class requires subclassing to provide a response mixin.
    

## CreateView {doc}

    View for creating a new object, with a response rendered by a template.
    

## BaseUpdateView {doc}

    Base view for updating an existing object.

    Using this base class requires subclassing to provide a response mixin.
    

## UpdateView {doc}
View for updating an object, with a response rendered by a template.

## DeletionMixin {doc}
Provide the ability to delete objects.

## DeletionMixin.delete {doc}

        Call the delete() method on the fetched object and then redirect to the
        success URL.
        

## DeletionMixin.post {lead}
Add support for browsers which only accept GET and POST for now.

## BaseDeleteView {doc}

    Base view for deleting an object.

    Using this base class requires subclassing to provide a response mixin.
    

## BaseDeleteView.object {lead}
Set self.object before the usual form processing flow.
Inlined because having DeletionMixin as the first base, for
get_success_url(), makes leveraging super() with ProcessFormView
overly complex.

## DeleteView {doc}

    View for deleting an object retrieved with self.get_object(), with a
    response rendered by a template.
    
