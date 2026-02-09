CREATE TABLE IF NOT EXISTS items (
    id TEXT PRIMARY KEY,
    name TEXT,
    grade TEXT,
    stock_quantity REAL,
    current_rate REAL
);

CREATE TABLE IF NOT EXISTS parties (
    id TEXT PRIMARY KEY,
    name TEXT,
    type TEXT,
    phone TEXT,
    place TEXT,
    current_balance REAL
);

CREATE TABLE IF NOT EXISTS transactions (
    id TEXT PRIMARY KEY,
    date TEXT,
    type TEXT,
    party_id TEXT,
    amount REAL,
    description TEXT
);

CREATE TABLE IF NOT EXISTS purchases (
    id TEXT PRIMARY KEY,
    transaction_id TEXT,
    item_id TEXT,
    weight REAL,
    rate REAL,
    total REAL
);