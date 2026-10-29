# Heldnav Risk Engine (Python)

Python standard-library service for the Heldnav collateral desk. It lists markets and positions, and checks whether a proposed borrow stays inside the market maximum LTV.

Requires Python 3.10+. No third-party dependencies.

## Run

```bash
python -m unittest discover -s tests -v
python -m heldnav
```

The server listens on port `8080` (`PORT` overrides it). Desk-book tests pass. Borrowing-limit tests fail until the candidate task is implemented.

## Layout

- `heldnav/__main__.py` starts the HTTP server
- `heldnav/desk.py` contains market, position, and sample-book data
- `heldnav/risk.py` contains the borrow-check business logic
- `heldnav/http_api.py` exposes the JSON API
- `tests/` contains unit tests

## API

- `GET /health`
- `GET /v1/markets` and `GET /v1/markets/{id}`
- `GET /v1/positions` and `GET /v1/positions/{id}`
- `POST /v1/borrow-check` with `collateral_value`, `existing_debt`, `additional_borrow`, `max_ltv_bps`
- `POST /v1/positions/{id}/borrow-check` with `additional_borrow`

## Candidate task: implement `evaluate_borrow`

Implement only `evaluate_borrow` in `heldnav/risk.py`. Return a `BorrowResult` with `allowed`, `max_debt`, and `total_debt`. Raise `ValueError` when `max_ltv_bps` is above `10_000`.

1. `max_debt = collateral_value * max_ltv_bps // 10_000`, using integer division.
2. `total_debt = existing_debt + additional_borrow`.
3. `allowed = total_debt <= max_debt`. Borrowing exactly at the limit is allowed.
4. An LTV above `10_000` is invalid.

Assume supplied values are non-negative and calculations fit in the supported integer range. Do not change the result model, HTTP handlers, or tests. Do not add dependencies. Only edit the named function.
