---
style: plain
---

## SessionStore {doc}

    Implements database session store.
    

## SessionStore.get_model_class#import:django.contrib.sessions.models {lead}
Avoids a circular import and allows importing SessionStore when
django.contrib.sessions is not in INSTALLED_APPS.

## SessionStore.create#while:True/try/call:self.save {lead}
Save immediately to ensure we have a unique entry in the
database.

## SessionStore.create#while:True/try/except:CreateError/continue {lead}
Key wasn't unique. Try again.

## SessionStore.create_model_instance {doc}

        Return a new instance of the session model object, which represents the
        current session state. Intended to be used for saving the session data
        to the database.
        

## SessionStore.save {doc}

        Saves the current session data to the database. If 'must_create' is
        True, a database error will be raised if the saving operation doesn't
        create a *new* entry (as opposed to possibly updating an existing
        entry).
        
