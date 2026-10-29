from dataclasses import dataclass


@dataclass(frozen=True)
class Market:
    id: str
    collateral_symbol: str
    debt_symbol: str
    max_ltv_bps: int


@dataclass(frozen=True)
class Position:
    id: str
    market_id: str
    owner: str
    collateral_value: int
    debt: int


@dataclass(frozen=True)
class BorrowResult:
    allowed: bool
    max_debt: int
    total_debt: int
