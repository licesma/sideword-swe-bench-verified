---
style: plain
---

## <module> {lead}
Autoreloading launcher.
Borrowed from Peter Hunt and the CherryPy project (http://www.cherrypy.org).
Some taken from Ian Bicking's Paste (http://pythonpaste.org/).

Portions copyright (c) 2004, CherryPy Team (team@cherrypy.org)
All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright notice,
      this list of conditions and the following disclaimer in the documentation
      and/or other materials provided with the distribution.
    * Neither the name of the CherryPy Team nor the names of its contributors
      may be used to endorse or promote products derived from this software
      without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

## <module>#try~1 {lead}
This import does nothing, but it's necessary to avoid some race conditions
in the threading module. See http://code.djangoproject.com/ticket/2330 .

## <module>#try~3/import:pyinotify {lead}
Test whether inotify is enabled and likely to work

## gen_filenames {doc}

    Returns a list of filenames referenced in sys.modules and translation
    files.
    

## gen_filenames#global:_cached_modules {lead}
N.B. ``list(...)`` is needed, because this runs in parallel with
application code which might be mutating ``sys.modules``, and this will
fail with RuntimeError: cannot mutate dictionary while iterating

## gen_filenames#if:_cached_modules == module_values/if:only_new {lead}
No changes in module list, short-circuit the function

## gen_filenames#if:not _cached_filenames and settings.USE_I18N/assign:basedirs~1 {lead}
Add the names of the .mo files that can be generated
by compilemessages management command to the list of files watched.

## inotify_code_changed {doc}

    Checks for changed code using inotify. After being called
    it blocks until a change event has been fired.
    

## inotify_code_changed.update_watch#if:sender and getattr(sender, 'handles_files', False)/return {lead}
No need to update watches when request serves files.
(sender is supposed to be a django.core.handlers.BaseHandler subclass)

## inotify_code_changed#call:request_finished.connect {lead}
New modules may get imported when a request is processed.

## inotify_code_changed#call:update_watch {lead}
Block until an event happens.

## inotify_code_changed#return {lead}
If we are here the code must have changed.

## check_errors.wrapper#try/except:Exception/if:getattr(ev, 'filename', None) is None/assign:filename {lead}
get the filename from the last item in the stack

## reloader_thread#while:RUN_RELOADER/if:change == FILE_MODIFIED/call:sys.exit/arg:3 {trail}
force reload
