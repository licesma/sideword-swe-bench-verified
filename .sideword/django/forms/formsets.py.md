---
style: plain
---

## TOTAL_FORM_COUNT {lead}
special field names

## DEFAULT_MIN_NUM {lead}
default minimum number of forms in a formset

## DEFAULT_MAX_NUM {lead}
default maximum number of forms in a formset, to prevent memory exhaustion

## ManagementForm {doc}

    ``ManagementForm`` is used to keep track of how many form instances
    are displayed on the page. If adding new forms via javascript, you should
    increment the count field of this form as well.
    

## ManagementForm.__init__#assign:self.base_fields[MIN_NUM_FORM_COUNT] {lead}
MIN_NUM_FORM_COUNT and MAX_NUM_FORM_COUNT are output with the rest of
the management form, but only for the convenience of client-side
code. The POST value of them returned from the client is not checked.

## BaseFormSet {doc}

    A collection of instances of the same Form class.
    

## BaseFormSet.__iter__ {doc}
Yields the forms in the order they should be rendered

## BaseFormSet.__getitem__ {doc}
Returns the form at the given index, based on the rendering order

## BaseFormSet.__bool__ {doc}
All formsets have a management form which is not included in the length

## BaseFormSet.__nonzero__ {trail}
Python 2 compatibility

## BaseFormSet.management_form {doc}
Returns the ManagementForm instance for this FormSet.

## BaseFormSet.total_form_count {doc}
Returns the total number of forms in this FormSet.

## BaseFormSet.total_form_count#if:self.is_bound/return {lead}
return absolute_max if it is lower than the actual total form
count in the data; this is DoS protection to prevent clients
from forcing the server to instantiate arbitrary numbers of
forms

## BaseFormSet.total_form_count#if:self.is_bound/else/if:initial_forms > self.max_num >= 0 {lead}
Allow all existing related objects/inlines to be displayed,
but don't allow extra beyond max_num.

## BaseFormSet.initial_form_count {doc}
Returns the number of forms that are required in this FormSet.

## BaseFormSet.initial_form_count#if:self.is_bound/else/assign:initial_forms {lead}
Use the length of the initial data if it's there, 0 otherwise.

## BaseFormSet.forms {doc}

        Instantiate forms at first property access.
        

## BaseFormSet.forms#assign:forms {lead}
DoS protection is included in total_form_count()

## BaseFormSet.get_form_kwargs {doc}

        Return additional keyword arguments for each individual formset form.

        index will be None if the form being constructed is a new empty
        form.
        

## BaseFormSet._construct_form {doc}

        Instantiates and returns the i-th form instance in a formset.
        

## BaseFormSet._construct_form#assign:defaults/key:use_required_attribute {lead}
Don't render the HTML 'required' attribute as it may cause
incorrect validation for extra, optional, and deleted
forms in the formset.

## BaseFormSet._construct_form#if:i >= self.initial_form_count() and i >= self.min_num {lead}
Allow extra forms to be empty, unless they're part of
the minimum forms.

## BaseFormSet.initial_forms {doc}
Return a list of all the initial forms in this formset.

## BaseFormSet.extra_forms {doc}
Return a list of all the extra forms in this formset.

## BaseFormSet.cleaned_data {doc}

        Returns a list of form.cleaned_data dicts for every form in self.forms.
        

## BaseFormSet.deleted_forms {doc}

        Returns a list of forms that have been marked for deletion.
        

## BaseFormSet.deleted_forms#if:not hasattr(self, '_deleted_form_indexes') {lead}
construct _deleted_form_indexes which is just a list of form indexes
that have had their deletion widget set to True

## BaseFormSet.deleted_forms#if:not hasattr(self, '_deleted_form_indexes')/for:i in range(0, self.total_form_count())/if:i >= self.initial_form_count() and not form.has_changed() {lead}
if this is an extra form and hasn't changed, don't consider it

## BaseFormSet.ordered_forms {doc}

        Returns a list of form in the order specified by the incoming data.
        Raises an AttributeError if ordering is not allowed.
        

## BaseFormSet.ordered_forms#if:not hasattr(self, '_ordering') {lead}
Construct _ordering, which is a list of (form_index, order_field_value)
tuples. After constructing this list, we'll sort it by order_field_value
so we have a way to get to the form indexes in the order specified
by the form data.

