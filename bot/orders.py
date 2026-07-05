import logging
from binance.exceptions import BinanceAPIException, BinanceOrderException

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Sending order request: Symbol={symbol}, Side={side}, Type={order_type}, Qty={quantity}, Price={price}")
        
        # Format params dynamically based on order type
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity
        }
        
        if order_type.upper() == "LIMIT":
            if not price:
                raise ValueError("Price is required for LIMIT orders.")
            params["price"] = price
            params["timeInForce"] = "GTC" # Good Till Cancelled is mandatory for regular limit orders

        # Call python-binance's futures endpoint
        response = client.futures_create_order(**params)
        
        logging.info(f"Order Success Response: {response}")
        return {"success": True, "data": response}

    except BinanceAPIException as e:
        logging.error(f"Binance API Error: Code={e.code}, Message={e.message}")
        return {"success": False, "error": f"API Error ({e.code}): {e.message}"}
    except Exception as e:
        logging.error(f"Unexpected System Error: {str(e)}")
        return {"success": False, "error": str(e)}