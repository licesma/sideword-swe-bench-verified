---
style: plain
---

## FormMixin {doc}

    A mixin that provides a way to show and handle a form in a request.
    

## FormMixin.get_initial {doc}

        Returns the initial data to use for forms on this view.
        

## FormMixin.get_prefix {doc}

        Returns the prefix to use for forms on this view
        

## FormMixin.get_form_class {doc}

        Returns the form class to use in this view
        

## FormMixin.get_form {doc}

        Returns an instance of the form to be used in this view.
        

## FormMixin.get_form_kwargs {doc}

        Returns the keyword arguments for instantiating the form.
        

## FormMixin.get_success_url {doc}

        Returns the supplied success URL.
        

## FormMixin.get_success_url#if:self.success_url/assign:url {lead}
Forcing possible reverse_lazy evaluation

## FormMixin.form_valid {doc}

        If the form is valid, redirect to the supplied URL.
        

## FormMixin.form_invalid {doc}

        If the form is invalid, re-render the context data with the
        data-filled form and errors.
        

## FormMixin.get_context_data {doc}

        Insert the form into the context dict.
        

## ModelFormMixin {doc}

    A mixin that provides a way to show and handle a modelform in a request.
    

## ModelFormMixin.get_form_class {doc}

        Returns the form class to use in this view.
        

## ModelFormMixin.get_form_class#if:self.form_class/else/if:self.model is not None/assign:model {lead}
If a model has been explicitly provided, use it

## ModelFormMixin.get_form_class#if:self.form_class/else/if:self.model is not None/elif:hasattr(self, 'object') and self.object is not None/assign:model {lead}
If this view is operating on a single object, use
the class of that object

## ModelFormMixin.get_form_class#if:self.form_class/else/if:self.model is not None/else/assign:model {lead}
Try to get a queryset and extract the model class
from that

## ModelFormMixin.get_form_kwargs {doc}

        Returns the keyword arguments for instantiating the form.
        

## ModelFormMixin.get_success_url {doc}

        Returns the supplied URL.
        

## ModelFormMixin.form_valid {doc}

        If the form is valid, save the associated model.
        

## ProcessFormView {doc}

    A mixin that renders a form on GET and processes it on POST.
    

## ProcessFormView.get {doc}

        Handles GET requests and instantiates a blank version of the form.
        

## ProcessFormView.post {doc}

        Handles POST requests, instantiating a form instance with the passed
        POST variables and then checked for validity.
        

## ProcessFormView.put {lead}
PUT is a valid HTTP verb for creating (with a known URL) or editing an
object, note that browsers only support POST for now.

## BaseFormView {doc}

    A base view for displaying a form
    

## FormView {doc}

    A view for displaying a form, and rendering a template response.
    

## BaseCreateView {doc}

    Base view for creating an new object instance.

    Using this base class requires subclassing to provide a response mixin.
    

## CreateView {doc}

    View for creating a new object instance,
    with a response rendered by template.
    

## BaseUpdateView {doc}

    Base view for updating an existing object.

    Using this base class requires subclassing to provide a response mixin.
    

## UpdateView {doc}

    View for updating an object,
    with a response rendered by template.
    

## DeletionMixin {doc}

    A mixin providing the ability to delete objects
    

## DeletionMixin.delete {doc}

        Calls the delete() method on the fetched object and then
        redirects to the success URL.
        

## DeletionMixin.post {lead}
Add support for browsers which only accept GET and POST for now.

## BaseDeleteView {doc}

    Base view for deleting an object.

    Using this base class requires subclassing to provide a response mixin.
    

## DeleteView {doc}

    View for deleting an object retrieved with `self.get_object()`,
    with a response rendered by template.
    
