---
style: plain
---

## SessionStore {doc}

    Implements a file based session store.
    

## SessionStore._get_storage_path#try/except:AttributeError/if:not os.path.isdir(storage_path) {lead}
Make sure the storage path is valid.

## SessionStore._key_to_file {doc}

        Get the file associated with this session key.
        

## SessionStore._key_to_file#if:not set(session_key).issubset(set(VALID_KEY_CHARS)) {lead}
Make sure we're not vulnerable to directory traversal. Session keys
should always be md5s, so they should never contain directory
components.

## SessionStore._last_modification {doc}

        Return the modification time of the file storing the session's content.
        

## SessionStore._expiry_date {doc}

        Return the expiry time of the file storing the session's content.
        

## SessionStore.load#try/if:file_data {lead}
Don't fail if there is no data in the session file.
We may have opened the empty placeholder file.

## SessionStore.load#try/if:file_data/assign:expiry_age {lead}
Remove expired sessions.

## SessionStore.save#assign:session_data {lead}
Get the session data now, before we start messing
with the file it is stored within.

## SessionStore.save#try~1/assign:flags {lead}
Make sure the file exists.  If it does not already exist, an
empty placeholder file is created.

## SessionStore.save#assign:dir, prefix {lead}
Write the session file without interfering with other threads
or processes.  By writing to an atomically generated temporary
file and then using the atomic os.rename() to make the complete
file visible, we avoid having to lock the session file, while
still maintaining its integrity.

Note: Locking the session file was explored, but rejected in part
because in order to be atomic and cross-platform, it required a
long-lived lock file for each session, doubling the number of
files in the session storage directory at any given time.  This
rename solution is cleaner and avoids any additional overhead
when reading the session data, which is the more common case
unless SESSION_SAVE_EVERY_REQUEST = True.

See ticket #8616.

## SessionStore.save#try~2/try/call:shutil.move {lead}
This will atomically rename the file (os.rename) if the OS
supports it. Otherwise this will result in a shutil.copy2
and os.unlink (for example on Windows). See #9084.

## SessionStore.clear_expired#for:session_file in os.listdir(storage_path)/assign:session.create {lead}
When an expired session is loaded, its file is removed, and a
new file is immediately created. Prevent this by disabling
the create() method.
