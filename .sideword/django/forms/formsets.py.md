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

    Keep track of how many form instances are displayed on the page. If adding
    new forms via JavaScript, you should increment the count field of this form
    as well.
    

## ManagementForm.__init__#assign:self.base_fields[MIN_NUM_FORM_COUNT] {lead}
MIN_NUM_FORM_COUNT and MAX_NUM_FORM_COUNT are output with the rest of
the management form, but only for the convenience of client-side
code. The POST value of them returned from the client is not checked.

## ManagementForm.clean#call:cleaned_data.setdefault~1 {lead}
When the management form is invalid, we don't know how many forms
were submitted.

## BaseFormSet {doc}

    A collection of instances of the same Form class.
    

## BaseFormSet.__iter__ {doc}
Yield the forms in the order they should be rendered.

## BaseFormSet.__getitem__ {doc}
Return the form at the given index, based on the rendering order.

## BaseFormSet.__bool__ {doc}

        Return True since all formsets have a management form which is not
        included in the length.
        

## BaseFormSet.management_form {doc}
Return the ManagementForm instance for this FormSet.

## BaseFormSet.total_form_count {doc}
Return the total number of forms in this FormSet.

## BaseFormSet.total_form_count#if:self.is_bound/return {lead}
return absolute_max if it is lower than the actual total form
count in the data; this is DoS protection to prevent clients
from forcing the server to instantiate arbitrary numbers of
forms

## BaseFormSet.total_form_count#if:self.is_bound/else/if:initial_forms > self.max_num >= 0 {lead}
Allow all existing related objects/inlines to be displayed,
but don't allow extra beyond max_num.

## BaseFormSet.initial_form_count {doc}
Return the number of forms that are required in this FormSet.

## BaseFormSet.initial_form_count#if:self.is_bound/else/assign:initial_forms {lead}
Use the length of the initial data if it's there, 0 otherwise.

## BaseFormSet.forms {doc}
Instantiate forms at first property access.

## BaseFormSet.forms#return {lead}
DoS protection is included in total_form_count()

## BaseFormSet.get_form_kwargs {doc}

        Return additional keyword arguments for each individual formset form.

        index will be None if the form being constructed is a new empty
        form.
        

## BaseFormSet._construct_form {doc}
Instantiate and return the i-th form instance in a formset.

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

        Return a list of form.cleaned_data dicts for every form in self.forms.
        

## BaseFormSet.deleted_forms {doc}
Return a list of forms that have been marked for deletion.

## BaseFormSet.deleted_forms#if:not hasattr(self, '_deleted_form_indexes') {lead}
construct _deleted_form_indexes which is just a list of form indexes
that have had their deletion widget set to True

## BaseFormSet.deleted_forms#if:not hasattr(self, '_deleted_form_indexes')/for:i, form in enumerate(self.forms)/if:i >= self.initial_form_count() and not form.has_changed() {lead}
if this is an extra form and hasn't changed, don't consider it

## BaseFormSet.ordered_forms {doc}

        Return a list of form in the order specified by the incoming data.
        Raise an AttributeError if ordering is not allowed.
        

## BaseFormSet.ordered_forms#if:not hasattr(self, '_ordering') {lead}
Construct _ordering, which is a list of (form_index, order_field_value)
tuples. After constructing this list, we'll sort it by order_field_value
so we have a way to get to the form indexes in the order specified
by the form data.

## BaseFormSet.ordered_forms#if:not hasattr(self, '_ordering')/for:i, form in enumerate(self.forms)/if:i >= self.initial_form_count() and not form.has_changed() {lead}
if this is an extra form and hasn't changed, don't consider it

## BaseFormSet.ordered_forms#if:not hasattr(self, '_ordering')/for:i, form in enumerate(self.forms)/if:self.can_delete and self._should_delete_form(form) {lead}
don't add data marked for deletion to self.ordered_data

## BaseFormSet.ordered_forms#if:not hasattr(self, '_ordering')/for:i, form in enumerate(self.forms) {post}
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

        Return an ErrorList of errors that aren't associated with a particular
        form -- i.e., from formset.clean(). Return an empty ErrorList if there
        are none.
        

## BaseFormSet.errors {doc}
Return a list of form.errors for every form in self.forms.

## BaseFormSet.total_error_count {doc}
Return the number of errors across all forms in the formset.

## BaseFormSet._should_delete_form {doc}
Return whether or not the form was marked for deletion.

## BaseFormSet.is_valid {doc}
Return True if every form in self.forms is valid.

## BaseFormSet.is_valid#expr:self.errors {lead}
Accessing errors triggers a full clean the first time only.

## BaseFormSet.is_valid#assign:forms_valid {lead}
List comprehension ensures is_valid() is called for all forms.
Forms due to be deleted shouldn't cause the formset to be invalid.

## BaseFormSet.full_clean {doc}

        Clean all of self.data and populate self._errors and
        self._non_form_errors.
        

## BaseFormSet.full_clean#if:not self.is_bound {trail}
Stop further processing.

## BaseFormSet.full_clean#for:i, form in enumerate(self.forms)/if:not form.has_changed() and i >= self.initial_form_count() {lead}
Empty forms are unchanged forms beyond those with initial data.

## BaseFormSet.full_clean#for:i, form in enumerate(self.forms)/assign:form_errors {lead}
Accessing errors calls full_clean() if necessary.
_should_delete_form() requires cleaned_data.

## BaseFormSet.full_clean#try/call:self.clean {lead}
Give self.clean() a chance to do cross-form validation.

## BaseFormSet.clean {doc}

        Hook for doing any extra formset-wide cleaning after Form.clean() has
        been called on every form. Any ValidationError raised by this method
        will not be associated with a particular form; it will be accessible
        via formset.non_form_errors()
        

## BaseFormSet.has_changed {doc}
Return True if data in any form differs from initial.

## BaseFormSet.add_fields {doc}
A hook for adding extra fields on to each form instance.

## BaseFormSet.add_fields#if:self.can_order/if:index is not None and index < initial_form_count {lead}
Only pre-fill the ordering field for initial forms.

## BaseFormSet.is_multipart {doc}

        Return True if the formset needs to be multipart, i.e. it
        has FileInput, or False otherwise.
        

## BaseFormSet.media#if:self.forms {lead}
All the forms on a FormSet are the same, so you only need to
interrogate the first form for media.

## BaseFormSet.as_table {doc}
Return this formset rendered as HTML <tr>s -- excluding the <table></table>.

## BaseFormSet.as_table#assign:forms {lead}
XXX: there is no semantic division between forms here, there
probably should be. It might make sense to render each form as a
table row with each field as a td.

## BaseFormSet.as_p {doc}
Return this formset rendered as HTML <p>s.

## BaseFormSet.as_ul {doc}
Return this formset rendered as HTML <li>s.

## formset_factory {doc}
Return a FormSet for the given form class.

## formset_factory#if:absolute_max is None {lead}
absolute_max is a hard limit on forms instantiated, to prevent
memory-exhaustion attacks. Default to max_num + DEFAULT_MAX_NUM
(which is 2 * DEFAULT_MAX_NUM if max_num is None in the first place).

## all_valid {doc}
Validate every formset and return True if all are valid.

## all_valid#return {lead}
List comprehension ensures is_valid() is called for all formsets.
