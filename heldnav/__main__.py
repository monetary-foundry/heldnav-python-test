import os

from .http_api import serve


if __name__ == "__main__":
    serve(int(os.environ.get("PORT", "8080")))
