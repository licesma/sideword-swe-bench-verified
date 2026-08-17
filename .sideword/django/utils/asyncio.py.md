---
style: plain
---

## async_unsafe {doc}

    Decorator to mark functions as async-unsafe. Someone trying to access
    the function while in an async context will get an error message.
    

## async_unsafe.decorator.inner#try {lead}
Detect a running event loop in this thread.

## async_unsafe.decorator.inner#return {lead}
Pass onward.

## async_unsafe#if:callable(message) {lead}
If the message is actually a function, then be a no-arguments decorator.
