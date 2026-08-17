---
style: plain
---

## AutocompleteJsonView {doc}
Handle AutocompleteWidget's AJAX requests for data.

## AutocompleteJsonView.get {doc}

        Return a JsonResponse with search results as defined in
        serialize_result(), by default:
        {
            results: [{id: "123" text: "foo"}],
            pagination: {more: true}
        }
        

## AutocompleteJsonView.serialize_result {doc}

        Convert the provided model object to a dictionary that is added to the
        results list.
        

## AutocompleteJsonView.get_paginator {doc}
Use the ModelAdmin's paginator.

## AutocompleteJsonView.get_queryset {doc}
Return queryset based on ModelAdmin.get_search_results().

## AutocompleteJsonView.process_request {doc}

        Validate request integrity, extract and return request parameters.

        Since the subsequent view permission check requires the target model
        admin, which is determined here, raise PermissionDenied if the
        requested app, model or field are malformed.

        Raise Http404 if the target model admin is not configured properly with
        search_fields.
        

## AutocompleteJsonView.process_request#try~2 {lead}
Retrieve objects from parameters.

## AutocompleteJsonView.process_request#if:not model_admin.get_search_fields(request) {lead}
Validate suitability of objects.

## AutocompleteJsonView.has_perm {doc}
Check if user has permission to access the related model.
