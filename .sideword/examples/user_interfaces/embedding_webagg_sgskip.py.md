---
style: plain
---

## <module> {doc}

================
Embedding WebAgg
================

This example demonstrates how to embed Matplotlib WebAgg interactive plotting
in your own web application and framework.  It is not necessary to do all this
if you merely want to display a plot in a browser or use Matplotlib's built-in
Tornado-based server "on the side".

The framework being used must support web sockets.


## create_figure {doc}

    Creates a simple example figure.
    

## html_content {lead}
The following is the content of the web page.  You would normally
generate this using some sort of template facility in your web
framework, but here we just use Python string formatting.

## MyApplication.MainPage {doc}

        Serves the main HTML page.
        

## MyApplication.MplJs {doc}

        Serves the generated matplotlib javascript file.  The content
        is dynamically generated based on which toolbar functions the
        user has defined.  Call `FigureManagerWebAgg` to get its
        content.
        

## MyApplication.Download {doc}

        Handles downloading of the figure in various file formats.
        

## MyApplication.WebSocket {doc}

        A websocket for interactive communication between the plot in
        the browser and the server.

        In addition to the methods required by tornado, it is required to
        have two callback methods:

            - ``send_json(json_content)`` is called by matplotlib when
              it needs to send json to the browser.  `json_content` is
              a JSON tree (Python dictionary), and it is the responsibility
              of this implementation to encode it as a string to send over
              the socket.

            - ``send_binary(blob)`` is called to send binary image data
              to the browser.
        

## MyApplication.WebSocket.open#assign:manager {lead}
Register the websocket with the FigureManager.

## MyApplication.WebSocket.on_close#assign:manager {lead}
When the socket is closed, deregister the websocket with
the FigureManager.

## MyApplication.WebSocket.on_message#param:self {post}
The 'supports_binary' message is relevant to the
websocket itself.  The other messages get passed along
to matplotlib as-is.

## MyApplication.WebSocket.on_message#assign:message {lead}
Every message has a "type" and a "figure_id".

## MyApplication.__init__#call:super().__init__/arg:[ (r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': FigureManagerWebAgg.get_static_file_path()}), (r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), ('/', self.MainPage), ('/mpl.js', self.MplJs), ('/ws', self.WebSocket), (r'/download.([a-z0-9.]+)', self.Download), ]/item:(r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': FigureManagerWebAgg.get_static_file_path()}) {lead}
Static files for the CSS and JS

## MyApplication.__init__#call:super().__init__/arg:[ (r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': FigureManagerWebAgg.get_static_file_path()}), (r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), ('/', self.MainPage), ('/mpl.js', self.MplJs), ('/ws', self.WebSocket), (r'/download.([a-z0-9.]+)', self.Download), ]/item:(r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}) {lead}
Static images for the toolbar

## MyApplication.__init__#call:super().__init__/arg:[ (r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': FigureManagerWebAgg.get_static_file_path()}), (r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), ('/', self.MainPage), ('/mpl.js', self.MplJs), ('/ws', self.WebSocket), (r'/download.([a-z0-9.]+)', self.Download), ]/item:('/', self.MainPage) {lead}
The page that contains all of the pieces

## MyApplication.__init__#call:super().__init__/arg:[ (r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': FigureManagerWebAgg.get_static_file_path()}), (r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), ('/', self.MainPage), ('/mpl.js', self.MplJs), ('/ws', self.WebSocket), (r'/download.([a-z0-9.]+)', self.Download), ]/item:('/ws', self.WebSocket) {lead}
Sends images and events to the browser, and receives
events from the browser

## MyApplication.__init__#call:super().__init__/arg:[ (r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': FigureManagerWebAgg.get_static_file_path()}), (r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), ('/', self.MainPage), ('/mpl.js', self.MplJs), ('/ws', self.WebSocket), (r'/download.([a-z0-9.]+)', self.Download), ]/item:(r'/download.([a-z0-9.]+)', self.Download) {lead}
Handles the downloading (i.e., saving) of static images
