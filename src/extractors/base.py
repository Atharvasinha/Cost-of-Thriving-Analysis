"""
Base class for data extractors
"""
from abc import ABC, abstractmethod
import pandas as pd
from typing import List, Dict, Any, Optional


class BaseExtractor(ABC):
    """
    Abstract base class for all data extractors
    """

    def __init__(self, name: str):
        """
        Initialize the extractor

        Args:
            name: Name of the data source
        """
        self.name = name
        self.data = None

    @abstractmethod
    def extract(self, **kwargs) -> pd.DataFrame:
        """
        Extract data from the source

        Returns:
            DataFrame containing the extracted data
        """
        pass

    @abstractmethod
    def validate_data(self, data: pd.DataFrame) -> bool:
        """
        Validate the extracted data

        Args:
            data: DataFrame to validate

        Returns:
            True if data is valid, False otherwise
        """
        pass

    def transform(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Transform/clean the data (optional, can be overridden)

        Args:
            data: Raw data

        Returns:
            Transformed data
        """
        return data

    def get_data(self) -> Optional[pd.DataFrame]:
        """
        Get the extracted data

        Returns:
            DataFrame with extracted data or None
        """
        return self.data

    def save_to_csv(self, filepath: str):
        """
        Save extracted data to CSV

        Args:
            filepath: Path to save the CSV file
        """
        if self.data is not None:
            self.data.to_csv(filepath, index=False)
            print(f"Data saved to {filepath}")
        else:
            print("No data to save")
