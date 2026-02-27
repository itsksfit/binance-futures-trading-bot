def create_order_payload(symbol, side, order_type, quantity, price=None, stop_price=None):
    payload = {
        "symbol": symbol.upper(),
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        if not price:
            raise ValueError("Price required for LIMIT order")
        payload["price"] = price
        payload["timeInForce"] = "GTC"

    if order_type == "STOP":
        if not price or not stop_price:
            raise ValueError("Both price and stop_price are required for STOP order")

        payload["price"] = price
        payload["stopPrice"] = stop_price
        payload["timeInForce"] = "GTC"

    return payload