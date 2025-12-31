"""
Main script for extracting and combining data from multiple sources
"""
import os
import sys
from datetime import datetime
from typing import Dict, List
import pandas as pd

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.extractors import BLSExtractor, HUDExtractor
from src.utils import ExcelFormatter
from config import BLS_SERIES, OUTPUT_DIR, DEFAULT_YEAR_RANGE


class DataExtractionTool:
    """
    Main tool for extracting and combining data from multiple sources
    """

    def __init__(self, output_dir: str = OUTPUT_DIR):
        """
        Initialize the data extraction tool

        Args:
            output_dir: Directory to save output files
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

        self.bls_extractor = BLSExtractor()
        self.hud_extractor = HUDExtractor()

        self.data_cache = {}

    def extract_bls_data(self, series_dict: Dict[str, str], start_year: int, end_year: int) -> pd.DataFrame:
        """
        Extract BLS data for specified series

        Args:
            series_dict: Dictionary mapping series names to BLS series IDs
            start_year: Starting year
            end_year: Ending year

        Returns:
            DataFrame with BLS data
        """
        print("\n" + "="*60)
        print("EXTRACTING BLS DATA")
        print("="*60)

        data = self.bls_extractor.extract_multiple_series(series_dict, start_year, end_year)
        self.data_cache['bls'] = data

        return data

    def extract_hud_data(self, dataset: str, years: List[int]) -> pd.DataFrame:
        """
        Extract HUD data

        Args:
            dataset: Type of HUD dataset
            years: List of years to extract

        Returns:
            DataFrame with HUD data
        """
        print("\n" + "="*60)
        print("EXTRACTING HUD DATA")
        print("="*60)

        data = self.hud_extractor.extract(dataset, years)
        self.data_cache[f'hud_{dataset}'] = data

        return data

    def create_combined_report(self, filename: str = None):
        """
        Create a combined Excel report with all extracted data

        Args:
            filename: Output filename (auto-generated if not provided)
        """
        if not self.data_cache:
            print("No data to export. Please extract data first.")
            return

        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"cost_of_thriving_data_{timestamp}.xlsx"

        filepath = os.path.join(self.output_dir, filename)

        print("\n" + "="*60)
        print("CREATING EXCEL REPORT")
        print("="*60)

        # Prepare sheets dictionary
        sheets = {}

        for key, data in self.data_cache.items():
            sheet_name = key.upper().replace('_', ' ')
            sheets[sheet_name] = data

        # Create formatted Excel file
        formatter = ExcelFormatter(filepath)
        formatter.create_workbook(
            sheets=sheets,
            freeze_panes=True,
            auto_filter=True,
            bold_headers=True,
            auto_width=True
        )

        # Add summary sheet
        summary = {
            'Report Generated': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'Number of Datasets': len(self.data_cache),
            'Output File': filename,
        }

        for key, data in self.data_cache.items():
            summary[f'{key.upper()} Records'] = len(data)

        formatter.add_summary_sheet(summary)

        print(f"\nReport saved to: {filepath}")

        return filepath


def example_usage():
    """
    Example usage of the data extraction tool
    """
    print("="*60)
    print("COST OF THRIVING DATA EXTRACTION TOOL")
    print("="*60)

    # Initialize the tool
    tool = DataExtractionTool()

    # Define the data to extract
    start_year = 2015
    end_year = 2024

    # Extract BLS data
    bls_series = {
        'CPI All Items': BLS_SERIES['cpi_all'],
        'CPI Housing': BLS_SERIES['cpi_housing'],
        'CPI Food': BLS_SERIES['cpi_food'],
        'CPI Transportation': BLS_SERIES['cpi_transportation'],
        'CPI Medical Care': BLS_SERIES['cpi_medical'],
        'Avg Hourly Earnings': BLS_SERIES['avg_hourly_earnings'],
    }

    try:
        bls_data = tool.extract_bls_data(bls_series, start_year, end_year)
        print(f"\nBLS Data Preview:")
        print(bls_data.head())
    except Exception as e:
        print(f"Error extracting BLS data: {e}")

    # Extract HUD data (placeholder - adjust based on actual needs)
    # Note: HUD extraction is currently a placeholder and needs actual implementation
    try:
        years = list(range(start_year, end_year + 1))
        # hud_data = tool.extract_hud_data('fmr', years)
        # print(f"\nHUD Data Preview:")
        # print(hud_data.head())
    except Exception as e:
        print(f"Note: HUD extraction needs additional setup: {e}")

    # Create combined report
    try:
        output_file = tool.create_combined_report()
        print(f"\n{'='*60}")
        print(f"SUCCESS! Data extracted and saved to:")
        print(f"  {output_file}")
        print(f"{'='*60}")
    except Exception as e:
        print(f"Error creating report: {e}")


if __name__ == "__main__":
    example_usage()
