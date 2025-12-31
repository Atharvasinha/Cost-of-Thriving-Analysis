"""
Advanced example: Custom data extraction and analysis
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.extractors import BLSExtractor
from src.utils import ExcelFormatter
import pandas as pd


def calculate_inflation_rates(cpi_data: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate year-over-year inflation rates from CPI data

    Args:
        cpi_data: DataFrame with year and CPI value columns

    Returns:
        DataFrame with inflation rates added
    """
    data = cpi_data.copy()

    # Ensure data is sorted by year
    data = data.sort_values('year')

    # Calculate year-over-year change
    for col in data.columns:
        if col != 'year' and pd.api.types.is_numeric_dtype(data[col]):
            data[f'{col}_inflation_rate'] = data[col].pct_change() * 100

    return data


def compare_income_vs_costs():
    """
    Example: Compare income growth vs. cost increases
    """
    print("="*70)
    print("ADVANCED EXAMPLE: Income vs. Cost Analysis")
    print("="*70)

    # Initialize BLS extractor
    bls = BLSExtractor()

    # Define series for comparison
    series = {
        'CPI_All_Items': 'CUUR0000SA0',
        'CPI_Housing': 'CUUR0000SAH',
        'CPI_Medical': 'CUUR0000SAM',
        'CPI_Food': 'CUUR0000SAF1',
        'Avg_Hourly_Earnings': 'CES0500000003',
    }

    # Extract data
    print("\nExtracting BLS data...")
    data = bls.extract_multiple_series(series, 2015, 2024)

    # Calculate inflation rates
    print("Calculating inflation rates...")
    data_with_inflation = calculate_inflation_rates(data)

    # Create analysis sheets
    sheets = {
        'Raw Data': data,
        'With Inflation Rates': data_with_inflation,
    }

    # Calculate summary statistics
    summary_stats = data.describe()
    sheets['Summary Statistics'] = summary_stats

    # Create Excel report
    print("\nCreating Excel report...")
    output_path = 'output/advanced_analysis.xlsx'
    os.makedirs('output', exist_ok=True)

    formatter = ExcelFormatter(output_path)
    formatter.create_workbook(
        sheets=sheets,
        freeze_panes=True,
        auto_filter=True,
        bold_headers=True,
        auto_width=True,
        header_color='2E75B6',
        header_font_color='FFFFFF'
    )

    print(f"\nReport saved to: {output_path}")
    print("\nData Preview:")
    print(data_with_inflation.head(10))

    return data_with_inflation


def custom_series_extraction():
    """
    Example: Extract custom BLS series
    """
    print("\n" + "="*70)
    print("CUSTOM SERIES EXTRACTION")
    print("="*70)

    bls = BLSExtractor()

    # Custom series (example: state-level unemployment)
    custom_series = {
        'US_Unemployment': 'LNS14000000',
        'CA_Unemployment': 'LASST060000000000003',  # California
        'TX_Unemployment': 'LASST480000000000003',  # Texas
        'NY_Unemployment': 'LASST360000000000003',  # New York
    }

    print("\nExtracting custom series...")
    data = bls.extract_multiple_series(custom_series, 2020, 2024)

    print("\nCustom Series Data:")
    print(data)

    return data


def multi_year_comparison():
    """
    Example: Compare data across different time periods
    """
    print("\n" + "="*70)
    print("MULTI-YEAR COMPARISON")
    print("="*70)

    bls = BLSExtractor()

    # Extract CPI for housing
    series = {'CPI_Housing': 'CUUR0000SAH'}

    # Get data for different periods
    period1 = bls.extract_multiple_series(series, 2000, 2010)
    period1['period'] = '2000-2010'

    period2 = bls.extract_multiple_series(series, 2011, 2020)
    period2['period'] = '2011-2020'

    period3 = bls.extract_multiple_series(series, 2021, 2024)
    period3['period'] = '2021-2024'

    # Combine periods
    combined = pd.concat([period1, period2, period3], ignore_index=True)

    # Calculate average by period
    period_avg = combined.groupby('period')['CPI_Housing'].mean().reset_index()
    period_avg.columns = ['Period', 'Avg_CPI_Housing']

    print("\nAverage CPI Housing by Period:")
    print(period_avg)

    # Create report
    sheets = {
        'Combined Data': combined,
        'Period Averages': period_avg,
    }

    output_path = 'output/period_comparison.xlsx'
    formatter = ExcelFormatter(output_path)
    formatter.create_workbook(sheets=sheets)

    print(f"\nReport saved to: {output_path}")

    return combined


if __name__ == "__main__":
    # Run examples
    try:
        # Example 1: Income vs. Cost Analysis
        compare_income_vs_costs()

        # Example 2: Custom Series
        custom_series_extraction()

        # Example 3: Multi-year Comparison
        multi_year_comparison()

        print("\n" + "="*70)
        print("All examples completed successfully!")
        print("="*70)

    except Exception as e:
        print(f"\nError running examples: {e}")
        import traceback
        traceback.print_exc()
