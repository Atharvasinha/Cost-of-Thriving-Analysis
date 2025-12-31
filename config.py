"""
Configuration file for data extraction tool
"""

# BLS API Configuration
BLS_API_URL = "https://api.bls.gov/publicAPI/v2/timeseries/data/"
BLS_REGISTRATION_KEY = None  # Optional: Set your BLS API key for higher rate limits

# Common BLS Series IDs
BLS_SERIES = {
    'cpi_all': 'CUUR0000SA0',  # CPI-U All Items
    'cpi_food': 'CUUR0000SAF1',  # CPI-U Food
    'cpi_housing': 'CUUR0000SAH',  # CPI-U Housing
    'cpi_transportation': 'CUUR0000SAT',  # CPI-U Transportation
    'cpi_medical': 'CUUR0000SAM',  # CPI-U Medical Care
    'avg_hourly_earnings': 'CES0500000003',  # Average Hourly Earnings
    'unemployment_rate': 'LNS14000000',  # Unemployment Rate
}

# HUD Data Configuration
HUD_DATA_SOURCES = {
    'fair_market_rents': 'https://www.huduser.gov/portal/datasets/fmr.html',
    'median_family_income': 'https://www.huduser.gov/portal/datasets/il.html',
}

# Output Configuration
OUTPUT_DIR = 'output'
DEFAULT_YEAR_RANGE = (2010, 2024)

# Excel Formatting
EXCEL_CONFIG = {
    'freeze_panes': True,
    'auto_filter': True,
    'column_width': 15,
    'header_bold': True,
}
