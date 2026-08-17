---
style: plain
---

## Paginator.validate_number {doc}

        Validates the given 1-based page number.
        

## Paginator.page {doc}

        Returns a Page object for the given 1-based page number.
        

## Paginator._get_page {doc}

        Returns an instance of a single page.

        This hook can be used by subclasses to use an alternative to the
        standard :cls:`Page` object.
        

## Paginator.count {doc}

        Returns the total number of objects, across all pages.
        

## Paginator.count#try/except:(AttributeError, TypeError)/return {lead}
AttributeError if object_list has no count() method.
TypeError if object_list.count() requires arguments
(i.e. is of type list).

## Paginator.num_pages {doc}

        Returns the total number of pages.
        

## Paginator.page_range {doc}

        Returns a 1-based range of pages for iterating through within
        a template for loop.
        

## Paginator._check_object_list_is_ordered {doc}

        Warn if self.object_list is unordered (typically a QuerySet).
        

## QuerySetPaginator {trail}
For backwards-compatibility.

## Page.__getitem__#if:not isinstance(self.object_list, list) {lead}
The object_list is converted to a list so that if it was a QuerySet
it won't be a database hit per __getitem__.

## Page.start_index {doc}

        Returns the 1-based index of the first object on this page,
        relative to total objects in the paginator.
        

## Page.start_index#if:self.paginator.count == 0 {lead}
Special case, return zero if no items.

## Page.end_index {doc}

        Returns the 1-based index of the last object on this page,
        relative to total objects found (hits).
        

## Page.end_index#if:self.number == self.paginator.num_pages {lead}
Special case for the last page because there can be orphans.
