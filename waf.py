from http.server import BaseHTTPRequestHandler
import yaml
import os
import re
from util import debug_log

class WAF(BaseHTTPRequestHandler):
    """
    Web Application Firewall (WAF) HTTP request handler.
    Uses a filter method to determine response based on request path and reroute.yaml configuration.
    """

    
    def filter(self):
        """
        Determines the HTTP response based on the request path and reroute.yaml configuration.


        Returns:
            dict: A dictionary containing:
                - 'status_code' (int): HTTP status code to send.
                - 'headers' (dict): Headers to include in the response.
                - 'body' (str): HTML body to send in the response.
        """
        debug_log("filter() method called")
        
        # Path to reroute.yaml in the same directory as this script
        reroute_path = os.path.join(os.path.dirname(__file__), 'reroute.yaml')
        debug_log(f"Determined reroute path: {reroute_path}")
        
        
        reroutes = {}

        # Load reroute.yaml if it exists
        if os.path.exists(reroute_path):
            debug_log(f"Found reroute.yaml file at {reroute_path}, attempting to read")
            with open(reroute_path, 'r') as f:
                reroutes = yaml.safe_load(f) or {}
            debug_log(f"Successfully loaded reroute.yaml with {len(reroutes)} entries")
        else:
            debug_log(f"reroute.yaml file not found at {reroute_path}")

        path = self.path
        debug_log(f"Processing request path: {path}")
        
        # Use reroute.yaml for all responses if available
        if path in reroutes and path != 'default':
            debug_log(f"Found specific route configuration for path: {path}")
            entry = reroutes[path]
            response = {
                'status_code': entry.get('status_code'),
                'headers': entry.get('headers'),
                'body': entry.get('body')
            }
            debug_log(f"Returning response for {path}: status={response['status_code']}")
        # If not found in reroute.yaml, use a default
        else:
            debug_log(f"Path {path} not found in reroutes or is 'default', using default configuration")
            # If reroute.yaml has a default key, use it
            entry = reroutes['default']
            response = {
                'status_code': entry.get('status_code'),
                'headers': entry.get('headers'),
                'body': entry.get('body')
            }
            debug_log(f"Returning default response: status={response['status_code']}")

            
        return response

    
    def do_GET(self):
        """
        Handles GET requests by using the filter method to determine the response.
        """
        debug_log(f"do_GET() method called for path: {self.path}")
        
        response = self.filter()
        debug_log(f"Filter returned response with status: {response['status_code']}")
        
        self.send_response(response['status_code'])
        debug_log(f"Sent HTTP status code: {response['status_code']}")
        
        for key, value in response['headers'].items():
            self.send_header(key, value)
            debug_log(f"Sent header: {key}: {value}")
            
        self.end_headers()
        debug_log("Finished sending headers")
        
        self.wfile.write(response['body'].encode())
        debug_log(f"Sent response body ({len(response['body'])} characters)")

