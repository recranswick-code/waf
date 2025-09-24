
from waf import WAF
from http.server import HTTPServer
import argparse
from util import debug_log
import util

def run(server_class=HTTPServer, handler_class=WAF, ip_address='127.0.0.1', port=8080):
    """
    Starts an HTTP server with the specified handler, IP address, and port.

    Args:
        server_class: The HTTP server class to use (default: HTTPServer).
        handler_class: The request handler class to use (default: WAF).
        ip_address (str): The IP address to bind the server to (default: '127.0.0.1').
        port (int): The port number to listen on (default: 8080).
    """
    debug_log(f"Initializing server at {ip_address}:{port} with handler {handler_class.__name__}")
    server_address = (ip_address, port)
    httpd = server_class(server_address, handler_class)
    debug_log("HTTP server created, entering serve_forever loop")
    print(f"Serving HTTP on {ip_address} port {port}...")
    httpd.serve_forever()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        description='HTTP Server that serves "<p>Hello World</p>" on every request.'
    )
    parser.add_argument(
        '-i', '--ip_address',
        default='127.0.0.1',
        help='IP address to listen on (default: 127.0.0.1)'
    )
    parser.add_argument(
        '-p', '--port',
        type=int,
        default=8080,
        help='Port to listen on (default: 8080)'
    )
    parser.add_argument(
        '-d', '--debug',
        action='store_true',
        help='Enable debug mode'
    )
    args = parser.parse_args()
    if args.debug:
        util.DEBUG = True
    debug_log("Parsed command line arguments")
    run(ip_address=args.ip_address, port=args.port)
