from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
import json
import socket

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        team = os.getenv("TEAM_CODE", "")
        pod = os.getenv("POD_NAME", socket.gethostname())
        node = os.getenv("NODE_NAME", "")
        version = "v2"

        if self.path.split("?")[0] == "/whoami":
            data = {
                "team": team,
                "team_code": team,
                "teamCode": team,
                "code": team,
                "pod": pod,
                "pod_name": pod,
                "node": node,
                "node_name": node,
                "version": version
            }

            body = json.dumps(data).encode()
            content_type = "application/json"

        else:
            body = f"""
            <!DOCTYPE html>
            <html>
            <head><title>Campus Tickets</title></head>
            <body>
            <h1>Campus Tickets</h1>
            <p>Team: {team}</p>
            <p>Pod: {pod}</p>
            <p>Node: {node}</p>
            <p>Version: {version}</p>
            </body>
            </html>
            """.encode()
            content_type = "text/html; charset=utf-8"

        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
