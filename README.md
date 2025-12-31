# Cost of Thriving Data Extraction Tool

A Python tool for extracting economic and housing data from publicly available sources (BLS, HUD, etc.) and combining them into formatted Excel reports.

## Features

- **BLS Data Extraction**: Fetch economic data from the Bureau of Labor Statistics API
  - Consumer Price Index (CPI) data
  - Employment and wage statistics
  - Multiple series support
  - Multi-year data extraction

- **HUD Data Extraction**: Extract housing data from HUD sources
  - Fair Market Rents (FMR)
  - Area Median Income
  - Multiple year support

- **Excel Export**: Create professionally formatted Excel reports
  - Multiple sheets for different datasets
  - Auto-formatted headers
  - Frozen panes and auto-filters
  - Auto-adjusted column widths
  - Summary sheet with metadata

- **Modular Design**: Easy to extend with new data sources

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Cost-of-Thriving-Analysis
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Quick Start

Run the example script to extract data and create a report:

```bash
python src/main.py
```

This will:
1. Extract BLS data for multiple economic indicators (2015-2024)
2. Combine the data into a formatted Excel file
3. Save the output to the `output/` directory

## Usage Examples

### Basic Usage

```python
from src.extractors import BLSExtractor
from src.utils import ExcelFormatter

# Initialize BLS extractor
bls = BLSExtractor()

# Extract CPI data
series_dict = {
    'CPI All Items': 'CUUR0000SA0',
    'CPI Housing': 'CUUR0000SAH',
}

data = bls.extract_multiple_series(series_dict, 2020, 2024)

# Create Excel report
formatter = ExcelFormatter('output/report.xlsx')
formatter.create_workbook({'BLS Data': data})
```

### Extract Multiple BLS Series

```python
from src.main import DataExtractionTool
from config import BLS_SERIES

tool = DataExtractionTool()

# Define series to extract
series = {
    'CPI All Items': BLS_SERIES['cpi_all'],
    'CPI Housing': BLS_SERIES['cpi_housing'],
    'Average Hourly Earnings': BLS_SERIES['avg_hourly_earnings'],
}

# Extract data
data = tool.extract_bls_data(series, 2015, 2024)

# Create report
tool.create_combined_report('my_report.xlsx')
```

### Custom Data Extraction

```python
from src.extractors import BLSExtractor

# Initialize with API key for higher rate limits
bls = BLSExtractor(api_key='your-api-key-here')

# Extract specific series
series_ids = ['CUUR0000SA0', 'CUUR0000SAH']
data = bls.extract(series_ids, 2020, 2024)

# Get annual averages
annual_data = bls.get_annual_data(series_ids, 2020, 2024)
```

## Project Structure

```
Cost-of-Thriving-Analysis/
├── src/
│   ├── __init__.py
│   ├── main.py                 # Main orchestration script
│   ├── extractors/
│   │   ├── __init__.py
│   │   ├── base.py            # Base extractor class
│   │   ├── bls_extractor.py   # BLS data extractor
│   │   └── hud_extractor.py   # HUD data extractor
│   └── utils/
│       ├── __init__.py
│       └── excel_formatter.py  # Excel formatting utilities
├── output/                     # Output directory for reports
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Configuration

Edit `config.py` to customize:

- BLS API settings and series IDs
- HUD data source URLs
- Output directory
- Default year ranges
- Excel formatting options

### Adding Your BLS API Key

For higher rate limits (500 requests/day instead of 25), register for a free API key at:
https://www.bls.gov/developers/home.htm

Then update `config.py`:
```python
BLS_REGISTRATION_KEY = 'your-api-key-here'
```

## Available BLS Series

The tool includes pre-configured series IDs for:

- **CPI-U All Items** (`CUUR0000SA0`)
- **CPI-U Food** (`CUUR0000SAF1`)
- **CPI-U Housing** (`CUUR0000SAH`)
- **CPI-U Transportation** (`CUUR0000SAT`)
- **CPI-U Medical Care** (`CUUR0000SAM`)
- **Average Hourly Earnings** (`CES0500000003`)
- **Unemployment Rate** (`LNS14000000`)

Find more series IDs at: https://www.bls.gov/data/

## Extending the Tool

### Adding a New Data Source

1. Create a new extractor class in `src/extractors/`:

```python
from .base import BaseExtractor
import pandas as pd

class MyDataExtractor(BaseExtractor):
    def __init__(self):
        super().__init__("MyDataSource")

    def extract(self, **kwargs) -> pd.DataFrame:
        # Implement data extraction logic
        pass

    def validate_data(self, data: pd.DataFrame) -> bool:
        # Implement validation logic
        return True
```

2. Add it to `src/extractors/__init__.py`
3. Use it in your scripts

### Custom Excel Formatting

```python
from src.utils import ExcelFormatter

formatter = ExcelFormatter('output.xlsx')
formatter.create_workbook(
    sheets={'Sheet1': data},
    freeze_panes=True,
    auto_filter=True,
    bold_headers=True,
    header_color='4472C4',  # Blue
    header_font_color='FFFFFF'  # White
)
```

## Data Sources

### Bureau of Labor Statistics (BLS)
- **API Documentation**: https://www.bls.gov/developers/
- **Series ID Finder**: https://www.bls.gov/data/
- **Rate Limits**:
  - Without registration: 25 requests/day
  - With registration: 500 requests/day

### HUD (Department of Housing and Urban Development)
- **Fair Market Rents**: https://www.huduser.gov/portal/datasets/fmr.html
- **Income Limits**: https://www.huduser.gov/portal/datasets/il.html

*Note: HUD data extraction currently requires manual file download or additional implementation for automated scraping.*

## Troubleshooting

### BLS API Errors

If you get rate limit errors:
1. Register for a free API key
2. Add it to `config.py`
3. Reduce the number of series or years per request

### Missing Dependencies

```bash
pip install -r requirements.txt --upgrade
```

### Excel File Locked

Close any open Excel files before running the tool.

## Future Enhancements

- [ ] Automated HUD data scraping
- [ ] Support for additional data sources (Census Bureau, FRED, etc.)
- [ ] Data visualization and charts
- [ ] Command-line interface (CLI)
- [ ] Data caching to reduce API calls
- [ ] Automated data updates
- [ ] Web interface

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## License

MIT License - Feel free to use this tool for your projects.

## Contact

For questions or support, please open an issue on GitHub.

## Acknowledgments

- Data provided by the U.S. Bureau of Labor Statistics
- Data provided by the U.S. Department of Housing and Urban Development
