from http.server import BaseHTTPRequestHandler, HTTPServer


class BergBankHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":
            message = """
            <html>
                <head>
                    <title>Berg Bank</title>
                </head>
                <body>
                    <h1>Welcome to Berg Bank</h1>
                    <p>Your banking demonstration application is running.</p>
                    <p>Application Status: Running</p>
                </body>
            </html>
            """

            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(message.encode("utf-8"))

        elif self.path == "/health":
            message = "Berg Bank application is healthy."

            self.send_response(200)
            self.send_header("Content-type", "text/plain")
            self.end_headers()
            self.wfile.write(message.encode("utf-8"))

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b"Page not found")


server = HTTPServer(("0.0.0.0", 8000), BergBankHandler)

print("Berg Bank application is running on port 8000")

server.serve_forever()