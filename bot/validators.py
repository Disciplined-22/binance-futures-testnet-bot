def validate_order_input(order_type, price):
    """Ensures LIMIT orders have a price."""
    if order_type.upper() == "LIMIT" and not price:
        return False, "Price is required for LIMIT orders."
    return True, None

def validate_symbol(symbol):
    """Basic check for symbol format."""
    if not symbol or len(symbol) < 5:
        return False, "Invalid Symbol format (e.g., BTCUSDT)."
    return True, None