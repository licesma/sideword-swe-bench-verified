---
style: plain
---

## <module> {doc}
Interactive figures in the IPython notebook.

## <module> {lead}
Note: There is a notebook in
lib/matplotlib/backends/web_backend/nbagg_uat.ipynb to help verify
that changes made maintain expected behaviour.

## connection_info {doc}

    Return a string showing the figure and connection status for the backend.

    This is intended as a diagnostic tool, and not for general use.
    

## _FONT_AWESOME_CLASSES {lead}
font-awesome 4 names

## NavigationIPy.toolitems {lead}
Use the standard toolbar items + download button

## FigureManagerNbAgg.display_js#call:display {lead}
XXX How to do this just once? It has to deal with multiple
browser instances using the same kernel (require.js - but the
file isn't static?).

## FigureManagerNbAgg.show#if:hasattr(self, '_cidgcf') {lead}
plt.figure adds an event which makes the figure in focus the active
one. Disable this behaviour, as it results in figures being put as
the active figure after they have been shown, even in non-interactive
mode.

## FigureManagerNbAgg.reshow {doc}

        A special method to re-show the figure in the notebook.

        

## FigureManagerNbAgg.destroy#for:comm in list(self.web_sockets) {lead}
need to copy comms as callbacks will modify this list

## FigureManagerNbAgg.clearup_closed {doc}
Clear up any closed Comms.

## CommSocket {doc}

    Manages the Comm connection between IPython and the browser (client).

    Comms are 2 way, with the CommSocket being able to publish a message
    via the send_json method, and handle a message with on_message. On the
    JS side figure.send_message and figure.ws.onmessage do the sending and
    receiving respectively.

    

## CommSocket.__init__#call:display {lead}
Publish an output area with a unique ID. The javascript can then
hook into this area.

## CommSocket.on_close#if:self.is_open() {lead}
When the socket is closed, deregister the websocket with
the FigureManager.

## CommSocket.on_close#if:self.is_open()/try/except:KeyError/pass {lead}
apparently already cleaned it up?

## CommSocket.send_binary#if:self.supports_binary/else/assign:data {lead}
The comm is ASCII, so we send the image in base64 encoded data
URL form.

## CommSocket.on_message#param:self {post}
The 'supports_binary' message is relevant to the
websocket itself.  The other messages get passed along
to matplotlib as-is.

## CommSocket.on_message#assign:message {lead}
Every message has a "type" and a "figure_id".
