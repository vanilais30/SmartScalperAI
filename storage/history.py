history = {}

def save(symbol, data):
    history[symbol] = data

def load(symbol):
    return history.get(symbol)