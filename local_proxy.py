"""本地 electron-builder 二进制镜像：替换含 macOS 符号链接的 winCodeSign 包，其余转发到 npmmirror。"""
import http.server
import os
import urllib.request

LOCAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "local-mirror")
UPSTREAM = "https://npmmirror.com/mirrors/electron-builder-binaries/"


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        rel = self.path.lstrip("/").split("?")[0]
        local = os.path.normpath(os.path.join(LOCAL, rel.replace("/", os.sep)))
        if local.startswith(LOCAL) and os.path.isfile(local):
            with open(local, "rb") as f:
                data = f.read()
            self.send_response(200)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        try:
            with urllib.request.urlopen(UPSTREAM + rel, timeout=90) as r:
                data = r.read()
            self.send_response(200)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except Exception as e:
            self.send_error(502, str(e))

    def log_message(self, fmt, *args):
        print("[mirror]", fmt % args, flush=True)


if __name__ == "__main__":
    http.server.ThreadingHTTPServer(("127.0.0.1", 8899), Handler).serve_forever()
