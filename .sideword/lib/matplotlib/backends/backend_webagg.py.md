---
style: plain
---

## <module> {doc}

Displays Agg images in the browser, with interactivity


## <module>#import:contextlib {lead}
The WebAgg backend is divided into two modules:

- `backend_webagg_core.py` contains code necessary to embed a WebAgg
  plot inside of a web application, and communicate in an abstract
  way over a web socket.

- `backend_webagg.py` contains a concrete implementation of a basic
  application, implemented with tornado.

## WebAggApplication.WebSocket.on_message#if:message['type'] == 'supports_binary' {lead}
The 'supports_binary' message is on a client-by-client
basis.  The others affect the (shared) canvas as a
whole.

## WebAggApplication.WebSocket.on_message#if:message['type'] == 'supports_binary'/else/if:manager is not None {lead}
It is possible for a figure to be closed,
but a stale figure UI is still sending messages
from the browser.

## WebAggApplication.__init__#call:super().__init__/arg:[ (url_prefix + r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': core.FigureManagerWebAgg.get_static_file_path()}), (url_prefix + r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), (url_prefix + r'/favicon.ico', self.FavIcon), (url_prefix + r'/([0-9]+)', self.SingleFigurePage, {'url_prefix': url_prefix}), (url_prefix + r'/?', self.AllFiguresPage, {'url_prefix': url_prefix}), (url_prefix + r'/js/mpl.js', self.MplJs), (url_prefix + r'/([0-9]+)/ws', self.WebSocket), (url_prefix + r'/([0-9]+)/download.([a-z0-9.]+)', self.Download), ]/item:(url_prefix + r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': core.FigureManagerWebAgg.get_static_file_path()}) {lead}
Static files for the CSS and JS

## WebAggApplication.__init__#call:super().__init__/arg:[ (url_prefix + r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': core.FigureManagerWebAgg.get_static_file_path()}), (url_prefix + r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), (url_prefix + r'/favicon.ico', self.FavIcon), (url_prefix + r'/([0-9]+)', self.SingleFigurePage, {'url_prefix': url_prefix}), (url_prefix + r'/?', self.AllFiguresPage, {'url_prefix': url_prefix}), (url_prefix + r'/js/mpl.js', self.MplJs), (url_prefix + r'/([0-9]+)/ws', self.WebSocket), (url_prefix + r'/([0-9]+)/download.([a-z0-9.]+)', self.Download), ]/item:(url_prefix + r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}) {lead}
Static images for the toolbar

## WebAggApplication.__init__#call:super().__init__/arg:[ (url_prefix + r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': core.FigureManagerWebAgg.get_static_file_path()}), (url_prefix + r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), (url_prefix + r'/favicon.ico', self.FavIcon), (url_prefix + r'/([0-9]+)', self.SingleFigurePage, {'url_prefix': url_prefix}), (url_prefix + r'/?', self.AllFiguresPage, {'url_prefix': url_prefix}), (url_prefix + r'/js/mpl.js', self.MplJs), (url_prefix + r'/([0-9]+)/ws', self.WebSocket), (url_prefix + r'/([0-9]+)/download.([a-z0-9.]+)', self.Download), ]/item:(url_prefix + r'/favicon.ico', self.FavIcon) {lead}
A Matplotlib favicon

## WebAggApplication.__init__#call:super().__init__/arg:[ (url_prefix + r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': core.FigureManagerWebAgg.get_static_file_path()}), (url_prefix + r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), (url_prefix + r'/favicon.ico', self.FavIcon), (url_prefix + r'/([0-9]+)', self.SingleFigurePage, {'url_prefix': url_prefix}), (url_prefix + r'/?', self.AllFiguresPage, {'url_prefix': url_prefix}), (url_prefix + r'/js/mpl.js', self.MplJs), (url_prefix + r'/([0-9]+)/ws', self.WebSocket), (url_prefix + r'/([0-9]+)/download.([a-z0-9.]+)', self.Download), ]/item:(url_prefix + r'/([0-9]+)', self.SingleFigurePage, {'url_prefix': url_prefix}) {lead}
The page that contains all of the pieces

## WebAggApplication.__init__#call:super().__init__/arg:[ (url_prefix + r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': core.FigureManagerWebAgg.get_static_file_path()}), (url_prefix + r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), (url_prefix + r'/favicon.ico', self.FavIcon), (url_prefix + r'/([0-9]+)', self.SingleFigurePage, {'url_prefix': url_prefix}), (url_prefix + r'/?', self.AllFiguresPage, {'url_prefix': url_prefix}), (url_prefix + r'/js/mpl.js', self.MplJs), (url_prefix + r'/([0-9]+)/ws', self.WebSocket), (url_prefix + r'/([0-9]+)/download.([a-z0-9.]+)', self.Download), ]/item:(url_prefix + r'/?', self.AllFiguresPage, {'url_prefix': url_prefix}) {lead}
The page that contains all of the figures

## WebAggApplication.__init__#call:super().__init__/arg:[ (url_prefix + r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': core.FigureManagerWebAgg.get_static_file_path()}), (url_prefix + r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), (url_prefix + r'/favicon.ico', self.FavIcon), (url_prefix + r'/([0-9]+)', self.SingleFigurePage, {'url_prefix': url_prefix}), (url_prefix + r'/?', self.AllFiguresPage, {'url_prefix': url_prefix}), (url_prefix + r'/js/mpl.js', self.MplJs), (url_prefix + r'/([0-9]+)/ws', self.WebSocket), (url_prefix + r'/([0-9]+)/download.([a-z0-9.]+)', self.Download), ]/item:(url_prefix + r'/([0-9]+)/ws', self.WebSocket) {lead}
Sends images and events to the browser, and receives
events from the browser

## WebAggApplication.__init__#call:super().__init__/arg:[ (url_prefix + r'/_static/(.*)', tornado.web.StaticFileHandler, {'path': core.FigureManagerWebAgg.get_static_file_path()}), (url_prefix + r'/_images/(.*)', tornado.web.StaticFileHandler, {'path': Path(mpl.get_data_path(), 'images')}), (url_prefix + r'/favicon.ico', self.FavIcon), (url_prefix + r'/([0-9]+)', self.SingleFigurePage, {'url_prefix': url_prefix}), (url_prefix + r'/?', self.AllFiguresPage, {'url_prefix': url_prefix}), (url_prefix + r'/js/mpl.js', self.MplJs), (url_prefix + r'/([0-9]+)/ws', self.WebSocket), (url_prefix + r'/([0-9]+)/download.([a-z0-9.]+)', self.Download), ]/item:(url_prefix + r'/([0-9]+)/download.([a-z0-9.]+)', self.Download) {lead}
Handles the downloading (i.e., saving) of static images

## WebAggApplication.initialize#assign:app {lead}
Create the class instance

## WebAggApplication.initialize.random_ports {lead}
This port selection algorithm is borrowed, more or less
verbatim, from IPython.

## WebAggApplication.initialize.random_ports {doc}

            Generate a list of n random ports near the given port.

            The first 5 ports will be sequential, and the remaining n-5 will be
            randomly selected in the range [port-2*n, port+2*n].
            

## WebAggApplication.start#assign:cls.started {lead}
Set the flag to True *before* blocking on ioloop.start()
