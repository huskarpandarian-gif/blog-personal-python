from pathlib import Path
from urllib.parse import unquote
from wsgiref.simple_server import make_server
import mimetypes

BASE_DIR = Path(__file__).resolve().parent
PAGES_DIR = BASE_DIR / "pages"
STATIC_DIR = BASE_DIR / "static"

ROUTES = {
    "/": "index.html",
    "/about": "about.html",
    "/skills": "skills.html",
    "/projects": "projects.html",
    "/blog": "blog.html",
    "/contact": "contact.html",
}

def response(start_response, status, body, content_type="text/html; charset=utf-8"):
    if isinstance(body, str):
        body = body.encode("utf-8")
    start_response(status, [
        ("Content-Type", content_type),
        ("Content-Length", str(len(body))),
        ("X-Content-Type-Options", "nosniff"),
    ])
    return [body]

def app(environ, start_response):
    """Minimal WSGI application using only Python's standard library."""
    method = environ.get("REQUEST_METHOD", "GET").upper()
    if method not in ("GET", "HEAD"):
        return response(start_response, "405 Method Not Allowed",
                        "<h1>405 - Method Not Allowed</h1>")

    path = unquote(environ.get("PATH_INFO", "/"))

    if path in ROUTES:
        file_path = PAGES_DIR / ROUTES[path]
    elif path.startswith("/static/"):
        relative = path.removeprefix("/static/")
        file_path = (STATIC_DIR / relative).resolve()
        # Prevent path traversal outside the static directory.
        try:
            file_path.relative_to(STATIC_DIR.resolve())
        except ValueError:
            return response(start_response, "404 Not Found", "<h1>404 - Not Found</h1>")
    else:
        return response(start_response, "404 Not Found",
                        (PAGES_DIR / "404.html").read_bytes()
                        if (PAGES_DIR / "404.html").exists()
                        else "<h1>404 - Page not found</h1>")

    if not file_path.is_file():
        return response(start_response, "404 Not Found", "<h1>404 - Not Found</h1>")

    content_type = mimetypes.guess_type(str(file_path))[0] or "application/octet-stream"
    if content_type.startswith("text/") or content_type in ("application/javascript", "application/json"):
        content_type += "; charset=utf-8"

    body = file_path.read_bytes()
    start_response("200 OK", [
        ("Content-Type", content_type),
        ("Content-Length", str(len(body))),
        ("X-Content-Type-Options", "nosniff"),
    ])
    return [b"" if method == "HEAD" else body]

if __name__ == "__main__":
    # Local development server. App Engine runs the WSGI callable above.
    with make_server("127.0.0.1", 8080, app) as server:
        print("Blog running at http://127.0.0.1:8080")
        server.serve_forever()
