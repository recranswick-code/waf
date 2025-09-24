"""
Utility functions for the WAF application.
"""

# Global DEBUG variable - can be imported by other modules
DEBUG = False

def debug_log(message):
    """
    Prints debug messages if DEBUG is True.
    
    Args:
        message (str): The debug message to print.
    """
    if DEBUG:
        print(f"[DEBUG] {message}")
