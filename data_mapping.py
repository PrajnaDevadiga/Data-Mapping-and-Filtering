"""
Data Mapping and Filtering Script
Matches values from raw_data.csv with reference_data.xlsx and generates mapped_output.csv
"""

import pandas as pd
import sys
import os

def map_data(raw_data_path, reference_data_path, output_path):
    """
    Map data from raw_data.csv to reference_data.xlsx based on lookup_key column.
    
    Args:
        raw_data_path: Path to raw_data.csv file
        reference_data_path: Path to reference_data.xlsx file
        output_path: Path for output mapped_output.csv file
    """
    try:
        # Read raw data CSV file
        print(f"Reading raw data from: {raw_data_path}")
        raw_df = pd.read_csv(raw_data_path)
        
        # Check if lookup_key column exists in raw data
        if 'lookup_key' not in raw_df.columns:
            raise ValueError("'lookup_key' column not found in raw_data.csv")
        
        # Extract unique lookup_key values from raw data (remove duplicates)
        lookup_values = raw_df['lookup_key'].unique().tolist()
        print(f"Found {len(lookup_values)} unique lookup keys in raw data")
        
        # Read reference Excel file
        print(f"Reading reference data from: {reference_data_path}")
        reference_df = pd.read_excel(reference_data_path)
        
        # Check if lookup_key column exists in reference data
        if 'lookup_key' not in reference_df.columns:
            raise ValueError("'lookup_key' column not found in reference_data.xlsx")
        
        print(f"Reference data contains {len(reference_df)} rows")
        
        # Filter reference data to only include rows with matching lookup_key values
        print("Filtering reference data for matching lookup keys...")
        matched_df = reference_df[reference_df['lookup_key'].isin(lookup_values)].copy()
        
        # Remove duplicates based on lookup_key (in case reference data has duplicates)
        matched_df = matched_df.drop_duplicates(subset=['lookup_key'], keep='first')
        
        print(f"Found {len(matched_df)} matching rows")
        
        # Check for lookup keys that didn't match
        matched_keys = matched_df['lookup_key'].unique().tolist()
        unmatched_keys = [key for key in lookup_values if key not in matched_keys]
        
        if unmatched_keys:
            print(f"\nWarning: {len(unmatched_keys)} lookup keys from raw data were not found in reference data:")
            print(f"Unmatched keys: {unmatched_keys[:10]}{'...' if len(unmatched_keys) > 10 else ''}")
        
        # Sort by lookup_key for consistent output
        matched_df = matched_df.sort_values('lookup_key').reset_index(drop=True)
        
        # Write output to CSV
        print(f"\nWriting mapped output to: {output_path}")
        matched_df.to_csv(output_path, index=False)
        
        print(f"\nSuccess! Generated {output_path} with {len(matched_df)} rows")
        print(f"Output contains columns: {', '.join(matched_df.columns.tolist())}")
        
        return matched_df
        
    except FileNotFoundError as e:
        print(f"Error: File not found - {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # Define file paths
    script_dir = os.path.dirname(os.path.abspath(__file__))
    raw_data_path = os.path.join(script_dir, "raw_data.csv")
    reference_data_path = os.path.join(script_dir, "reference_data.xlsx")
    output_path = os.path.join(script_dir, "mapped_output.csv")
    
    # Execute mapping
    map_data(raw_data_path, reference_data_path, output_path)
