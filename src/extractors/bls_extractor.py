"""
BLS (Bureau of Labor Statistics) data extractor
"""
import requests
import pandas as pd
from typing import List, Dict, Any, Optional
from .base import BaseExtractor
import time


class BLSExtractor(BaseExtractor):
    """
    Extractor for BLS public data API
    """

    API_URL = "https://api.bls.gov/publicAPI/v2/timeseries/data/"

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize BLS extractor

        Args:
            api_key: Optional BLS API registration key for higher rate limits
        """
        super().__init__("BLS")
        self.api_key = api_key

    def extract(self, series_ids: List[str], start_year: int, end_year: int,
                catalog: bool = False, calculations: bool = False,
                annual_averages: bool = True) -> pd.DataFrame:
        """
        Extract data from BLS API

        Args:
            series_ids: List of BLS series IDs to extract
            start_year: Starting year for data
            end_year: Ending year for data
            catalog: Include catalog metadata
            calculations: Include calculations
            annual_averages: Include annual averages

        Returns:
            DataFrame with extracted BLS data
        """
        print(f"Extracting BLS data for {len(series_ids)} series from {start_year} to {end_year}...")

        # Build request payload
        payload = {
            'seriesid': series_ids,
            'startyear': str(start_year),
            'endyear': str(end_year),
            'catalog': catalog,
            'calculations': calculations,
            'annualaverage': annual_averages
        }

        if self.api_key:
            payload['registrationkey'] = self.api_key

        headers = {'Content-Type': 'application/json'}

        try:
            response = requests.post(self.API_URL, json=payload, headers=headers)
            response.raise_for_status()
            json_data = response.json()

            if json_data['status'] != 'REQUEST_SUCCEEDED':
                raise Exception(f"BLS API error: {json_data.get('message', 'Unknown error')}")

            # Parse the response
            all_data = []
            for series in json_data['Results']['series']:
                series_id = series['seriesID']
                for item in series['data']:
                    all_data.append({
                        'series_id': series_id,
                        'year': int(item['year']),
                        'period': item['period'],
                        'period_name': item.get('periodName', ''),
                        'value': float(item['value']) if item['value'] != '' else None,
                        'footnotes': ', '.join([f['text'] for f in item.get('footnotes', [])])
                    })

            self.data = pd.DataFrame(all_data)

            if not self.validate_data(self.data):
                raise Exception("Data validation failed")

            self.data = self.transform(self.data)

            print(f"Successfully extracted {len(self.data)} records")
            return self.data

        except requests.exceptions.RequestException as e:
            print(f"Error fetching data from BLS: {e}")
            raise

    def validate_data(self, data: pd.DataFrame) -> bool:
        """
        Validate BLS data

        Args:
            data: DataFrame to validate

        Returns:
            True if valid, False otherwise
        """
        required_columns = ['series_id', 'year', 'period', 'value']
        return all(col in data.columns for col in required_columns) and not data.empty

    def transform(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Transform BLS data into a more usable format

        Args:
            data: Raw BLS data

        Returns:
            Transformed data
        """
        # Sort by series_id, year, and period
        data = data.sort_values(['series_id', 'year', 'period'])

        # Convert period to readable format
        data['period_display'] = data['period'].apply(self._format_period)

        return data

    def get_annual_data(self, series_ids: List[str], start_year: int, end_year: int) -> pd.DataFrame:
        """
        Get annual average data for specified series

        Args:
            series_ids: List of BLS series IDs
            start_year: Starting year
            end_year: Ending year

        Returns:
            DataFrame with annual averages
        """
        self.extract(series_ids, start_year, end_year, annual_averages=True)

        # Filter for annual averages (period M13)
        annual_data = self.data[self.data['period'] == 'M13'].copy()
        annual_data = annual_data[['series_id', 'year', 'value']]

        # Pivot to wide format
        annual_pivot = annual_data.pivot(index='year', columns='series_id', values='value')
        annual_pivot = annual_pivot.reset_index()

        return annual_pivot

    @staticmethod
    def _format_period(period: str) -> str:
        """
        Format BLS period code to readable string

        Args:
            period: Period code (e.g., 'M01', 'M13')

        Returns:
            Formatted period string
        """
        if period.startswith('M'):
            month_num = int(period[1:])
            if month_num == 13:
                return 'Annual'
            months = ['', 'January', 'February', 'March', 'April', 'May', 'June',
                      'July', 'August', 'September', 'October', 'November', 'December']
            return months[month_num] if month_num < len(months) else period
        elif period.startswith('Q'):
            return f"Q{period[1:]}"
        return period

    def extract_multiple_series(self, series_dict: Dict[str, str], start_year: int,
                                 end_year: int) -> pd.DataFrame:
        """
        Extract multiple series and return in a formatted DataFrame

        Args:
            series_dict: Dictionary mapping series names to series IDs
            start_year: Starting year
            end_year: Ending year

        Returns:
            DataFrame with all series data
        """
        series_ids = list(series_dict.values())
        annual_data = self.get_annual_data(series_ids, start_year, end_year)

        # Rename columns using the series names
        rename_map = {v: k for k, v in series_dict.items()}
        annual_data = annual_data.rename(columns=rename_map)

        return annual_data
