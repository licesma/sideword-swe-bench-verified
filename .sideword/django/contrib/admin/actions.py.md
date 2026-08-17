---
style: plain
---

## <module> {doc}

Built-in, globally-available admin actions.


## delete_selected {doc}

    Default action which deletes the selected objects.

    This action first displays a confirmation page which shows all the
    deleteable objects, or, if the user has no permission one of the related
    childs (foreignkeys), a "permission denied" message.

    Next, it deletes all selected objects and redirects back to the change list.
    

## delete_selected#if:not modeladmin.has_delete_permission(request) {lead}
Check that the user has delete permission for the actual model

## delete_selected#assign:deletable_objects, model_count, perms_needed, protected {lead}
Populate deletable_objects, a data structure of all related objects that
will also be deleted.

## delete_selected#if:request.POST.get('post') and not protected {lead}
The user has already confirmed the deletion.
Do the deletion and return a None to display the change list view again.

## delete_selected#if:request.POST.get('post') and not protected/return {lead}
Return None to display the change list page again.

## delete_selected#return {lead}
Display the confirmation page
