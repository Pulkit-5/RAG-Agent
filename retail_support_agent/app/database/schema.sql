
PRAGMA foreign_keys = ON;

-- 1. Customers
CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    tier TEXT NOT NULL CHECK (
        tier IN ('STANDARD', 'GOLD', 'PLATINUM')
    ),
    city TEXT,
    joined_year INTEGER
);

-- 2. Products
CREATE TABLE IF NOT EXISTS products (
    sku TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL CHECK (price > 0),
    warranty_months INTEGER NOT NULL CHECK (warranty_months >= 0)
);

-- 3. Orders
CREATE TABLE IF NOT EXISTS orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    order_date TEXT NOT NULL,
    status TEXT NOT NULL CHECK (
        status IN ('PLACED', 'SHIPPED', 'DELIVERED', 'CANCELLED')
    ),
    payment_method TEXT NOT NULL CHECK (
        payment_method IN ('UPI', 'CARD', 'COD')
    ),
    delivery_note TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- 4. Order items
CREATE TABLE IF NOT EXISTS order_items (
    order_id TEXT NOT NULL,
    sku TEXT NOT NULL,
    qty INTEGER NOT NULL CHECK (qty >= 1),
    net_unit_price REAL NOT NULL CHECK (net_unit_price > 0),
    delivered_on TEXT,

    PRIMARY KEY (order_id, sku),

    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (sku) REFERENCES products(sku),

    CHECK (delivered_on IS NULL OR length(delivered_on) = 10)
);

-- 5. Returns
CREATE TABLE IF NOT EXISTS returns (
    return_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL,
    sku TEXT NOT NULL,
    requested_on TEXT NOT NULL,
    reason TEXT NOT NULL CHECK (
        reason IN ('DEFECTIVE', 'DAMAGED', 'WRONG_ITEM', 'CHANGED_MIND')
    ),
    status TEXT NOT NULL CHECK (
        status IN ('REQUESTED', 'PICKED_UP', 'REFUNDED', 'REJECTED')
    ),
    refund_amount REAL,

    FOREIGN KEY (order_id, sku)
        REFERENCES order_items(order_id, sku)
);

-- 6. Rule registry
CREATE TABLE IF NOT EXISTS rule_registry (
    rule_id TEXT PRIMARY KEY,
    description TEXT NOT NULL,
    parameter TEXT NOT NULL,
    operator TEXT NOT NULL,
    value TEXT NOT NULL,
    scope_categories TEXT NOT NULL DEFAULT 'ALL',
    scope_tiers TEXT NOT NULL DEFAULT 'ALL',
    effective_from TEXT NOT NULL,
    effective_to TEXT,
    source_doc_id TEXT NOT NULL,
    source_section TEXT NOT NULL
);

-- Additional table: policy source metadata
CREATE TABLE IF NOT EXISTS source_register (
    doc_id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    issuer TEXT,
    authority_level INTEGER NOT NULL CHECK (
        authority_level BETWEEN 1 AND 5
    ),
    doc_type TEXT,
    version TEXT,
    effective_from TEXT NOT NULL,
    effective_to TEXT,
    supersedes TEXT,
    scope_categories TEXT DEFAULT 'ALL',
    scope_tiers TEXT DEFAULT 'ALL',
    provenance TEXT,
    retrieved_on TEXT,
    synthetic TEXT DEFAULT 'N'
);

-- Performance indexes
CREATE INDEX IF NOT EXISTS idx_orders_customer
ON orders(customer_id);

CREATE INDEX IF NOT EXISTS idx_order_items_sku
ON order_items(sku);

CREATE INDEX IF NOT EXISTS idx_rules_parameter
ON rule_registry(parameter);

CREATE INDEX IF NOT EXISTS idx_rules_effective_dates
ON rule_registry(effective_from, effective_to);
