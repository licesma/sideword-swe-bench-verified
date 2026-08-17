---
style: plain
---

## <module> {doc}
Interactive figures in the IPython notebook

## <module> {lead}
Note: There is a notebook in
lib/matplotlib/backends/web_backend/nbagg_uat.ipynb to help verify
that changes made maintain expected behaviour.

## <module>#try/import:ipykernel.comm {lead}
Jupyter/IPython 4.x or later

## <module>#try/except:ImportError/import:IPython.kernel.comm {lead}
Jupyter/IPython 3.x or earlier

## connection_info {doc}

    Return a string showing the figure and connection status for the backend.

    This is intended as a diagnostic tool, and not for general use.
    

## _FONT_AWESOME_CLASSES {lead}
Note: Version 3.2 and 4.x icons
http://fontawesome.io/3.2.1/icons/
http://fontawesome.io/
the `fa fa-xxx` part targets font-awesome 4, (IPython 3.x)
the icon-xxx targets font awesome 3.21 (IPython 2.x)

## NavigationIPy.toolitems {lead}
Use the standard toolbar items + download button

## FigureManagerNbAgg.display_js#call:display {lead}
XXX How to do this just once? It has to deal with multiple
browser instances using the same kernel (require.js - but the
file isn't static?).

## FigureManagerNbAgg.reshow {doc}

        A special method to re-show the figure in the notebook.

        

## FigureManagerNbAgg.destroy#for:comm in list(self.web_sockets) {lead}
need to copy comms as callbacks will modify this list

## FigureManagerNbAgg.clearup_closed {doc}
Clear up any closed Comms.

## FigureCanvasNbAgg.new_timer#return {lead}
docstring inherited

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

## CommSocket.send_binary#assign:data {lead}
The comm is ascii, so we always send the image in base64
encoded data URL form.

## CommSocket.on_message#param:self {post}
The 'supports_binary' message is relevant to the
websocket itself.  The other messages get passed along
to matplotlib as-is.

## CommSocket.on_message#assign:message {lead}
Every message has a "type" and a "figure_id".

## _BackendNbAgg.show#import:matplotlib._pylab_helpers {lead}
\# TODO: something to do when keyword block==False ?

## _BackendNbAgg.show#for:manager in managers/if:hasattr(manager, '_cidgcf') {lead}
plt.figure adds an event which puts the figure in focus
in the activeQue. Disable this behaviour, as it results in
figures being put as the active figure after they have been
shown, even in non-interactive mode.
