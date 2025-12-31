# Quick Start Guide

Get up and running with the Cost of Thriving Data Extraction Tool in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Run the Basic Example

Extract BLS economic data for 2015-2024:

```bash
python src/main.py
```

This will create an Excel file in the `output/` directory with:
- Consumer Price Index (All Items)
- CPI for Housing
- CPI for Food
- CPI for Transportation
- CPI for Medical Care
- Average Hourly Earnings

## Step 3: View Your Results

Open the generated Excel file in `output/` directory. You'll see:
- A **Summary** sheet with report metadata
- A **BLS Data** sheet with all extracted economic indicators
- Formatted headers, filters, and auto-sized columns

## Using the Command Line Interface

### Extract default BLS data:
```bash
python -m src.cli --bls
```

### Extract specific series:
```bash
python -m src.cli --bls --series cpi_housing avg_hourly_earnings
```

### Custom year range:
```bash
python -m src.cli --bls --start-year 2010 --end-year 2023
```

### Custom output filename:
```bash
python -m src.cli --bls --output my_analysis.xlsx
```

## Python API Usage

```python
from src.main import DataExtractionTool
from config import BLS_SERIES

# Initialize
tool = DataExtractionTool()

# Define what to extract
series = {
    'CPI All Items': BLS_SERIES['cpi_all'],
    'CPI Housing': BLS_SERIES['cpi_housing'],
}

# Extract and save
data = tool.extract_bls_data(series, 2020, 2024)
tool.create_combined_report('my_report.xlsx')
```

## Available BLS Series

Pre-configured series in `config.py`:

| Key | Description | Series ID |
|-----|-------------|-----------|
| `cpi_all` | CPI-U All Items | CUUR0000SA0 |
| `cpi_food` | CPI-U Food | CUUR0000SAF1 |
| `cpi_housing` | CPI-U Housing | CUUR0000SAH |
| `cpi_transportation` | CPI-U Transportation | CUUR0000SAT |
| `cpi_medical` | CPI-U Medical Care | CUUR0000SAM |
| `avg_hourly_earnings` | Average Hourly Earnings | CES0500000003 |
| `unemployment_rate` | Unemployment Rate | LNS14000000 |

## Getting a BLS API Key (Optional)

For higher rate limits:

1. Visit https://www.bls.gov/developers/home.htm
2. Click "Register" and fill out the form
3. Add your key to `config.py`:
   ```python
   BLS_REGISTRATION_KEY = 'your-api-key-here'
   ```

## Advanced Examples

Run the advanced examples:

```bash
python examples/advanced_example.py
```

This demonstrates:
- Calculating inflation rates
- Comparing income vs. costs
- Multi-year period comparisons
- Custom series extraction

## Troubleshooting

### Import Errors
```bash
pip install -r requirements.txt --upgrade
```

### BLS API Rate Limit
- Register for a free API key (see above)
- Or reduce the number of years/series per request

### Excel File Locked
- Close any open Excel files before running

## Next Steps

1. Read the full [README.md](README.md) for detailed documentation
2. Explore the [examples/](examples/) directory
3. Customize `config.py` for your needs
4. Add custom data sources by extending the extractors

## Need Help?

- Check the [README.md](README.md)
- Review example scripts in `examples/`
- Open an issue on GitHub
