---
style: numpy
---

## <module> {doc}
Storage providers backends for Memory caching.

## concurrency_safe_write {doc}
Writes an object into a unique file in a concurrency-safe way.

## StoreBackendBase {doc}
Helper Abstract Base Class which defines all methods that
       a StorageBackend must implement.

## StoreBackendBase._open_item {doc}
Opens an item on the store and return a file-like object.

        This method is private and only used by the StoreBackendMixin object.

        Parameters
        ----------
        f: a file-like object
            The file-like object where an item is stored and retrieved
        mode: string, optional
            the mode in which the file-like object is opened allowed valued are
            'rb', 'wb'

        Returns
        -------
        a file-like object
        

## StoreBackendBase._item_exists {doc}
Checks if an item location exists in the store.

        This method is private and only used by the StoreBackendMixin object.

        Parameters
        ----------
        location: string
            The location of an item. On a filesystem, this corresponds to the
            absolute path, including the filename, of a file.

        Returns
        -------
        True if the item exists, False otherwise
        

## StoreBackendBase._move_item {doc}
Moves an item from src to dst in the store.

        This method is private and only used by the StoreBackendMixin object.

        Parameters
        ----------
        src: string
            The source location of an item
        dst: string
            The destination location of an item
        

## StoreBackendBase.create_location {doc}
Creates a location on the store.

        Parameters
        ----------
        location: string
            The location in the store. On a filesystem, this corresponds to a
            directory.
        

## StoreBackendBase.clear_location {doc}
Clears a location on the store.

        Parameters
        ----------
        location: string
            The location in the store. On a filesystem, this corresponds to a
            directory or a filename absolute path
        

## StoreBackendBase.get_items {doc}
Returns the whole list of items available in the store.

        Returns
        -------
        The list of items identified by their ids (e.g filename in a
        filesystem).
        

## StoreBackendBase.configure {doc}
Configures the store.

        Parameters
        ----------
        location: string
            The base location used by the store. On a filesystem, this
            corresponds to a directory.
        verbose: int
            The level of verbosity of the store
        backend_options: dict
            Contains a dictionnary of named paremeters used to configure the
            store backend.
        

## StoreBackendMixin {doc}
Class providing all logic for managing the store in a generic way.

    The StoreBackend subclass has to implement 3 methods: create_location,
    clear_location and configure. The StoreBackend also has to provide
    a private _open_item, _item_exists and _move_item methods. The _open_item
    method has to have the same signature as the builtin open and return a
    file-like object.
    

## StoreBackendMixin.load_item {doc}
Load an item from the store given its path as a list of
           strings.

## StoreBackendMixin.load_item#if:mmap_mode is None {lead}
file-like object cannot be used when mmap_mode is set

## StoreBackendMixin.dump_item {doc}
Dump an item in the store at the path given as a list of
           strings.

## StoreBackendMixin.clear_item {doc}
Clear the item at the path, given as a list of strings.

## StoreBackendMixin.contains_item {doc}
Check if there is an item at the path, given as a list of
           strings

## StoreBackendMixin.get_item_info {doc}
Return information about item.

## StoreBackendMixin.get_metadata {doc}
Return actual metadata of an item.

## StoreBackendMixin.store_metadata {doc}
Store metadata of a computation.

## StoreBackendMixin.contains_path {doc}
Check cached function is available in store.

## StoreBackendMixin.clear_path {doc}
Clear all items with a common path in the store.

## StoreBackendMixin.store_cached_func_code {doc}
Store the code of the cached function.

## StoreBackendMixin.get_cached_func_code {doc}
Store the code of the cached function.

## StoreBackendMixin.get_cached_func_info {doc}
Return information related to the cached function if it exists.

## StoreBackendMixin.clear {doc}
Clear the whole store content.

## StoreBackendMixin.reduce_store_size {doc}
Reduce store size to keep it under the given bytes limit.

## StoreBackendMixin.reduce_store_size#for:item in items_to_delete/try/except:OSError/pass {lead}
Even with ignore_errors=True can shutil.rmtree
can raise OSErrror with [Errno 116] Stale file
handle if another process has deleted the folder
already.

## StoreBackendMixin._get_items_to_delete {doc}
Get items to delete to keep the store under a size limit.

## StoreBackendMixin._get_items_to_delete#call:items.sort {lead}
We want to delete first the cache items that were accessed a
long time ago

## StoreBackendMixin._concurrency_safe_write {doc}
Writes an object into a file in a concurrency-safe way.

## StoreBackendMixin.__repr__ {doc}
Printable representation of the store location.

## FileSystemStoreBackend {doc}
A StoreBackend used with local or network file systems.

## FileSystemStoreBackend.clear_location {doc}
Delete location on store.

## FileSystemStoreBackend.create_location {doc}
Create object location on store

## FileSystemStoreBackend.get_items {doc}
Returns the whole list of items available in the store.

## FileSystemStoreBackend.get_items#for:dirpath, _, filenames in os.walk(self.location)/if:is_cache_hash_dir/try~1/except:OSError/try/except:OSError/continue {lead}
The directory has already been deleted

## FileSystemStoreBackend.get_items#for:dirpath, _, filenames in os.walk(self.location)/if:is_cache_hash_dir/try~2/except:OSError/continue {lead}
Either output_filename or one of the files in
dirpath does not exist any more. We assume this
directory is being cleaned by another process already

## FileSystemStoreBackend.configure {doc}
Configure the store backend.

        For this backend, valid store options are 'compress' and 'mmap_mode'
        

## FileSystemStoreBackend.location {lead}
setup location directory

## FileSystemStoreBackend.compress {lead}
item can be stored compressed for faster I/O

## FileSystemStoreBackend.configure#assign:mmap_mode {lead}
FileSystemStoreBackend can be used with mmap_mode options under
certain conditions.
