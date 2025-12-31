"""
Command-line interface for the data extraction tool
"""
import argparse
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.main import DataExtractionTool
from config import BLS_SERIES


def main():
    """
    Main CLI entry point
    """
    parser = argparse.ArgumentParser(
        description="Cost of Thriving Data Extraction Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Extract BLS data for default series (2015-2024)
  python -m src.cli --bls

  # Extract BLS data for custom year range
  python -m src.cli --bls --start-year 2010 --end-year 2023

  # Extract specific BLS series
  python -m src.cli --bls --series cpi_all cpi_housing avg_hourly_earnings

  # Specify custom output filename
  python -m src.cli --bls --output my_report.xlsx

Available BLS series: cpi_all, cpi_food, cpi_housing, cpi_transportation,
                      cpi_medical, avg_hourly_earnings, unemployment_rate
        """
    )

    # Data source options
    parser.add_argument(
        '--bls',
        action='store_true',
        help='Extract BLS data'
    )

    parser.add_argument(
        '--hud',
        action='store_true',
        help='Extract HUD data (Fair Market Rents)'
    )

    # Year range options
    parser.add_argument(
        '--start-year',
        type=int,
        default=2015,
        help='Starting year for data extraction (default: 2015)'
    )

    parser.add_argument(
        '--end-year',
        type=int,
        default=2024,
        help='Ending year for data extraction (default: 2024)'
    )

    # Series selection
    parser.add_argument(
        '--series',
        nargs='+',
        help='BLS series to extract (space-separated)'
    )

    # Output options
    parser.add_argument(
        '--output',
        type=str,
        help='Output filename (default: auto-generated with timestamp)'
    )

    parser.add_argument(
        '--output-dir',
        type=str,
        default='output',
        help='Output directory (default: output/)'
    )

    # API key
    parser.add_argument(
        '--api-key',
        type=str,
        help='BLS API registration key for higher rate limits'
    )

    # Verbose mode
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Verbose output'
    )

    args = parser.parse_args()

    # Validate arguments
    if not args.bls and not args.hud:
        parser.print_help()
        print("\nError: Please specify at least one data source (--bls or --hud)")
        sys.exit(1)

    # Initialize tool
    tool = DataExtractionTool(output_dir=args.output_dir)

    if args.api_key:
        tool.bls_extractor.api_key = args.api_key

    try:
        # Extract BLS data
        if args.bls:
            # Determine which series to extract
            if args.series:
                # Use specified series
                series_dict = {
                    key: BLS_SERIES[key]
                    for key in args.series
                    if key in BLS_SERIES
                }
                if not series_dict:
                    print(f"Error: No valid series found. Available series: {list(BLS_SERIES.keys())}")
                    sys.exit(1)
            else:
                # Use default series
                series_dict = {
                    'CPI All Items': BLS_SERIES['cpi_all'],
                    'CPI Housing': BLS_SERIES['cpi_housing'],
                    'CPI Food': BLS_SERIES['cpi_food'],
                    'Avg Hourly Earnings': BLS_SERIES['avg_hourly_earnings'],
                }

            print(f"\nExtracting BLS series: {list(series_dict.keys())}")
            print(f"Year range: {args.start_year} to {args.end_year}\n")

            bls_data = tool.extract_bls_data(series_dict, args.start_year, args.end_year)

            if args.verbose:
                print("\nBLS Data Preview:")
                print(bls_data.head(10))

        # Extract HUD data
        if args.hud:
            years = list(range(args.start_year, args.end_year + 1))
            print(f"\nNote: HUD data extraction is currently a placeholder.")
            print("You may need to manually download HUD data files.")

        # Create report
        output_file = tool.create_combined_report(filename=args.output)

        print("\n" + "="*70)
        print("SUCCESS!")
        print("="*70)
        print(f"Report saved to: {output_file}")
        print("="*70)

    except Exception as e:
        print(f"\nError: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
