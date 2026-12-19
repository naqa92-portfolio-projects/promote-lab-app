"""Page qui dit quelle image tourne, et dans quel environnement."""

import hashlib
import html
import json
import os
import random
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = """<!doctype html>
<html lang="fr">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>{version} · {environment}</title>
<style>
  body {{ margin: 0; min-height: 100vh; display: grid; place-content: center; text-align: center;
         font-family: system-ui, sans-serif; color: #fff; background: hsl({hue} 55% 32%); }}
  h1 {{ font-size: 6rem; margin: 0; }}
  p {{ font-size: 1.5rem; margin: .5rem; }}
  code {{ font-size: 1.1rem; opacity: .85; }}
</style>
<p>Bonjour depuis {environment}</p>
<h1>{version}</h1>
<code>{digest}</code>
</html>
"""


def describe(env):
    return {
        "environment": env.get("ENVIRONMENT", "local"),
        "version": env.get("VERSION", "dev"),
        "digest": env.get("IMAGE_DIGEST", "sha256:inconnu"),
    }


def hue(version):
    """Une couleur stable par version : deux versions se distinguent pendant un canary."""
    return int(hashlib.sha256(version.encode()).hexdigest(), 16) % 360


def render(info):
    values = {key: html.escape(value) for key, value in info.items()}
    return PAGE.format(**values | {"digest": values["digest"][:19]}, hue=hue(info["version"]))


def respond(path, env, draw=random.random):
    """Rend (code, type, corps). FAILURE_RATE injecte un défaut sur les pages, jamais sur /healthz."""
    if path == "/healthz":
        return 200, "text/plain", "ok"
    if path not in ("/", "/version"):
        return 404, "text/plain", "introuvable"
    if draw() < float(env.get("FAILURE_RATE", "0")):
        return 500, "text/plain", "erreur"
    info = describe(env)
    if path == "/version":
        return 200, "application/json", json.dumps(info)
    return 200, "text/html; charset=utf-8", render(info)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, content_type, body = respond(self.path, os.environ)
        payload = body.encode()
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format, *args):
        if self.path != "/healthz":
            super().log_message(format, *args)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
