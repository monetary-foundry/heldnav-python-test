from .models import Market, Position

_MARKETS = (
    Market("eth-usdc", "ETH", "USDC", 7500),
    Market("wbtc-usdc", "WBTC", "USDC", 7000),
    Market("steth-usdc", "stETH", "USDC", 6500),
)

_POSITIONS = (
    Position("pos-1001", "eth-usdc", "alice", 10000, 5200),
    Position("pos-1002", "wbtc-usdc", "bob", 1000, 500),
    Position("pos-1003", "steth-usdc", "carol", 2500, 0),
)


def markets():
    return list(_MARKETS)


def find_market(market_id):
    return next((market for market in _MARKETS if market.id == market_id), None)


def positions():
    return list(_POSITIONS)


def find_position(position_id):
    return next((position for position in _POSITIONS if position.id == position_id), None)
