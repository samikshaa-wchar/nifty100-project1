DROP TABLE IF EXISTS companies;
DROP TABLE IF EXISTS stock_prices;
DROP TABLE IF EXISTS financial_ratios;

CREATE TABLE companies (
    id TEXT PRIMARY KEY,
    company_logo TEXT,
    company_name TEXT,
    chart_link TEXT,
    about_company TEXT,
    website TEXT,
    nse_profile TEXT,
    bse_profile TEXT,
    face_value REAL,
    book_value REAL,
    roce_percentage REAL,
    roe_percentage REAL
);
CREATE TABLE cashflow_analysis (
    company_id TEXT,
    year TEXT,
    free_cash_flow REAL,
    capex_intensity REAL,
    fcf_conversion REAL,
    capital_pattern TEXT
);