## BaseFormSet.ordered_forms#if:not hasattr(self, '_ordering')/for:i in range(0, self.total_form_count())/if:i >= self.initial_form_count() and not form.has_changed() {lead}
if this is an extra form and hasn't changed, don't consider it

## BaseFormSet.ordered_forms#if:not hasattr(self, '_ordering')/for:i in range(0, self.total_form_count())/if:self.can_delete and self._should_delete_form(form) {lead}
don't add data marked for deletion to self.ordered_data

## BaseFormSet.ordered_forms#if:not hasattr(self, '_ordering')/for:i in range(0, self.total_form_count()) {post}
After we're done populating self._ordering, sort it.
A sort function to order things numerically ascending, but
None should be sorted below anything else. Allowing None as
a comparison value makes it so we can leave ordering fields
blank.

## BaseFormSet.ordered_forms.compare_ordering_key#if:k[1] is None/return/item:1 {trail}
+infinity, larger than any number

## BaseFormSet.ordered_forms#return {lead}
Return a list of form.cleaned_data dicts in the order specified by
the form data.

## BaseFormSet.non_form_errors {doc}

        Returns an ErrorList of errors that aren't associated with a particular
        form -- i.e., from formset.clean(). Returns an empty ErrorList if there
        are none.
        

## BaseFormSet.errors {doc}

        Returns a list of form.errors for every form in self.forms.
        

## BaseFormSet.total_error_count {doc}

        Returns the number of errors across all forms in the formset.
        

## BaseFormSet._should_delete_form {doc}

        Returns whether or not the form was marked for deletion.
        

## BaseFormSet.is_valid {doc}

        Returns True if every form in self.forms is valid.
        

## BaseFormSet.is_valid#assign:forms_valid {lead}
We loop over every form.errors here rather than short circuiting on the
first failure to make sure validation gets triggered for every form.

## BaseFormSet.is_valid#expr:self.errors {lead}
This triggers a full clean.

## BaseFormSet.is_valid#for:i in range(0, self.total_form_count())/if:self.can_delete/if:self._should_delete_form(form)/continue {lead}
This form is going to be deleted so any of its errors
should not cause the entire formset to be invalid.

## BaseFormSet.full_clean {doc}

        Cleans all of self.data and populates self._errors and
        self._non_form_errors.
        

## BaseFormSet.full_clean#if:not self.is_bound {trail}
Stop further processing.

## BaseFormSet.full_clean#try/call:self.clean {lead}
Give self.clean() a chance to do cross-form validation.

## BaseFormSet.clean {doc}

        Hook for doing any extra formset-wide cleaning after Form.clean() has
        been called on every form. Any ValidationError raised by this method
        will not be associated with a particular form; it will be accessible
        via formset.non_form_errors()
        

## BaseFormSet.has_changed {doc}

        Returns true if data in any form differs from initial.
        

## BaseFormSet.add_fields {doc}
A hook for adding extra fields on to each form instance.

## BaseFormSet.add_fields#if:self.can_order/if:index is not None and index < self.initial_form_count() {lead}
Only pre-fill the ordering field for initial forms.

## BaseFormSet.is_multipart {doc}

        Returns True if the formset needs to be multipart, i.e. it
        has FileInput. Otherwise, False.
        

## BaseFormSet.media#if:self.forms {lead}
All the forms on a FormSet are the same, so you only need to
interrogate the first form for media.

## BaseFormSet.as_table {doc}
Returns this formset rendered as HTML <tr>s -- excluding the <table></table>.

## BaseFormSet.as_table#assign:forms {lead}
XXX: there is no semantic division between forms here, there
probably should be. It might make sense to render each form as a
table row with each field as a td.

## BaseFormSet.as_p {doc}
Returns this formset rendered as HTML <p>s.

## BaseFormSet.as_ul {doc}
Returns this formset rendered as HTML <li>s.

## formset_factory {doc}
Return a FormSet for the given form class.

## formset_factory#assign:absolute_max {lead}
hard limit on forms instantiated, to prevent memory-exhaustion attacks
limit is simply max_num + DEFAULT_MAX_NUM (which is 2*DEFAULT_MAX_NUM
if max_num is None in the first place)

## all_valid {doc}
Returns true if every formset in formsets is valid.
