"""
Excel formatting utilities
"""
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from typing import Dict, List, Optional, Any
import os


class ExcelFormatter:
    """
    Utility class for creating and formatting Excel files
    """

    def __init__(self, filepath: str):
        """
        Initialize Excel formatter

        Args:
            filepath: Path where the Excel file will be saved
        """
        self.filepath = filepath
        self.writer = None
        self.workbook = None

    def create_workbook(self, sheets: Dict[str, pd.DataFrame], **kwargs):
        """
        Create an Excel workbook with multiple sheets

        Args:
            sheets: Dictionary mapping sheet names to DataFrames
            **kwargs: Additional formatting options
        """
        # Create Excel writer
        with pd.ExcelWriter(self.filepath, engine='openpyxl') as writer:
            self.writer = writer

            # Write each sheet
            for sheet_name, df in sheets.items():
                df.to_excel(writer, sheet_name=sheet_name, index=False)

            # Save to apply changes
            writer.close()

        # Apply formatting
        self.format_workbook(**kwargs)

        print(f"Excel file created: {self.filepath}")

    def format_workbook(self,
                        freeze_panes: bool = True,
                        auto_filter: bool = True,
                        bold_headers: bool = True,
                        auto_width: bool = True,
                        header_color: str = '4472C4',
                        header_font_color: str = 'FFFFFF'):
        """
        Apply formatting to the entire workbook

        Args:
            freeze_panes: Freeze the top row
            auto_filter: Add auto-filter to headers
            bold_headers: Make headers bold
            auto_width: Auto-adjust column widths
            header_color: Background color for headers (hex)
            header_font_color: Font color for headers (hex)
        """
        # Load the workbook
        wb = load_workbook(self.filepath)

        # Apply formatting to each sheet
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]

            # Header formatting
            if bold_headers or header_color:
                header_font = Font(bold=True, color=header_font_color)
                header_fill = PatternFill(start_color=header_color, end_color=header_color, fill_type='solid')

                for cell in ws[1]:
                    cell.font = header_font
                    cell.fill = header_fill
                    cell.alignment = Alignment(horizontal='center', vertical='center')

            # Freeze panes
            if freeze_panes:
                ws.freeze_panes = 'A2'

            # Auto filter
            if auto_filter and ws.max_row > 1:
                ws.auto_filter.ref = ws.dimensions

            # Auto width
            if auto_width:
                self._auto_adjust_column_width(ws)

            # Add borders
            self._add_borders(ws)

        # Save the formatted workbook
        wb.save(self.filepath)

    def _auto_adjust_column_width(self, worksheet):
        """
        Auto-adjust column widths based on content

        Args:
            worksheet: Worksheet to adjust
        """
        for column in worksheet.columns:
            max_length = 0
            column_letter = get_column_letter(column[0].column)

            for cell in column:
                try:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except:
                    pass

            adjusted_width = min(max_length + 2, 50)
            worksheet.column_dimensions[column_letter].width = adjusted_width

    def _add_borders(self, worksheet):
        """
        Add borders to all cells

        Args:
            worksheet: Worksheet to add borders to
        """
        thin_border = Border(
            left=Side(style='thin'),
            right=Side(style='thin'),
            top=Side(style='thin'),
            bottom=Side(style='thin')
        )

        for row in worksheet.iter_rows(min_row=1, max_row=worksheet.max_row,
                                       min_col=1, max_col=worksheet.max_column):
            for cell in row:
                cell.border = thin_border

    def add_summary_sheet(self, summary_data: Dict[str, Any], sheet_name: str = 'Summary'):
        """
        Add a summary sheet to the workbook

        Args:
            summary_data: Dictionary of summary information
            sheet_name: Name of the summary sheet
        """
        wb = load_workbook(self.filepath)

        # Create summary DataFrame
        summary_df = pd.DataFrame(list(summary_data.items()), columns=['Metric', 'Value'])

        # Add the sheet
        if sheet_name in wb.sheetnames:
            del wb[sheet_name]

        ws = wb.create_sheet(sheet_name, 0)

        # Write summary data
        ws['A1'] = 'Metric'
        ws['B1'] = 'Value'

        for idx, (key, value) in enumerate(summary_data.items(), start=2):
            ws[f'A{idx}'] = key
            ws[f'B{idx}'] = value

        # Format summary sheet
        header_font = Font(bold=True, color='FFFFFF')
        header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')

        ws['A1'].font = header_font
        ws['A1'].fill = header_fill
        ws['B1'].font = header_font
        ws['B1'].fill = header_fill

        self._auto_adjust_column_width(ws)

        wb.save(self.filepath)

    @staticmethod
    def combine_dataframes(dataframes: List[pd.DataFrame],
                          keys: Optional[List[str]] = None,
                          join: str = 'outer') -> pd.DataFrame:
        """
        Combine multiple DataFrames

        Args:
            dataframes: List of DataFrames to combine
            keys: List of keys for multi-index
            join: Join type ('inner', 'outer')

        Returns:
            Combined DataFrame
        """
        if keys:
            return pd.concat(dataframes, keys=keys, join=join)
        else:
            return pd.concat(dataframes, join=join, ignore_index=True)

    @staticmethod
    def pivot_data(df: pd.DataFrame, index: str, columns: str, values: str) -> pd.DataFrame:
        """
        Pivot a DataFrame

        Args:
            df: DataFrame to pivot
            index: Column to use as index
            columns: Column to use as columns
            values: Column to use as values

        Returns:
            Pivoted DataFrame
        """
        return df.pivot(index=index, columns=columns, values=values)
