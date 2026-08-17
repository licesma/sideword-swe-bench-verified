---
style: plain
---

## BaseManager.creation_counter {lead}
To retain order, track each time a Manager instance is created.

## BaseManager.auto_created {lead}
Set to True for the 'objects' managers that are automatically created.

## BaseManager.use_in_migrations {lead}
: If set to True the manager will be serialized into migrations and will
: thus be available in e.g. RunPython operations.

## BaseManager.__new__#assign:obj {lead}
Capture the arguments to make returning them trivial.

## BaseManager.__str__ {doc}
Return "app_label.model_label.manager_name".

## BaseManager.deconstruct {doc}

        Return a 5-tuple of the form (as_manager (True), manager_class,
        queryset_class, args, kwargs).

        Raise a ValueError if the manager is dynamically generated.
        

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/return {lead}
using MyQuerySet.as_manager()

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/return/item:True {trail}
as_manager

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/return/item:None~1 {trail}
manager_class

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/return/item:'%s.%s' % (qs_class.__module__, qs_class.__name__) {trail}
qs_class

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/return/item:None~2 {trail}
args

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/return/item:None~3 {trail}
kwargs

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/else/assign:module {lead}
Make sure it's actually there and not an inner class

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/else/return/item:False {trail}
as_manager

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/else/return/item:'%s.%s' % (module_name, name) {trail}
manager_class

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/else/return/item:None {trail}
qs_class

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/else/return/item:self._constructor_args[0] {trail}
args

## BaseManager.deconstruct#if:getattr(self, '_built_with_as_manager', False)/else/return/item:self._constructor_args[1] {trail}
kwargs

## BaseManager._get_queryset_methods#for:name, method in inspect.getmembers(queryset_class, predicate=inspect.isfunction)/if:hasattr(cls, name) {lead}
Only copy missing methods.

## BaseManager._get_queryset_methods#for:name, method in inspect.getmembers(queryset_class, predicate=inspect.isfunction)/assign:queryset_only {lead}
Only copy public methods or methods with the attribute `queryset_only=False`.

## BaseManager._get_queryset_methods#for:name, method in inspect.getmembers(queryset_class, predicate=inspect.isfunction)/assign:new_methods[name] {lead}
Copy the method onto the manager.

## BaseManager._set_creation_counter {doc}

        Set the creation counter value for this instance and increment the
        class-level copy.
        

## BaseManager.get_queryset {lead}
\######################
PROXIES TO QUERYSET #
\######################

## BaseManager.get_queryset {doc}

        Return a new QuerySet object. Subclasses can override this method to
        customize the behavior of the Manager.
        

## BaseManager.all#return {lead}
We can't proxy this method through the `QuerySet` like we do for the
rest of the `QuerySet` methods. This is because `QuerySet.all()`
works by creating a "copy" of the current queryset and in making said
copy, all the cached `prefetch_related` lookups are lost. See the
implementation of `RelatedManager.get_queryset()` for a better
understanding of how this comes into play.
