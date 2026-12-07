

# - Import modules to follow my CONVENTIONS 

import os           # for OS commands to clear the screen
import random       # for random number generation
import time         # for time functions
import art          # for ASCII art
import time         # for time funcdtions




# - Define "global" variables 

http_codes = {
    200: "OK - The request was successful.",
    201: "Created - The request was successful and a new resource was created.",
    204: "No Content - The request was successful, but there is no content to return.",
    400: "Bad Request - The server could not understand the request due to invalid syntax.",
    401: "Unauthorized - Authentication is required to access the resource.",
    403: "Forbidden - The client does not have permission to access the resource.",
    404: "Not Found - The requested resource could not be found.",
    405: "Method Not Allowed - The request method is not supported for the resource.",
    500: "Internal Server Error - The server encountered an unexpected condition.",
    502: "Bad Gateway - The server received an invalid response from an upstream server.",
    503: "Service Unavailable - The server is not ready to handle the request.",
    504: "Gateway Timeout - The server did not receive a timely response from an upstream server."
    }

#! - Clear screen fuction 

def clear_screen():
    if os.name == 'nt':  # 'nt' stands for Windows
        os.system('cls')
    else:  # For macOS and Linux (posix-based systems)
        os.system('clear')


