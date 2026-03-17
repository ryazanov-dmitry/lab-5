import http.server
import ssl

server_address = ('0.0.0.0', 4443)
httpd = http.server.HTTPServer(server_address, http.server.SimpleHTTPRequestHandler)

# Path to the certificate and key you generated in Part 2
certfile = 'server.crt'
keyfile = 'server.key'

print(f"Starting secure server on https://localhost:4443")
print(f"Serving files from current directory...")

try:
    # Notice we are wrapping the standard socket with TLS
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile=certfile, keyfile=keyfile)
    httpd.socket = context.wrap_socket(httpd.socket, server_side=True)
    
    httpd.serve_forever()
except FileNotFoundError as e:
    print(f"Error: Could not find certificate files. Make sure 'server.crt' and 'server.key' are in this directory!")
except Exception as e:
    print(f"An error occurred: {e}")
