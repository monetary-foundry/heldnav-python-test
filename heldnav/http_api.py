import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from . import desk
from .risk import evaluate_borrow


def _json_bytes(value):
    return json.dumps(value, separators=(",", ":")).encode("utf-8")


class HeldnavHandler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = _json_bytes(payload)
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0:
                raise ValueError("request body is required")
            value = json.loads(self.rfile.read(length))
            if not isinstance(value, dict):
                raise ValueError("request body must be a JSON object")
            return value
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            raise ValueError("invalid JSON body") from exc

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/health":
            return self._send_json(200, {"status": "ok"})
        if path == "/v1/markets":
            return self._send_json(200, [self._market_json(m) for m in desk.markets()])
        if path.startswith("/v1/markets/"):
            market = desk.find_market(path.removeprefix("/v1/markets/"))
            if market is None:
                return self._send_json(404, {"error": "unknown market"})
            return self._send_json(200, self._market_json(market))
        if path == "/v1/positions":
            return self._send_json(200, [self._position_json(p) for p in desk.positions()])
        if path.startswith("/v1/positions/") and path.count("/") == 3:
            position = desk.find_position(path.removeprefix("/v1/positions/"))
            if position is None:
                return self._send_json(404, {"error": "unknown position"})
            return self._send_json(200, self._position_json(position))
        return self._send_json(404, {"error": "not found"})

    def do_POST(self):
        path = urlparse(self.path).path
        try:
            body = self._read_json()
            if path == "/v1/borrow-check":
                result = evaluate_borrow(
                    self._int_field(body, "collateral_value"),
                    self._int_field(body, "existing_debt"),
                    self._int_field(body, "additional_borrow"),
                    self._int_field(body, "max_ltv_bps"),
                )
                return self._send_json(200, self._result_json(result))

            prefix, suffix = "/v1/positions/", "/borrow-check"
            if path.startswith(prefix) and path.endswith(suffix):
                position_id = path[len(prefix):-len(suffix)]
                if not position_id or "/" in position_id:
                    return self._send_json(404, {"error": "not found"})
                position = desk.find_position(position_id)
                if position is None:
                    return self._send_json(404, {"error": "unknown position"})
                market = desk.find_market(position.market_id)
                if market is None:
                    return self._send_json(404, {"error": "unknown market"})
                result = evaluate_borrow(
                    position.collateral_value, position.debt,
                    self._int_field(body, "additional_borrow"), market.max_ltv_bps,
                )
                return self._send_json(200, self._result_json(result))
            return self._send_json(404, {"error": "not found"})
        except (ValueError, TypeError) as exc:
            return self._send_json(400, {"error": str(exc)})
        except NotImplementedError as exc:
            return self._send_json(500, {"error": str(exc)})

    @staticmethod
    def _int_field(body, key):
        value = body.get(key)
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"invalid or missing {key}")
        return value

    @staticmethod
    def _market_json(m):
        return {"id": m.id, "collateral_symbol": m.collateral_symbol,
                "debt_symbol": m.debt_symbol, "max_ltv_bps": m.max_ltv_bps}

    @staticmethod
    def _position_json(p):
        return {"id": p.id, "market_id": p.market_id, "owner": p.owner,
                "collateral_value": p.collateral_value, "debt": p.debt}

    @staticmethod
    def _result_json(r):
        return {"allowed": r.allowed, "max_debt": r.max_debt, "total_debt": r.total_debt}


def serve(port=8080):
    server = ThreadingHTTPServer(("0.0.0.0", port), HeldnavHandler)
    print(f"Heldnav risk service listening on :{port}")
    server.serve_forever()
