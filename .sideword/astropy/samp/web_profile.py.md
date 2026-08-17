---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## WebProfileRequestHandler {doc}

    Handler of XMLRPC requests performed through the Web Profile.
    

## WebProfileRequestHandler._send_CORS_header#if:self.headers.get('Origin') is not None/if:method and self.command == "OPTIONS"/call:self.send_header~1 {lead}
Preflight method

## WebProfileRequestHandler._send_CORS_header#if:self.headers.get('Origin') is not None/if:method and self.command == "OPTIONS"/else/call:self.send_header~1 {lead}
Simple method

## WebProfileRequestHandler._serve_cross_domain_xml#if:self.path == "/crossdomain.xml"/assign:response {lead}
Adobe standard

## WebProfileRequestHandler._serve_cross_domain_xml#if:self.path == "/crossdomain.xml"/elif:self.path == "/clientaccesspolicy.xml"/assign:response {lead}
Microsoft standard

## WebProfileRequestHandler.do_GET#if:split_path[0] in ['/translator/{}'.format(clid) for clid in self.server.clients]/assign:urlpath {lead}
Request of a file proxying

## WebProfileXMLRPCServer {doc}

    XMLRPC server supporting the SAMP Web Profile.
    

## WebProfileXMLRPCServer.remove_client#try/except:ValueError/pass {lead}
No warning here because this method gets called for all clients,
not just web clients, and we expect it to fail for non-web
clients.

## web_profile_text_dialog#if:isinstance(request[0], str)/assign:samp_name {lead}
To support the old protocol version
